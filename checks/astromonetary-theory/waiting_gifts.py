#!/usr/bin/env python3
"""A rule that lets a gift wait, if it names the one payment that it waits for. (Appendix A, *Three other ways*.)

Astromonetary Theory: Money Constrained by Physical Law. Needs nothing but Python 3.
Run it with:   python3 waiting_gifts.py        (a few seconds)

An ordinary gift counts if the pages behind it cover it. A gift that waits names a ledger, and waits for the first
payment to its giver there that comes after the newest page that the giver had read. If several wait for one payment,
they are served in the order in which the giver wrote them, each if it still fits. Each world is a few ledgers with gifts
of both kinds, made up at random, and each star has seen a different part of it. We look for the same mistakes as in
small_worlds.cpp, and for a gift that counted once and later did not. Then we put a mistake in on purpose, to see that the
program would find one: gifts that wait are not taken away from their giver.
"""
import random, time

def closed(world, v):
    v=list(v); ch=True
    while ch:
        ch=False
        for s,L in enumerate(world):
            for k in range(v[s]):
                for o,n in enumerate(L[k]['read']):
                    if n>v[o]: v[o]=n; ch=True
    return tuple(v)
def make_world(rng,S,n):
    W=[[] for _ in range(S)]; know=[[0]*S for _ in range(S)]
    for _ in range(n):
        s=rng.randrange(S)
        for o in range(S):
            if o!=s and rng.random()<.6:
                know[s][o]=max(know[s][o], rng.randint(0,len(W[o])))
        v=list(closed(W,[len(W[i]) if i==s else know[s][i] for i in range(S)]))
        for o in range(S):
            if o!=s: know[s][o]=v[o]
        t=rng.choice([x for x in range(S) if x!=s]); w=None
        if rng.random()<.5: w=rng.choice([x for x in range(S) if x!=s])
        W[s].append(dict(to=t,amt=rng.randint(1,4),read=tuple(len(W[s]) if i==s else know[s][i] for i in range(S)),wait=w))
    return W
def past(W,s,k): return W[s][k]['read']          # own earlier entries (k of them) and what was read
def target(W,s,k):
    e=W[s][k]['wait']; 
    for j in range(W[s][k]['read'][e],len(W[e])):
        if W[e][j]['to']==s: return (e,j)
    return None
def evaluate(W,view,made,memo,deduct=True):
    """which entries of the view count; least solution for those that wait"""
    if view in memo: return memo[view]
    S=len(W); cnt=set()
    for s in range(S):
        for k in range(view[s]):
            g=W[s][k]
            if g['wait'] is None and g['amt']<=balance(W,past(W,s,k),s,made,memo,deduct): cnt.add((s,k))
    while True:
        new=set(cnt); left={}
        for s in range(S):
            for k in range(view[s]):                       # in the order in which the giver wrote them
                g=W[s][k]
                if g['wait'] is None: continue
                x=target(W,s,k)
                if x is None or x[1]>=view[x[0]] or x not in cnt: continue
                r=left.get(x,W[x[0]][x[1]]['amt'])
                if g['amt']<=r: left[x]=r-g['amt']; new.add((s,k))
        if new==cnt: break
        cnt=new
    memo[view]=cnt; return cnt
def balance(W,view,s,made,memo,deduct=True):
    c=evaluate(W,view,made,memo,deduct); b=made[s]
    for (o,k) in c:
        g=W[o][k]
        if g['to']==s: b+=g['amt']
        if o==s and (g['wait'] is None or deduct): b-=g['amt']
    return b
def run(seed,N,S,nmax,deduct=True):
    rng=random.Random(seed); bad=neg=paid=changed=0
    for _ in range(N):
        W=make_world(rng,S,rng.randint(2,nmax)); made=[rng.randint(0,6)]+[rng.choice([0,0,2]) for _ in range(S-1)]; memo={}
        tot=0; views=[]
        for s in range(S):
            v=closed(W,[len(W[i]) if i==s else rng.randint(0,len(W[i])) for i in range(S)]); views.append(v)
            b=balance(W,v,s,made,memo,deduct); neg+=b<0; tot+=max(b,0)
            c=evaluate(W,v,made,memo,deduct); paid+=any(W[o][k]['wait'] is not None for (o,k) in c)
        bad+=tot>sum(made)
        # what counts in a view goes on counting in every larger one
        full=tuple(len(L) for L in W); cf=evaluate(W,full,made,memo,deduct)
        changed+=any(not (evaluate(W,v,made,memo,deduct)<=cf) for v in views)
        # and with every page read, nothing goes missing
        assert not deduct or sum(balance(W,full,s,made,memo,deduct) for s in range(S))==sum(made)
    return dict(worlds=N,stars=S,unsafe=bad,below_nothing=neg,views_with_a_paid_waiting_gift=paid,later_undone=changed)

if __name__ == "__main__":
    t = time.time(); ok = True
    for seed, N, stars, most in ((11, 60_000, 3, 8), (12, 40_000, 4, 10)):
        got = run(seed, N, stars, most); print(got); ok &= got["unsafe"] == got["below_nothing"] == got["later_undone"] == 0
    print("with the mistake put in on purpose:", run(13, 3_000, 3, 8, deduct=False))
    # One false page: the Earth (0) makes ten. Tau Ceti (1) writes a gift of 1,000 that waits for the Earth, then ten for Vega (2).
    W = [[dict(to=1, amt=10, read=(0, 0, 0), wait=None)],
         [dict(to=2, amt=1000, read=(0, 0, 0), wait=0), dict(to=2, amt=10, read=(0, 1, 0), wait=0)], []]
    print("after one false page Vega still gets", balance(W, (1, 2, 0), 2, [10, 0, 0], {}), "of 10")
    print(f"{time.time() - t:.0f} s")
    raise SystemExit(0 if ok else 1)
