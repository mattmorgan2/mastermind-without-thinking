"""Feedback-only local-pair experiments. No full-code candidate search."""
from collections import Counter
from functools import lru_cache
from itertools import product
from typing import Callable

Code = tuple[int, ...]
Feedback = tuple[int, int]  # exact, misplaced

def score(secret: Code, guess: Code) -> Feedback:
    b = sum(a == c for a, c in zip(secret, guess))
    return b, sum((Counter(secret) & Counter(guess)).values()) - b

@lru_cache(None)
def cards(n, b, t):
    """Pair-only cards: 0=A, 1=B, 2=neither; independent of other colors."""
    h = n // 2
    return tuple(p for p in product(range(3), repeat=n)
                 if sum(x == (i >= h) for i,x in enumerate(p)) == b
                 and min(p.count(0),h)+min(p.count(1),n-h)==t)

def solve(n: int, colors: int, feedback: Callable[[Code], Feedback], *, variant="worksheet"):
    """Return trace. All information arrives through feedback(guess)."""
    if (n, colors) not in ((4, 6), (5, 8)):
        raise ValueError("Supported settings: 4/6 and 5/8")
    if variant not in ("baseline", "refined", "worksheet"):
        raise ValueError("Unknown variant")
    rows = []
    def play(g, why):
        g = tuple(g)
        b,w = feedback(g)
        rows.append((g,b,w,why))
        return b,b+w
    groups = []
    total = 0
    h = n//2
    for a in range(0, colors,2):
        b,t = play((a,)*h+(a+1,)*(n-h),'open pair')
        if b==n: return rows
        groups.append((a, list(cards(n,b,t))))
        total += t
        if total==n: break
    # Exclude all untested colors: total hits from disjoint pairs already n.
    null = next((a for a in range(colors) if not any(
        any(a-base in p for p in ps) for base,ps in groups if a in (base,base+1))),None)
    def propagate():
        while True:
            size = sum(len(ps) for _,ps in groups)
            # Total count must be n. Each group has a small interval of possible counts.
            lows = [min(n-p.count(2) for p in ps) for _,ps in groups]
            highs = [max(n-p.count(2) for p in ps) for _,ps in groups]
            for j,(a,ps) in enumerate(groups):
                groups[j]=(a,[p for p in ps if sum(lows)-lows[j]+n-p.count(2)<=n
                              <=sum(highs)-highs[j]+n-p.count(2)])
            # Cross off cards that conflict with a position mandated or excluded by other pairs.
            for i in range(n):
                possible=[j for j,(_,ps) in enumerate(groups) if any(p[i]!=2 for p in ps)]
                certain=[j for j,(_,ps) in enumerate(groups) if all(p[i]!=2 for p in ps)]
                assert possible and len(certain)<=1
                if certain or len(possible)==1:
                    k=(certain or possible)[0]
                    for j,(a,ps) in enumerate(groups):
                        groups[j]=(a,[p for p in ps if (p[i]!=2)==(j==k)])
            if size == sum(len(ps) for _,ps in groups): break
    def filter_group(j,c,mask,b,t):
        a,ps=groups[j]
        groups[j]=(a,[p for p in ps if sum(p[i]==c for i in mask)==b
                      and min(p.count(c),len(mask))==t])
    while True:
        propagate()
        if all(len(ps)==1 for _,ps in groups):
            answer=tuple(next(a+p[0][i] for a,p in groups if p[0][i]!=2) for i in range(n))
            b,t=play(answer,'fill resolved board')
            assert b==n
            return rows
        if null is None:
            for a,ps in groups:
                for c in (0,1):
                    if all(c not in p for p in ps):
                        null=a+c
                        break
                if null is not None: break
        if null is None:
            # Smallest pair, test the first color monochromatically.
            j=min((j for j,(_,ps) in enumerate(groups) if len(ps)>1 and
                   any(len({p.count(c) for p in ps})>1 for c in (0,1))),key=lambda j:len(groups[j][1]))
            a,ps=groups[j]
            c=next(c for c in (0,1) if len({p.count(c) for p in ps})>1)
            mask=tuple(range(n))
            b,t=play((a+c,)*n,'count color to establish null')
            if b==n:return rows
            filter_group(j,c,mask,b,t)
            continue
        # Work on the smallest unresolved pair; choose a color with unknown slots.
        j=min((j for j,(_,ps) in enumerate(groups) if len(ps)>1),key=lambda j:len(groups[j][1]))
        a,ps=groups[j]
        # Prefer an unknown quantity. Among those, choose more uncertain slots
        # (baseline chose fewer); for known quantities choose fewer.
        options=[]
        for c in (0,1):
            slots=[i for i in range(n) if len({p[i]==c for p in ps})>1]
            if slots:
                options.append((len({p.count(c) for p in ps})==1,(-len(slots) if variant != "baseline" and len({p.count(c) for p in ps})>1 else len(slots)),c,slots))
        _,_,c,slots=min(options)
        # Worksheet: every other uncertain slot, starting at the left.
        # The two earlier variants used a contiguous half, plus count padding.
        if variant == "worksheet":
            mask = slots[::2]
        else:
            mask = slots[:(len(slots)+1)//2]
            if len({p.count(c) for p in ps})>1:
                cap=max(p.count(c) for p in ps)
                mask += [i for i in range(n) if i not in slots][:max(0,cap-len(mask))]
        def informative(mask):
            return len({(sum(p[i]==c for i in mask), min(p.count(c),len(mask)))
                        for p in ps})>1
        if variant != "worksheet" and not informative(mask):
            mask = slots[::2]
        if not informative(mask):
            mask = slots[:1]
        g=tuple(a+c if i in mask else null for i in range(n))
        b,t=play(g,'split uncertain color slots with null')
        if b==n:return rows
        filter_group(j,c,mask,b,t)
        assert len(groups[j][1])<len(ps), (rows,ps)
