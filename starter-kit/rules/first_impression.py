"""Test 10 tasks. Keep the change if the new agent solved more of them."""


def decide(pairs):
    if len(pairs) < 10:
        return None                      # not sure yet: test one more task
    old = sum(o for o, n in pairs)
    new = sum(n for o, n in pairs)
    return new > old                     # True: keep the change, False: drop it
