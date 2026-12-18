"""Optimal line in unrestricted Swedish misere 1 x n Dots-and-Boxes.
State (x, q, a) is one active strip, inert mass, and number of extra fours.
Positive margin means the mover wins. Final cleanup of 2s/3s is compulsory.
"""
import sys
from swedish import small, reference

period = (0, -1, 0, -1, 0, 1, 0, 1, 0, 1)


def margin(x, q=0, a=0):
    if x == 0:
        assert not a
        return -q
    assert x >= 4
    s = x-6-q-2*a
    if s <= 6:
        return 2*(min(6,x)-3) - s
    if s <= 13:
        return small(s,a)
    assert not a
    if s == 14:
        return 2
    if s == 15:
        return 1
    return period[(s-16) % 10]


def cut(x, q=0, a=0):
    """Return (chosen length, cut distance, new state), before final cleanup."""
    s = x-6-q-2*a
    assert x >= 4
    if a:
        assert a == 1 and s in (8,12)
        if s == 8:
            return 4, 2, (x, q+4, 0)
        j = 2
    elif x <= 6:
        return x, x//2, (0, q+x, 0)
    elif s <= 8 or s in (13, 15):
        j = 1
    elif s in (14,16) or (s >= 17 and s%10 == 5):
        j = 3
    elif s == 18:
        j = 4
    else:
        j = 2
    return x, j, (x-j, q+(j if j in (2,3) else 0), a+(j==4))


def check(n, physical=False):
    from collections import Counter
    strips = Counter([n])
    state = n,0,0
    while state[0]:
        x, q, a = state
        w, j, nxt = cut(*state)
        assert 0 < j <= w//2 and j <= 4 and (j!=4 or not strips[4])
        assert strips[w] > 0
        strips[w] -= 1
        for part in (j,w-j):
            if part >= 2:
                strips[part] += 1
        v = margin(*nxt)
        assert margin(*state) == (v-1 if j==1 else -v)
        y, r, b = nxt
        assert strips[2]*2 + strips[3]*3 == r
        assert sorted(t for t in strips.elements() if t>3) == ([4]*b + ([y] if y else []))
        if physical:
            assert reference(tuple(sorted(strips.elements()))) == v
        state = nxt


def play(n):
    if n<2:
        raise ValueError("use n >= 2")
    if n<=3:
        print("Margin", -n, "take all boxes")
        return
    state = n,0,0
    print("Margin",margin(*state))
    p = 1
    while state[0]:
        w,j,state = cut(*state)
        print("Player", p, "splits", w, "into", j, "+", w-j)
        if j!=1:
            p = 3-p
    print("Player",p,"must take all",state[1],"remaining boxes")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    if len(sys.argv)>1:
        play(int(sys.argv[1]))
    else:
        for n in range(4,401):
            if n<=28:
                assert reference((n,)) == margin(n)
            check(n,physical=n<=28)
        for n in (10**100+3, 10**100+5, 10**100+7, 10**100+9, 10**100+1):
            assert margin(n)==period[(n-22)%10]
        print("Restricted optimal path checks PASS for n=4..400, unrestricted minimax at every visited position through n=28")
