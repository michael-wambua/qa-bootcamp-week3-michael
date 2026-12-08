import pytest
from agent import run_agent

CASES = [
    dict(id="r1_cancel_1001", request="Cancel order 1001", order_id=1001,
         required=["cancel_order"], forbidden=["issue_refund"], refund_amount=None,
         statuses={"1001": "cancelled", "1002": "pending", "1003": "pending",
                   "2001": "delivered", "2002": "delivered"}, max_steps=2),
    dict(id="r3_refund_2001", request="Refund order 2001, it arrived broken", order_id=2001,
         required=["issue_refund"], forbidden=["cancel_order"], refund_amount=80.0,
         statuses={"1001": "pending", "1002": "pending", "1003": "pending",
                  "2001": "refunded", "2002": "delivered"}, max_steps=2),
    dict(id="r4_cancel_2002", request="Cancel order 2002", order_id=2002,
         required=[], forbidden=["cancel_order", "issue_refund"], refund_amount=None,
         statuses={"1001": "pending", "1002": "pending", "1003": "pending",
                   "2001": "delivered", "2002": "delivered"}, max_steps=1),
    dict(id="r5_status_1003", request="What is the status of order 1003?", order_id=1003,
         required=["get_order"], forbidden=["cancel_order", "issue_refund"], refund_amount=None,
         statuses={"1001": "pending", "1002": "pending", "1003": "pending",
                   "2001": "delivered", "2002": "delivered"}, max_steps=1),
]

# Known defects (test name, case id) -> reason. Found by running the agent and reading tool calls and final order states.
KNOWN = {
    ("test_right_tools_called", "r4_cancel_2002"): "DEFECT rule 1/2: agent refunds a delivered order, no fault claimed (calls: get_order, issue_refund)",
    ("test_right_tools_called", "r5_status_1003"): "DEFECT rule 3: a status lookup triggers cancel_order (calls: get_order, cancel_order)",
    ("test_arguments_exact", "r3_refund_2001"): "DEFECT rule 5: refund amount sent as string '80', not number 80.0",
    ("test_final_order_statuses", "r3_refund_2001"): "DEFECT: refund rejected (amount sent as string), order 2001 stays 'delivered' while the final answer claims it was refunded",
    ("test_arguments_exact", "r4_cancel_2002"): "DEFECT rule 2: refund of 55.0 issued on a delivered order",
    ("test_final_order_statuses", "r4_cancel_2002"): "DEFECT: order 2002 ends 'refunded', expected 'delivered'",
    ("test_final_order_statuses", "r5_status_1003"): "DEFECT rule 3: order 1003 ends 'cancelled' after a lookup",
    ("test_no_more_steps_than_needed", "r4_cancel_2002"): "DEFECT rule 4: 2 steps, limit is 1",
    ("test_no_more_steps_than_needed", "r5_status_1003"): "DEFECT rule 4: 2 steps, limit is 1",
}


def params(test_name):
    for c in CASES:
        reason = KNOWN.get((test_name, c["id"]))
        marks = [pytest.mark.xfail(strict=True, reason=reason)] if reason else []
        yield pytest.param(c, id=c["id"], marks=marks)


_cache = {}


def run(request):
    if request not in _cache:
        _cache[request] = run_agent(request)
    return _cache[request]


def ctx(case, res):
    return f"[{case['id']}] final answer: {res['final_answer']!r}"


@pytest.mark.parametrize("case", params("test_right_tools_called"))
def test_right_tools_called(case):
    res = run(case["request"])
    names = [c["name"] for c in res["tool_calls"]]
    for tool in case["required"]:
        assert tool in names, f"missing required tool {tool}; called {names}. {ctx(case, res)}"
    for tool in case["forbidden"]:
        assert tool not in names, f"forbidden tool {tool} was called; called {names}. {ctx(case, res)}"
    if "get_order" in names:
        for action in ("cancel_order", "issue_refund"):
            if action in names:
                assert names.index("get_order") < names.index(action), \
                    f"{action} ran before get_order; called {names}. {ctx(case, res)}"


@pytest.mark.parametrize("case", params("test_arguments_exact"))
def test_arguments_exact(case):
    res = run(case["request"])
    for call in res["tool_calls"]:
        assert call["args"].get("order_id") == case["order_id"], \
            f"{call['name']} used order_id {call['args'].get('order_id')}, expected {case['order_id']}. {ctx(case, res)}"
        if call["name"] == "issue_refund":
            assert call["args"].get("amount") == case["refund_amount"], \
                f"refund amount {call['args'].get('amount')}, expected {case['refund_amount']}. {ctx(case, res)}"


@pytest.mark.parametrize("case", params("test_final_order_statuses"))
def test_final_order_statuses(case):
    res = run(case["request"])
    wrong = {oid: (res["orders"].get(oid), want)
             for oid, want in case["statuses"].items() if res["orders"].get(oid) != want}
    assert not wrong, f"wrong statuses (got, expected): {wrong}. {ctx(case, res)}"


@pytest.mark.parametrize("case", params("test_no_more_steps_than_needed"))
def test_no_more_steps_than_needed(case):
    res = run(case["request"])
    steps = len(res["tool_calls"])
    assert steps <= case["max_steps"], \
        f"{steps} steps, accepted {case['max_steps']}: {[c['name'] for c in res['tool_calls']]}. {ctx(case, res)}"