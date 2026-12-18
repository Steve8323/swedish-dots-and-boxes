"""Finite certificate for the unbounded A >= 2 case of the accompanying paper.

No imports beyond the standard library. See the paper for coverage of the
unbounded parameters and for the opening and the A <= 1 argument.
"""
def offset(i):
    return (0, 1, 4)[i + 1]


def tail(A, b, c):
    """C(k) minus 8k, with A = k - a."""
    z = A - b - 1
    return 7 + max(0, A + 2) + max(0, z - c, (z + 2) // 3)


def split(x, u):
    """Represent a nonscoring split. Last entry is the exact F cost."""
    v = x - u
    assert 2 <= u <= v
    def change(size):
        return (u == size) + (v == size) - (x == size)
    def cost(h):
        return max(0, x - h) - max(0, u - h) - max(0, v - h)
    ds = 2 if x == 4 else 4 if u == 2 else 6
    assert cost(7) <= ds + 1 and cost(11) <= 11
    if u <= 4:
        assert cost(7) <= ds - 1
    return ds, change(4), change(6), change(8), cost(11)


def attacks():
    # For x > 22 truncate both daughters at 11. At least one becomes 11.
    # All flag changes, exact F loss and s loss are preserved. Compress
    # further by taking the largest F loss among identical transitions.
    per_type = {}
    for x in range(4, 23):
        for u in range(2, 1 + x // 2):
            *delta, price = split(x, u)
            key = (x if x in (4, 6, 8) else 0, *delta)
            per_type[key] = max(per_type.get(key, 0), price)
    return [(*key, price) for key, price in sorted(per_type.items())]


def replies(x):
    return tuple(split(x, u) for u in range(2, 1 + min(4, x // 2)))


def check():
    if not __debug__:
        raise SystemExit("Assertions required")
    n = cases = 0
    choices = {(a, b, c, x):
               (replies(4) if a else ()) + (replies(6) if b else ()) +
               (replies(8) if c else ()) + replies(x)
               for a in (False, True) for b in (False, True)
               for c in (False, True) for x in (12, 16)}
    moves = attacks()
    for z in range(-1, 30):
        for b in range(9):
            A = z + b + 1
            if A < 2:
                continue
            for c in range(25):
                t = tail(A, b, c)
                for i in ((0,) if t % 2 else (-1, 1)):
                    n += 1
                    for source, p, da, db, dc, f in moves:
                        if (source == 6 and not b) or (source == 8 and not c):
                            continue
                        # Take the fewest preexisting 4s allowing this attack.
                        a = int(source == 4)
                        # F >= 18 at entry, F >= 7 after the attack. At least
                        # one length >= 12 is available. The 16 row bounds
                        # every such length >= 13 for cuts at 2, 3 and 4.
                        for x in (12, 16):
                            cases += 1
                            key = a + da > 0, b + db > 0, c + dc > 0, x
                            for q, ea, eb, ec, g in choices[key]:
                                A2 = A - 1 - da - ea
                                j = 8 + t + i - p - q - tail(A2, b+db+eb, c+dc+ec)
                                if abs(j) > 1:
                                    continue
                                if A2 <= 1 or f+g <= 9+6*(da+ea)+offset(i)-offset(j):
                                    break
                            else:
                                raise AssertionError((z,b,c,i,source,p,da,db,dc,f,x))
    print("Certified A >= 2 using", n, "representatives and", cases, "reply checks")


if __name__ == "__main__":
    check()
