"""Test 100 tasks. Keep the change if the new agent solved at least 5 more of them."""


def decide(pairs):
    if len(pairs) < 100:
        return None
    return sum(n for o, n in pairs) >= sum(o for o, n in pairs) + 5
