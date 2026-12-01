"""Independently verify the peg scan variants on every ordered secret."""
import json
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
from peg_scan import solve
from verify import oracle

def equality_pattern(secret):
    names={}
    return tuple(names.setdefault(x,len(names)) for x in secret)

def verify(n,k,limit,force,variant="original"):
    histogram=Counter()
    failures=Counter()
    shape_totals=Counter()
    shape_failures=Counter()
    worst=None
    for secret in product(range(k),repeat=n):
        def feedback(guess):
            assert len(guess)==n and all(0<=c<k for c in guess)
            return oracle(secret,guess)
        rows=solve(n,k,feedback,force=force,variant=variant)
        assert rows[-1][0]==secret and rows[-1][1:3]==(n,0)
        assert len({r[0] for r in rows})==len(rows),rows
        length=len(rows)
        histogram[length]+=1
        shape=equality_pattern(secret)
        shape_totals[shape]+=1
        if length>limit:
            failures[tuple(sorted(Counter(secret).values(),reverse=True))]+=1
            shape_failures[shape]+=1
        if worst is None or length>len(worst['trace']):
            worst={'secret':secret,'trace':rows}
    assert sum(histogram.values())==k**n
    return dict(positions=n,colors=k,limit=limit,forced_fill=force,codes=k**n,
                mean=sum(i*v for i,v in histogram.items())/k**n,
                maximum=max(histogram),histogram=dict(sorted(histogram.items())),
                over_limit=sum(failures.values()),
                failure_multiplicities={'+'.join(map(str,x)):v for x,v in sorted(failures.items())},
                equality_shapes=len(shape_totals),
                shapes_always_over_limit=sum(shape_failures[x]==v for x,v in shape_totals.items()),
                worst_color_order_failure_probability=max(shape_failures[x]/v for x,v in shape_totals.items()),
                worst_example=worst)

def main():
    results=[verify(n,k,limit,force) for n,k,limit in [(5,8,12),(4,6,10)] for force in (False,True)]
    print(json.dumps(results,indent=2))
    Path('peg-scan-results.json').write_text(json.dumps(results,indent=2)+'\n')

if __name__=='__main__':main()
