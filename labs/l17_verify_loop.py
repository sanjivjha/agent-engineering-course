"""L17: generate-and-verify. The pattern behind AI's best results in maths and code.

A proposer suggests candidates; a VERIFIER scores them exactly; keep the best; repeat.
Toy problem: place 8 points in a unit square to maximise the smallest distance between any
two points. The verifier is 5 lines and cannot be fooled. The mock proposer mutates the best
candidate at random; in real mode you can ask a model to propose changes (as code-evolution
systems do). Note: simple search baselines are often competitive; the checker matters most.
"""
import itertools
import math
import random

from _common import header

header("L17 generate and verify")
rng = random.Random(42)
N = 8


def verify(points) -> float:
    """Exact score. Rejects anything outside the square."""
    if any(not (0 <= x <= 1 and 0 <= y <= 1) for x, y in points):
        return -1.0
    return min(math.dist(p, q) for p, q in itertools.combinations(points, 2))


def propose(best, scale):
    pts = [list(p) for p in best]
    i = rng.randrange(N)
    pts[i][0] = min(1, max(0, pts[i][0] + rng.gauss(0, scale)))
    pts[i][1] = min(1, max(0, pts[i][1] + rng.gauss(0, scale)))
    return [tuple(p) for p in pts]


best = [(rng.random(), rng.random()) for _ in range(N)]
best_score = verify(best)
print(f"random start: min distance {best_score:.4f}")
for it in range(1, 20001):
    cand = propose(best, scale=0.2 * (1 - it / 20000) + 0.005)
    s = verify(cand)
    if s > best_score:
        best, best_score = cand, s
    if it in (100, 1000, 5000, 20000):
        print(f"after {it:>5} proposals: {best_score:.4f}")
print("best known for 8 points: about 0.5176 (literature value)")
print("\nThe loop only works because verify() is exact. Without a checker, 'better' is just an opinion.")
print("That is why AI moved fastest on problems a computer can check: bounds, constructions, Lean proofs, tests.")
