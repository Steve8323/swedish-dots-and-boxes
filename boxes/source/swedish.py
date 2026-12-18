"""Finite checks behind the Swedish 1 x n misere Dots-and-Boxes proof."""
from functools import lru_cache

def small(s,c):
    if s<=6:
        return 6-s
    if s==7: return -1
    if s==8: return 0 if c else -2
    if s==9: return 1 if c else -1
    if s==10: return 2 if c==1 else 0
    if s==11: return 1
    if s==12: return 0 if c else 2
    if s==13: return 1
    raise ValueError

def audit():
    for s in range(7,14):
        for c in range(4): # 3 stands for 3 or greater
            offered=[small(s-1,c)-1,-small(s-4,c)]
            # Any length at least seven permits a cut at 3. If it is
            # seven this makes a new 4, otherwise not.
            offered.append(min(-small(s-6,c),-small(s-6,c+1)))
            allowed=[small(s-1,c)-1,small(s-1,c+1)-1,
                     -small(s-4,c),-small(s-4,c+1),
                     -small(s-6,c),-small(s-6,c+1),-small(s-6,c+2)]
            if c:
                x=[small(s-1,c-1)-1,-small(s-2,c-1)]
                offered+=x
                allowed+=x
            assert max(offered)==small(s,c)==max(allowed)
    print('Exact tables for s=7..13, including every possible 4-count, verified')

    # The desired lower bound L applies when d >= s-11.
    # The upper U applies when d >= s-10.
    def L(s,c):
        if s<=13: return small(s,c)
        return -(s%2)
    def U(s,c):
        if s<=13: return small(s,c)
        if s==14: return 0 if c else 2
        return s%2
    # For s>=22 relations are exactly 2-periodic. Cost comparisons are affine.
    for s in range(14,24):
        for c in range(4):
            # Any trim costs 1, lowers d by at most 1.
            assert max(U(s-1,k)-1 for k in range(max(c-1,0),c+2))<=U(s,c)
            assert (s-10)-1 >= (s-1)-10
            # Price every possible split.
            splits=[(4,2,c),(4,2,c+1),(6,7,c),(6,7,c+1),(6,7,c+2)]
            if c: splits.append((2,0,c-1))
            for delta,cost,new in splits:
                assert (s-10)-cost >= (s-delta)-11
                assert -L(s-delta,new)<=U(s,c)
            # Construct one legal securing response per row.
            if s in (14,15,17,19):
                assert (s-11)-1 >= (s-1)-11 and L(s-1,c)-1>=L(s,c)
            elif s==16:
                # d>0 gives a chain of length at least 8.
                if c:
                    assert -small(12,c)>=L(s,c) # cut 2
                else:
                    assert -small(10,0)>=L(s,c) # cut 3
            elif s==18:
                # Cut 4. A second 4 may arise as well.
                assert min(-small(12,c+1),-small(12,c+2))>=L(s,c)
            else:
                assert (s-11)-2 >= (s-4)-10
                assert -U(s-4,c)>=L(s,c)
    print('Uniform reserve inequalities verified, including both eventual parity classes')

@lru_cache(9000)
def reference(T):
    # Direct physical rules on unrestricted remaining chain lengths, including
    # play in 2 and 3 even with larger components. No coarse-state assumptions.
    if not T: return 0
    best=-sum(T)
    for i,x in enumerate(T):
        if i and T[i-1]==x: continue
        for a in range(1,x//2+1):
            k=(a==1)+(x-a==1)
            parts=T[:i]+T[i+1:]+tuple(t for t in (a,x-a) if t>=2)
            rest=reference(tuple(sorted(parts)))
            best=max(best,rest-k if k else -rest)
    return best

def replay():
    seq=[reference((n,)) for n in range(2,29)]
    print('Unrestricted root margins n=2..28',seq)
    assert seq[:20]==[-2,-3,4,5,6,5,4,3,2,1,0,-1,-2,-1,0,1,2,1,2,1]
    def partitions(b,m=2):
        yield ()
        for x in range(m,b+1):
            for tail in partitions(b-x,x):
                yield (x,)+tail
    cnt=0
    for T in partitions(25):
        v=reference(T)
        s=sum(max(x-6,-x) for x in T)
        d=sum(max(0,x-7) for x in T)
        c=T.count(4)
        h=min(6,max(T,default=0))
        if h<4:
            assert v==-sum(T)
        elif s<=6:
            assert v==2*(h-3)-s
        elif s<=13:
            assert v==small(s,c)
        else:
            if d>=s-11: assert v>=-(s%2)
            if d>=s-10: assert v<=(s%2 if s>14 else (0 if c else 2))
        cnt+=1
    print('Direct all-partition checks through 25 boxes',cnt)

if __name__=='__main__':
    if not __debug__: raise SystemExit('Assertions required')
    audit()
    replay()
