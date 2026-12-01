"""Experimental peg-by-peg, keep-correct-pegs method (no arrangement lists)."""
def solve(n,k,feedback,*,force=True,variant="fewest-first"):
    if (n,k) not in ((5,8),(4,6)):
        raise ValueError("Supported settings: 5/8 and 4/6")
    if variant not in ("original", "small-first", "large-first", "fewest-first"):
        raise ValueError("Unknown peg-scan variant")
    # Preserve the previous published algorithm as a reproducible control.
    if not force:
        variant="original"
    h=n//2; rows=[]; pairs=[]; locked=[None]*n; counts={}
    def play(row,why):
        g=tuple(row)
        b,w=feedback(g)
        rows.append((g,b,w,why))
        return b,b+w
    total=0
    for a in range(0,k,2):
        b,t=play([a]*h+[a+1]*(n-h),'open pair')
        if b==n:return rows
        pairs.append([a,b,t-b,t])
        total+=t
        if total==n:break
    # Exact count for a single-hit pair, zero pair, or a fully credited opening.
    # If some dots are missing, at most one color can exceed its cap (n=4 or 5).
    for a,b,w,t in pairs:
        if t==0:
            counts[a]=counts[a+1]=0
    null=next((c for c in range(k) if c>=2*len(pairs) or counts.get(c)==0),None)
    def mono(c):
        b,t=play([c]*n,'count color')
        counts[c]=t
        return t
    if total<n:
        # Test only a color whose opening copies could have been exhausted.
        deficit=n-total
        for group in pairs:
            a,b,w,t=group
            for c,cap in [(a,h),(a+1,n-h)]:
                if t<cap:continue
                q=mono(c)
                if q==n:return rows
                if q>cap:
                    assert q-cap==deficit
                    group[2]+=deficit
                    group[3]+=deficit
                    deficit=0
                    break
            if not deficit:break
        assert deficit==0
    if null is None:
        null=next((c for c in range(k) if counts.get(c)==0),None)
    if null is None:
        # A one-dot pair contains exactly one peg, so either member is absent.
        a,b,w,t=next(p for p in pairs if p[3]==1)
        # For null discovery, use the smaller side of a single-dot row.
        # Its full-row count test costs one move either way.
        c=a+int(variant!="original" and n==5 and bool(w))
        other=2*a+1-c
        q=counts[c] if c in counts else mono(c)
        assert q in (0,1)
        counts[other]=1-q
        null=c if q==0 else other
    # Deal with simple rows before busier ones. Ties retain opening order.
    ordered_pairs=sorted(pairs,key=lambda p:p[3]) if variant=="fewest-first" else pairs
    for a,b,w,t in ordered_pairs:
        need=[b,w]  # index 0 = black, 1 = white on opening row
        found={a:0,a+1:0}
        ruled={a:set(),a+1:set()}
        def kind(c,i):return int((c==a)!=(i<h))
        def places(c):
            return [i for i in range(n) if locked[i] is None and i not in ruled[c] and need[kind(c,i)]>0 and found[c]<counts.get(c,n)]
        def lock(c,i):
            assert locked[i] is None and need[kind(c,i)]>0
            locked[i]=c
            found[c]+=1
            need[kind(c,i)]-=1
        def propagate():
            while sum(need):
                # When a color's quota is used, assign the rest to its partner.
                for c in (a,a+1):
                    if c in counts:
                        counts[2*a+1-c]=t-counts[c]
                if not force:return
                changed=False
                for j in (0,1):
                    if not need[j]:continue
                    # The original row (black) or inverted row (white):
                    # if the number of available positions equals dots remaining,
                    # put those pegs in place.
                    opts=[(c,i) for c in (a,a+1) for i in places(c) if kind(c,i)==j]
                    assert len(opts)>=need[j],(rows,locked,need,opts)
                    if len(opts)==need[j]:
                        for c,i in opts:lock(c,i)
                        changed=True;break
                if changed:continue
                for c in (a,a+1):
                    if c in counts and counts[c]-found[c]>0:
                        opts=places(c)
                        if len(opts)==counts[c]-found[c]:
                            for i in opts:lock(c,i)
                            changed=True;break
                if not changed:return
        # Within a color, slide left to right. A single-dot row uses
        # the fixed two/three-peg rule, not a comparison of candidate sets.
        order=(a,a+1)
        if variant!="original" and n==5 and t==1:
            large_first=variant in ("large-first","fewest-first")
            if bool(w)!=large_first:
                order=(a+1,a)
        for c in order:
            while sum(need):
                propagate()
                if not sum(need):break
                # Two remaining holes, one black and one white in this pair:
                # choose first color in first hole, then fill the other hole
                # to spend the opposite dot. Toggle both if necessary.
                if variant!="original" and locked.count(None)==2 and need==[1,1]:
                    i,j=[i for i,v in enumerate(locked) if v is None]
                    g=locked.copy()
                    g[i]=a
                    g[j]=a if (i<h)!=(j<h) else a+1
                    if tuple(g) not in [r[0] for r in rows]:
                        exact,hit=play(g,'finish both holes')
                        if exact==n:return rows
                    g[i],g[j]=2*a+1-g[i],2*a+1-g[j]
                    exact,hit=play(g,'invert both holes')
                    assert exact==n,(rows,locked,need)
                    return rows
                opts=places(c)
                if not opts:
                    if c not in counts:counts[c]=found[c]
                    break
                i=opts[0]
                base=sum(v is not None for v in locked)
                g=[null if v is None else v for v in locked]
                g[i]=c
                exact,hit=play(g,'add one peg')
                if exact==n:return rows
                if exact==base+1:
                    lock(c,i)
                elif hit==base:
                    counts[c]=found[c]
                    break
                else:
                    assert exact==base and hit==base+1
                    ruled[c].add(i)
                    # Tested one additional copy; there is at least one elsewhere.
                    if force and len(places(c))==1:
                        lock(c,places(c)[0])
            propagate()
        assert sum(need)==0,(rows,locked,need)
    assert all(v is not None for v in locked)
    b,t=play(locked,'submit complete board')
    assert b==n
    return rows

