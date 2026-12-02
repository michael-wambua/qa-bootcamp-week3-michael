# Port of profile-validator.ts (Week 2)

# Each user covers one case, labelled so the output shows what is being tested
cases = [
    {
        'label': 'notifications on',
        'user': {'id': 1, 'username': 'michael', 'settings': {'notifications': True}},
    },
    {
        'label': 'no settings',
        'user': {'id': 2, 'username': 'sylvester'},
    },
    {
        'label': 'settings, no notifications',
        'user': {'id': 3, 'username': 'wambua', 'settings': {}},
    },
    {
        'label': 'notifications explicitly off',
        'user': {'id': 4, 'username': 'kamau', 'settings': {'notifications': False}},
    },
]


def is_notified(user: dict) -> bool:
    settings = user.get('settings')
    if settings is None:
        return False
    # Strict: only a real True counts. Strings like "no" or "yes" return False,
    # so the function always returns a bool.
    return settings.get('notifications') is True


for case in cases:
    user = case['user']
    print(f"{user['username']} ({case['label']}): {is_notified(user)}")