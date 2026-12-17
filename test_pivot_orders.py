from itertools import permutations
from math import factorial
from random import Random
import unittest
from pivot_orders import pivot_orders


def oracle(n, masks, k):
    out = [0] * n
    if k <= 0:
        return tuple(out)
    for order in permutations(range(n)):
        s = 0
        for j in order:
            s |= 1 << j
            if sum(bool(s & a) for a in masks) >= k:
                out[j] += 1
                break
    return tuple(out)


class PivotTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(pivot_orders(0, [0]), ())
        self.assertEqual(pivot_orders(3, [0, 0]), (0, 0, 0))

    def test_symmetric(self):
        self.assertEqual(pivot_orders(5, [31]), (24,) * 5)

    def test_duplicate_and_empty(self):
        self.assertEqual(pivot_orders(3, iter([0, 0, 2, 2, 4])), (0, 6, 0))

    def test_unreachable(self):
        for k in (0, 3):
            self.assertEqual(pivot_orders(2, [0, 3, 1], k), (0, 0))

    def test_validation(self):
        for args in ((-1, []), (21, []), (1, [-1]), (3, [8]), (2, [True]),
                     (2, [], -1), (3, [1], 1.5)):
            with self.assertRaises(ValueError):
                pivot_orders(*args)

    def test_random_permutations(self):
        rng = Random(378)
        for _ in range(120):
            n = rng.randrange(1, 7)
            masks = [rng.randrange(1 << n) for _ in range(rng.randrange(12))]
            goal = rng.randrange(len(masks) + 2)
            got = pivot_orders(n, masks, goal)
            self.assertEqual(got, oracle(n, masks, goal))
            if 0 < goal <= sum(bool(a) for a in masks):
                self.assertEqual(sum(got), factorial(n))
