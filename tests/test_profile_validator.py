import pytest
from profile_validator import is_notified


@pytest.mark.parametrize(
    "user, expected",
    [
        ({'id': 1, 'username': 'michael', 'settings': {'notifications': True}}, True),
        ({'id': 2, 'username': 'sylvester'}, False),
        ({'id': 3, 'username': 'wambua', 'settings': {}}, False),
        ({'id': 4, 'username': 'kamau', 'settings': {'notifications': False}}, False),
    ],
    ids=["on", "no_settings", "settings_no_notifications", "explicitly_off"],
)
def test_is_notified(user, expected):
    assert is_notified(user) is expected