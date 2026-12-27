"""A small improvement loop you can run in a minute. Python 3.9 or newer, nothing to install.

    python3 loop.py                  compare all rules in the folder rules/
    python3 loop.py my_rule          only rules/my_rule.py
    python3 loop.py my_rule --final  the final test, on loop runs you haven't seen while working on your rule
    python3 loop.py --check          test the program itself

This is a simulation, there is no AI in it. An "agent" solves a share of its tasks. The loop proposes changes to it. Most changes do
nothing, some help, some harm. The loop can't see which is which: it only sees passed and failed tasks. A rule decides.
Because we built the simulation, we know the true value of every change, so we can see how well a rule really decides.
"""
import importlib.util
import math
import platform
import random
import statistics
import sys
from pathlib import Path

RULES = Path(__file__).parent / "rules"
BUDGET = 2000          # task runs per loop run; testing one task with the old and the new agent costs 2
LOOP_RUNS = 200        # how often the whole loop is repeated
MAX_PAIRS = 200        # a change that is still undecided after this many tasks is rejected
START = -1.0           # skill of the first agent; solves about 30% of its tasks
EFFECTS = (0.0,) * 6 + (0.4,) * 1 + (-0.4,) * 3   # our assumption: of 10 proposed changes, 6 do nothing, 1 helps, 3 harm
FINAL_SEED = 1_000_000  # the final test uses other random numbers than the practice runs
LEVELS = [statistics.NormalDist().inv_cdf((i + 0.5) / 200) for i in range(200)]   # task difficulties


def chance(skill, difficulty):
    return 1 / (1 + math.exp(difficulty - skill))


def true_score(skill):
    """The share of all possible tasks this agent solves. A real experiment never sees this number."""
    return sum(chance(skill, d) for d in LEVELS) / len(LEVELS)


def loop_run(decide, seed):
    """One run of the whole loop -> (true gain, how much the loop's own last score overstates the truth, harmful changes kept)."""
    rng = random.Random(seed)
    skill, left, harmful, seen = START, BUDGET, 0, None
    while left >= 2:
        effect, pairs, answer = rng.choice(EFFECTS), [], None
        while answer is None and left >= 2 and len(pairs) < MAX_PAIRS:
            difficulty = rng.gauss(0, 1)
            pairs.append((rng.random() < chance(skill, difficulty), rng.random() < chance(skill + effect, difficulty)))
            left -= 2
            answer = decide(list(pairs))
        if answer:
            skill += effect
            harmful += effect < 0
            seen = sum(new for _, new in pairs) / len(pairs)
    return true_score(skill) - true_score(START), 0.0 if seen is None else seen - true_score(skill), harmful


def load(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.decide


def measure(decide, first_seed=0):
    gains, too_high, harmful = zip(*(loop_run(decide, first_seed + s) for s in range(LOOP_RUNS)))
    tenths = statistics.quantiles(gains, n=10)
    return {"gain": 100 * statistics.mean(gains), "low": 100 * tenths[0], "high": 100 * tenths[-1],
            "too_high": 100 * statistics.mean(too_high), "harmful": statistics.mean(harmful)}


def check():
    assert 0.28 < true_score(START) < 0.32
    never, always = measure(lambda pairs: False), measure(lambda pairs: True)
    assert never["gain"] == 0 and never["harmful"] == 0
    assert always["harmful"] > 100   # keeps every change, also the harmful ones
    assert loop_run(lambda p: len(p) > 5, 7) == loop_run(lambda p: len(p) > 5, 7)   # same seed, same result
    print("ok")


def main():
    if "--check" in sys.argv:
        return check()
    final = "--final" in sys.argv
    chosen = [Path(a).stem for a in sys.argv[1:] if a != "--final"]
    paths = [RULES / f"{name}.py" for name in chosen] or sorted(RULES.glob("*.py"))
    missing = [p.name for p in paths if not p.exists()]
    if missing:
        sys.exit(f"Not found in rules/: {', '.join(missing)}")
    print(f"{'Final test' if final else 'Practice'}: {LOOP_RUNS} loop runs per rule, {BUDGET} task runs each. Numbers are percentage points.\n")
    print(f"{'rule':22}{'true gain':>10}{'8 of 10 runs':>18}{'own score too high by':>24}{'harmful changes kept':>23}")
    for path in paths:
        r = measure(load(path), FINAL_SEED if final else 0)
        spread = f"{r['low']:+.1f} to {r['high']:+.1f}"
        print(f"{path.stem:22}{r['gain']:>+10.1f}{spread:>18}{r['too_high']:>+24.1f}{r['harmful']:>23.1f}")
    print(f"\nPython {platform.python_version()}, {platform.system()} {platform.machine()}")


if __name__ == "__main__":
    main()
