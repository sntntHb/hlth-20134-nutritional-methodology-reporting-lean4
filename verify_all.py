import random
from fractions import Fraction
rng = random.Random(20134)
for _ in range(5000):
    b = Fraction(rng.randint(1, 50), 10); l0 = Fraction(rng.randint(20, 60), 100); l1 = l0 + Fraction(rng.randint(1, 39), 100)
    assert b * l1 - b * l0 == b * (l1 - l0) > 0
    v = Fraction(rng.randint(10, 500), 1); n1 = Fraction(rng.randint(10, 100), 1); n2 = n1 + Fraction(rng.randint(10, 500), 1)
    assert v / n1 - v / n2 == (v * (n2 - n1)) / (n1 * n2) > 0
assert Fraction(100, 25) - Fraction(100, 100) == 3
print("HLTH-20134 VERIFY_ALL_PASS (5000 trials)")
