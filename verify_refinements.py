"""Compare the mechanical refinements using the independent feedback oracle."""
import json
from pathlib import Path
from itertools import product
from collections import Counter
from peg_scan import solve
from verify_peg_scan import verify
from verify import oracle

def main():
    results=[]
    for n,k,limit in [(5,8,12),(4,6,10)]:
        for variant in ("small-first","large-first","fewest-first"):
            r=verify(n,k,limit,True,variant)
            r["variant"]=variant
            results.append(r)
            print(n,k,variant,r["mean"],r["maximum"],r["over_limit"],flush=True)
        # A direct paired comparison under identical opening orders.
        diff=Counter()
        for secret in product(range(k),repeat=n):
            def feedback(g):return oracle(secret,g)
            a=len(solve(n,k,feedback,variant="small-first"))
            b=len(solve(n,k,feedback,variant="large-first"))
            diff["improved" if b<a else "worsened" if b>a else "unchanged"]+=1
        print("large-group comparison",n,dict(diff),flush=True)
        results[-2]["paired_comparison_with_small_first"]=dict(sorted(diff.items()))
        assert results[-1]["over_limit"]==0
    Path("peg-refinements-results.json").write_text(json.dumps(results,indent=2)+"\n")

if __name__=="__main__":main()
