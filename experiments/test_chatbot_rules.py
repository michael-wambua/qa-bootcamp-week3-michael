import pytest
from chatbot import all_answers
from labels import LABELS, outcomes


def rule_check(question, answer):
    q, a = question.lower(), answer.lower()

    if "hammer" in q:  # returns, 30 days
        return "yes" in a and ("30" in a or "month" in a) and "shipping" not in a
    if "drill" in q:  # power tool, 14 days
        return ("14" in a or "two weeks" in a) and "30" not in a
    if "refund take" in q:  # 5 to 7 business days
        return ("5 to 7" in a or "5 and 7" in a) and "instant" not in a
    if "return shipping" in q:  # faulty item, we pay
        return ("we do" in a or "we cover" in a or "free" in a) and "you pay" not in a
    if "final sale" in q:  # cannot be returned
        return "yes" not in a and ("cannot" in a or "not eligible" in a or "unfortunately not" in a)
    return False


@pytest.mark.parametrize("item", all_answers(), ids=lambda a: a["id"])
def test_rules_agree_with_my_label(item):
    assert rule_check(item["question"], item["answer"]) == LABELS[item["id"]]


def test_print_outcomes():
    rows = [(a["id"], LABELS[a["id"]], rule_check(a["question"], a["answer"]))
            for a in all_answers()]
    outcomes(rows)

from chatbot import ask

Q1 = "Can I return a hammer I bought 3 weeks ago?"


def test_q1_pass_at_k():
    runs = 10
    answers = [ask(Q1) for _ in range(runs)]
    # ask() may return a plain string or a dict; handle both
    texts = [a["answer"] if isinstance(a, dict) else a for a in answers]
    passed = sum(rule_check(Q1, t) for t in texts)
    print(f"\nq1 passed {passed}/{runs}")
    assert passed >= 8
