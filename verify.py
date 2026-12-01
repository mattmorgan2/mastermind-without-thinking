"""Exhaustively replay every secret with an independent duplicate-safe scorer."""
import argparse
from collections import Counter
from itertools import product
import json
from pathlib import Path
from strategy import solve, score

def oracle(secret, guess):
    """Exact matches consumed first; then consume each remaining match once."""
    remaining = [s for s,g in zip(secret,guess) if s != g]
    unmatched = [g for s,g in zip(secret,guess) if s != g]
    exact = len(secret)-len(remaining)
    misplaced = 0
    for g in unmatched:
        if g in remaining:
            remaining.remove(g)
            misplaced += 1
    return exact, misplaced

def run(n,k,limit,variant):
    hist=Counter()
    failures=Counter()
    deficit=0
    worst=[]
    for secret in product(range(k),repeat=n):
        def feedback(guess):
            assert len(guess)==n and all(0<=x<k for x in guess)
            result=oracle(secret,guess)
            assert result==score(secret,guess)
            return result
        rows=solve(n,k,feedback,variant=variant)
        assert rows[-1][0]==secret and rows[-1][1:3]==(n,0)
        assert len({r[0] for r in rows})==len(rows), rows
        length=len(rows)
        hist[length]+=1
        opened=[r for r in rows if r[3]=='open pair']
        if len(opened)==k//2 and sum(r[1]+r[2] for r in opened)<n:
            deficit+=1
        if length>limit:
            failures['+'.join(map(str,sorted(Counter(secret).values(),reverse=True)))]+=1
        if not worst or length>len(worst[0]['trace']):
            worst=[]
        if (not worst or length==len(worst[0]['trace'])) and len(worst)<3:
            worst.append({'secret':secret, 'trace':rows})
    assert sum(hist.values()) == k**n
    return dict(positions=n,colors=k,variant=variant,limit=limit,codes=k**n,
                histogram=dict(sorted(hist.items())),mean=sum(i*q for i,q in hist.items())/k**n,
                maximum=max(hist),over_limit=sum(failures.values()),
                failure_multiplicities=dict(sorted(failures.items())),
                opening_deficit_codes=deficit,worst_examples=worst)

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--variant',choices=['baseline','refined','worksheet','all'],default='all')
    p.add_argument('--output',default='results.json')
    args=p.parse_args()
    variants=['baseline','refined','worksheet'] if args.variant=='all' else [args.variant]
    results=[]
    for variant in variants:
        for n,k,limit in [(4,6,10),(5,8,12)]:
            result=run(n,k,limit,variant)
            results.append(result)
            print({k:v for k,v in result.items() if k!='worst_examples'},flush=True)
            if variant!='baseline':
                assert result['over_limit']==0
    Path(args.output).write_text(json.dumps(results,indent=2)+'\n')
if __name__=='__main__':main()
