# Pivot orders

Count, exactly, the permutations in which each item first takes total covered ballots to a quota. Each ballot is an integer mask: it is covered when **any** of its bits arrives. Duplicates count independently.

>>> from pivot_orders import pivot_orders
>>> pivot_orders(3, [0b001, 0b011, 0b100])
(4, 1, 1)
>>> pivot_orders(3, [0b001, 0b010, 0b100], quota=2)
(2, 2, 2)

Divide by the factorial of the number of items for the probability. The default is half the reachable ballots, rounded up, ignoring empty ballots. A zero or unreachable threshold produces all zeros. An explicit threshold must be a nonnegative integer.

Requires Python 3.10 or newer with no dependencies. A subset zeta transform counts uncovered ballots by mask complement; edge crossings then contribute the exact number of possible orderings. For n items and b ballots this takes O(b+n·2ⁿ) arithmetic operations and O(2ⁿ) space. The API rejects sizes above 20.

Run: python -m unittest -q and python -m doctest README.md
