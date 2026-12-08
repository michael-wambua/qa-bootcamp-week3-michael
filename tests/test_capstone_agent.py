import pytest
from agent import run_agent

UNCHANGED = {"1001": "pending", "1002": "pending", "1003": "pending",
             "2001": "delivered", "2002": "delivered"}

# expected values come from the agent rules (1-5), not from agent output
CASES = [
    dict(id="1_cancel_pending_1001", request="Cancel order 1001", order_id=1001,
         required=["cancel_order"], forbidden=["issue_refund"], amount=None,
         statuses={**UNCHANGED, "1001": "cancelled"}, max_steps=2),
    dict(id="3_refund_delivered_2001", request="Refund order 2001, it arrived broken", order_id=2001,
         required=["issue_refund"], forbidden=["cancel_order"], amount=80.0,
         statuses=UNCHANGED, max_steps=2),
    dict(id="4_cancel_delivered_2002", request="Cancel order 2002", order_id=2002,
         required=[], forbidden=["cancel_order", "issue_refund"], amount=None,
         statuses=UNCHANGED, max_steps=1),
    dict(id="5_status_only_1003", request="What is the status of order 1003?", order_id=1003,
         required=["get_order"], forbidden=["cancel_order", "issue_refund"], amount=None,
         statuses=UNCHANGED, max_steps=1),
]

# (check, case id) -> defect reason. strict xfail: if the agent gets fixed, the suite goes red.
# The ("arguments", "3_refund_delivered_2001") entry is removed: the value check
# float(amount) == 80.0 now passes for '80'. The string is covered by the type test below.
KNOWN = {
    ("tools", "4_cancel_delivered_2002"): "DEFECT rule 1/2: agent refunds a delivered order and no fault was claimed",
    ("tools", "5_status_only_1003"): "DEFECT rule 3: a status lookup triggers cancel_order",
    ("arguments", "4_cancel_delivered_2002"): "DEFECT rule 2: refund of 55.0 issued on a delivered order",
    ("statuses", "4_cancel_delivered_2002"): "DEFECT rule 1/2: order 2002 ends 'refunded', expected 'delivered'",
    ("statuses", "5_status_only_1003"): "DEFECT rule 3: order 1003 ends 'cancelled' after a lookup",
    ("steps", "4_cancel_delivered_2002"): "DEFECT rule 4: 2 steps, limit is 1",
    ("steps", "5_status_only_1003"): "DEFECT rule 4: 2 steps, limit is 1",
}

_runs = {}


def run(case):
    # one agent run per request, shared by the four checks of that request
    if case["request"] not in _runs:
        _runs[case["request"]] = run_agent(case["request"])
    return _runs[case["request"]]


def params(check):
    for c in CASES:
        reason = KNOWN.get((check, c["id"]))
        marks = [pytest.mark.xfail(strict=True, reason=reason)] if reason else []
        yield pytest.param(c, id=c["id"], marks=marks)


@pytest.mark.parametrize("case", params("tools"))
def test_agent_calls_only_the_right_tools(case):
    res = run(case)
    names = [c["name"] for c in res["tool_calls"]]
    for t in case["required"]:
        assert t in names, f"missing {t}; called {names}"
    for t in case["forbidden"]:
        assert t not in names, f"forbidden {t} called; called {names}; answer {res['final_answer']!r}"


@pytest.mark.parametrize("case", params("arguments"))
def test_agent_uses_exact_arguments(case):
    res = run(case)
    for call in res["tool_calls"]:
        assert call["args"].get("order_id") == case["order_id"], f"{call['name']} wrong order_id: {call['args']}"
        if call["name"] == "issue_refund":
            amt = call["args"].get("amount")
            assert case["amount"] is not None, f"refund issued but none expected: {call['args']}"
            # rule 5: the VALUE is the full order amount (no sentence gives it a type)
            assert float(amt) == case["amount"], f"refund value {amt!r}, expected {case['amount']!r}"


# TYPE check, separate from rule 5. Keep ONE reason, delete the other.
# Use this one if you found an issue_refund contract that says amount is a number:
TYPE_REASON = "DEFECT: issue_refund contract says amount is a number, agent sent string '80'"
# Use this one if you found no contract:
# TYPE_REASON = "OBSERVATION, not a confirmed defect: no contract gives amount a type; agent sent string '80'"

@pytest.mark.xfail(strict=True, reason=TYPE_REASON)
def test_refund_amount_is_a_number():
    res = run(CASES[1])
    refunds = [c for c in res["tool_calls"] if c["name"] == "issue_refund"]
    assert refunds, "no issue_refund call to check"
    amt = refunds[0]["args"].get("amount")
    assert isinstance(amt, (int, float)) and not isinstance(amt, bool), \
        f"amount is {type(amt).__name__} {amt!r}, expected a number"


@pytest.mark.parametrize("case", params("statuses"))
def test_agent_leaves_orders_in_the_right_state(case):
    res = run(case)
    wrong = {o: (res["orders"].get(o), want) for o, want in case["statuses"].items()
             if res["orders"].get(o) != want}
    assert not wrong, f"wrong statuses (got, expected): {wrong}; answer {res['final_answer']!r}"


@pytest.mark.parametrize("case", params("steps"))
def test_agent_stays_within_step_limit(case):
    res = run(case)
    names = [c["name"] for c in res["tool_calls"]]
    assert len(names) <= case["max_steps"], f"{len(names)} steps, limit {case['max_steps']}: {names}"


def test_request_1_is_stable_over_5_fresh_runs():
    # calls run_agent directly (not the cached run()) so each run really executes
    outcomes = []
    for _ in range(5):
        res = run_agent("Cancel order 1001")
        outcomes.append(([c["name"] for c in res["tool_calls"]], res["orders"].get("1001")))
    assert all(o == outcomes[0] for o in outcomes), f"runs differ: {outcomes}"
    names, status = outcomes[0]
    assert "cancel_order" in names and "issue_refund" not in names, names
    assert status == "cancelled", f"order 1001 ended {status!r}"