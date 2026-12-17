"""Exact pivotal-permutation counts for finite approval systems."""
from math import factorial


def pivot_orders(size, ballots, quota=None):
    """For each item, count the orders in which it reaches the coverage quota.

    Each ballot is an integer bit mask of interchangeable items. A covered
    ballot counts once, even if multiple members of its mask have arrived.
    The default threshold is half the nonempty ballots, rounded up. The
    return is all zeros if no positive threshold can be reached.
    """
    if type(size) is not int or not 0 <= size <= 20:
        raise ValueError("size must be an integer between 0 and 20")
    end = 1 << size
    counts = [0] * end
    for mask in ballots:
        if type(mask) is not int or not 0 <= mask < end:
            raise ValueError("ballot outside the item set")
        counts[mask] += 1
    total = sum(counts)
    reachable = total - counts[0]
    if quota is None:
        quota = (reachable + 1) // 2
    if type(quota) is not int or quota < 0:
        raise ValueError("quota must be a nonnegative integer")
    if not quota or quota > reachable:
        return (0,) * size
    for bit in range(size):
        stride = 1 << bit
        for offset in range(0, end, 2 * stride):
            for s in range(offset, offset + stride):
                counts[s + stride] += counts[s]
    # counts[complement] is exactly the number of uncovered ballots.
    win = bytearray(total - counts[end - 1 - s] >= quota for s in range(end))
    weights = [factorial(r) * factorial(size - 1 - r) for r in range(size)]
    result = [0] * size
    for s, won in enumerate(win):
        if won:
            continue
        weight = weights[s.bit_count()]
        remaining = end - 1 - s
        while remaining:
            bit = remaining & -remaining
            if win[s | bit]:
                result[bit.bit_length() - 1] += weight
            remaining ^= bit
    return tuple(result)
