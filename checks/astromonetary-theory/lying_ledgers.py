#!/usr/bin/env python3
"""Money that is passed on, when ledgers lie: 80,000 worlds made up at random. (Section 7 and Appendix A.)

Astromonetary Theory: Money Constrained by Physical Law. Needs nothing but Python 3.
Run it with:   python3 lying_ledgers.py        (about a quarter of a minute)

Three to five stars, some honest and some not. A dishonest ledger may tell two stories, name whatever it likes, and give
away what it never had. A dishonest star says yes to every page. The honest ones confirm only one page with any number,
and only if it follows on from the last one that they confirmed. They go by a page once every star has confirmed it
together with all the pages behind it. Then we add up what the honest ones could pass on between them. It must never be
more than was made. For comparison we do the same without the waiting, and there it does go wrong.
"""
import random, time

def run(rnd, wait=True):
    n=rnd.randint(3,5); M=rnd.randint(1,10); stars=range(n)
    honest=[s for s in stars if rnd.random()<0.6] or [rnd.randrange(n)]
    H=set(honest)
    pages=[]              # (ledger,num,prev,names,to,amount)
    past=[]               # set of page ids strictly before
    cnt=[]                # what the rule counts
    def bal(s,view):      # view: set of page ids, closed
        b=M if s==0 else 0
        for p in view:
            if pages[p][4]==s: b+=cnt[p]
            if pages[p][0]==s: b-=cnt[p]
        return b
    def add(s,prev,names,to,a):
        pa=set()
        if prev is not None: pa|=past[prev]|{prev}
        for q in names: pa|=past[q]|{q}
        num=0 if prev is None else pages[prev][1]+1
        pages.append((s,num,prev,tuple(names),to,a)); past.append(pa); cnt.append(0)
        i=len(pages)-1; b=bal(s,{q for q in pa}); cnt[i]=a if a<=b else 0
        return i
    got={s:set() for s in stars}; conf={s:{} for s in H}     # conf[s][ledger]=list of confirmed pages
    knows={s:{t:set() for t in stars} for s in H}            # what t has told s that it has confirmed
    own={s:[] for s in H}
    def goes_by(s):
        if wait: ok={p for p in got[s] if all(p in knows[s][t] for t in stars)}|set(own[s])
        else: ok=set(got[s])|set(own[s])
        ch=True
        while ch:
            ch=False
            for p in list(ok):
                if not past[p]<=ok and p not in own[s]: ok.discard(p); ch=True
        # without waiting a star goes by the first story that it got: drop pages that contradict an earlier one
        if not wait:
            keep=set()
            for p in sorted(ok,key=lambda q:order[s].get(q,-1)):
                x=pages[p][0]
                if all(q==p or q in past[p] or p in past[q] for q in keep if pages[q][0]==x) and past[p]<=keep|{p}: keep.add(p)
            ok=keep|set(own[s])
        return ok
    order={s:{} for s in stars}
    def deliver(s,p):
        if p in got[s]: return
        got[s].add(p); order[s][p]=len(order[s])
        if s in H:
            ch=True
            while ch:            # confirm: only the first page that follows on from the last one confirmed
                ch=False
                for q in sorted(got[s],key=lambda q:order[s][q]):
                    x=pages[q][0]; L=conf[s].setdefault(x,[])
                    if (not L and pages[q][2] is None) or (L and pages[q][2]==L[-1]):
                        L.append(q); ch=True; break
    for step in range(rnd.randint(8,40)):
        r=rnd.random()
        if r<0.45:
            s=rnd.randrange(n); to=rnd.choice([t for t in stars if t!=s])
            if s in H:
                v=goes_by(s); b=bal(s,v)
                if b<=0: continue
                a=b if rnd.random()<0.5 else rnd.randint(1,b)
                prev=own[s][-1] if own[s] else None
                names=[p for p in v if pages[p][0]!=s]
                i=add(s,prev,names,to,a); own[s].append(i); deliver(s,i)
            else:
                mine=[p for p in range(len(pages)) if pages[p][0]==s]
                prev=rnd.choice(mine+[None]) if mine and rnd.random()<0.5 else (mine[-1] if mine else None)   # may tell another story
                cand=[p for p in range(len(pages)) if pages[p][0]!=s and p in got[s]]
                names=[p for p in cand if rnd.random()<0.7]
                add(s,prev,names,to,rnd.randint(1,10))
        elif r<0.85 and pages:
            s=rnd.randrange(n)
            for p in rnd.sample(range(len(pages)),min(len(pages),rnd.randint(1,6))): deliver(s,p)
        else:
            for s in H:
                for t in stars:
                    if t in H:
                        told={p for L in conf[t].values() for p in L}
                        knows[s][t]|={p for p in told if rnd.random()<0.8}
                    else: knows[s][t]|=set(range(len(pages)))    # a liar says yes to everything
    tot=sum(bal(s,goes_by(s)) for s in H)
    forks=sum(1 for x in stars if any(pages[p][0]==x and pages[q][0]==x and p!=q and p not in past[q] and q not in past[p] for p in range(len(pages)) for q in range(p)))
    moved=sum(1 for s in H for p in goes_by(s) if pages[p][0]!=s)
    neg=any(bal(s,goes_by(s))<0 for s in H)
    return tot>M, neg, forks>0, moved

if __name__ == "__main__":
    t = time.time(); rnd = random.Random(20261223); N = 80_000
    res = [run(rnd) for _ in range(N)]
    print(f"with the waiting:     {N:,} worlds, {sum(r[2] for r in res):,} of them with a ledger that tells two stories")
    print(f"                      honest stars could pass on too much in {sum(r[0] for r in res)}, and one had less than nothing in {sum(r[1] for r in res)}")
    bad = sum(r[0] or r[1] for r in res)
    rnd = random.Random(7); res = [run(rnd, False) for _ in range(N)]
    print(f"without the waiting:  {N:,} worlds, too much in {sum(r[0] for r in res)}")
    print(f"{time.time() - t:.0f} s")
    raise SystemExit(1 if bad else 0)
