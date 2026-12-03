import pytest


# ---------- 1:45 First test and assertion ----------
def get_weather(temp):
    if temp > 20:
        return "hot"
    else:
        return "cold"


def test_get_weather():
    assert get_weather(30) == "hot"
    assert get_weather(10) == "cold"


def test_get_weather_fails():
    # Deliberately wrong (21 is hot). Shows the assertion error, as in the video.
    assert get_weather(21) == "cold"


# ---------- 9:35 More assertions ----------
def add(a, b):
    return a + b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def test_add():
    assert add(2, 3) == 5, "2 + 3 should be 5"
    assert add(-1, 1) == 0, "-1 + 1 should be 0"
    assert add(0, 0) == 0, "0 + 0 should be 0"


def test_divide():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(10, 0)


# ---------- 18:20 Parameterized testing ----------
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


@pytest.mark.parametrize("num, expected", [
    (1, False),
    (2, True),
    (3, True),
    (4, False),
    (17, True),
    (18, False),
    (19, True),
    (25, False),
])
def test_is_prime(num, expected):
    assert is_prime(num) == expected