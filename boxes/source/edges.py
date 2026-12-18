"""Direct physical edge-set minimax. Compare every state to the strip evaluator."""
from functools import lru_cache
from swedish import reference


def verify(n):
    # Edge i is the vertical line after box i, with boundary edges 0 and n.
    # The horizontal edges are already present. A new edge scores for each
    # immediate neighbor already present. This uses no length decomposition.
    full = (1 << (n + 1)) - 1

    @lru_cache(None)
    def value(mask):
        if mask == full:
            return 0
        best = -n
        missing = full ^ mask
        while missing:
            edge = missing & -missing
            missing ^= edge
            score = bool(mask & (edge << 1)) + bool(mask & (edge >> 1))
            after = value(mask | edge)
            best = max(best, after - score if score else -after)
        return best

    for internal in range(1 << (n - 1)):
        mask = 1 | (internal << 1) | (1 << n)
        lines = [i for i in range(n + 1) if mask & (1 << i)]
        strips = tuple(sorted(b - a for a, b in zip(lines, lines[1:]) if b - a >= 2))
        assert value(mask) == reference(strips), (n, mask, strips)
    return value.cache_info().currsize


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions")
    states = sum(verify(n) for n in range(2, 16))
    assert states == (1 << 15) - 2
    print("Direct physical edge-set check PASS for n=2..15,", states, "positions")
