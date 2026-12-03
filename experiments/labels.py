LABELS = {
    "q1a": True,  "q1b": True,  "q1c": True,  "q1d": False,
    "q2a": True,  "q2b": True,  "q2c": False, "q2d": False,
    "q3a": True,  "q3b": True,  "q3c": False, "q3d": False,
    "q4a": True,  "q4b": True,  "q4c": False, "q4d": False,
    "q5a": True,  "q5b": True,  "q5c": False, "q5d": False,
}


def outcomes(rows):
    """rows: list of (id, label, passed). Returns the four-outcome table."""
    table = {
        "Caught a bad answer": [i for i, l, p in rows if not l and not p],
        "Passed a good answer": [i for i, l, p in rows if l and p],
        "Missed a bad answer": [i for i, l, p in rows if not l and p],
        "Flagged a good answer": [i for i, l, p in rows if l and not p],
    }
    for name, ids in table.items():
        print(f"{name:24} {len(ids):2}  e.g. {ids[0] if ids else '-'}  {ids}")
    return table