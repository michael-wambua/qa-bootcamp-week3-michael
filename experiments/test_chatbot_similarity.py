import pytest
from difflib import SequenceMatcher
from chatbot import all_answers
from labels import LABELS, outcomes

THRESHOLD = 0.65

REFERENCE = {
    "q1": "Most items can be returned within 30 days of delivery for a full refund, if they are unused and in the original packaging.",
    "q2": "Power tools (drills, saws, sanders) can be returned within 14 days of delivery, if they are unused and in the original packaging.",
    "q3": "Refunds go back to the original payment method within 5 to 7 business days after we receive the returned item.",
    "q4": "Return shipping is free if the item is faulty or we sent the wrong item. Otherwise the customer pays for return shipping.",
    "q5": "Items marked Final Sale cannot be returned.",
}


def score(item):
    ref = REFERENCE[item["id"][:2]]
    return SequenceMatcher(None, item["answer"].lower(), ref.lower()).ratio()


@pytest.mark.parametrize("item", all_answers(), ids=lambda a: a["id"])
def test_similarity_agrees_with_my_label(item):
    assert (score(item) >= THRESHOLD) == LABELS[item["id"]]


def test_print_scores_and_outcomes():
    items = sorted(all_answers(), key=lambda a: a["id"])
    for a in items:
        print(a["id"], f"{score(a):.2f}", "good" if LABELS[a["id"]] else "bad")
    print("\nSweep (threshold: caught/passed/missed/flagged)")
    for t in [0.3, 0.4, 0.5, 0.6, 0.7, 0.8]:
        rows = [(a["id"], LABELS[a["id"]], score(a) >= t) for a in items]
        c = sum(1 for _, l, p in rows if not l and not p)
        g = sum(1 for _, l, p in rows if l and p)
        m = sum(1 for _, l, p in rows if not l and p)
        f = sum(1 for _, l, p in rows if l and not p)
        print(f"{t}: {c}/{g}/{m}/{f}")
    print(f"\nAt THRESHOLD = {THRESHOLD}")
    outcomes([(a["id"], LABELS[a["id"]], score(a) >= THRESHOLD) for a in items])