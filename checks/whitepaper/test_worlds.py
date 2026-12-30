"""Tests for worlds_ref.py. (1) Beside a second model that works quite differently: it does nothing from day to day, works in exact fractions, and looks at an amount only when something happens to it. Each block's contents are also done once more in another order, and it makes no difference. (2) Made-up histories of three worlds, near and far, that hear from each other all the time and give each other coins, with messages that get lost: nobody who writes regularly ever loses anything, no box ever holds less than its world gives away, every gift that comes home is worth all of its amount if it's fetched in time, and every electron is accounted for after every block. Then the same without one part of the rule or another, to see that they're needed. (3) A world that sleeps for longer than a period, and wakes up, and whoever takes its gifts. And what if our ledger is gone one day? (4) The figures of the whitepaper on the pay of far miners.
usage: python3 test_worlds.py [how many histories]
Written by Claude, a model made by Anthropic (28 to 30 December 2026). No person has checked it yet."""
import copy, math, multiprocessing, random, sys
from fractions import Fraction as F
from worlds_ref import *

class Slow:
    """The second model. Every amount is [what it was, how old it was then, since when it lies there]. It's only looked at when something happens."""
    def __init__(s, P): s.P, s.box, s.home = P, {}, {}
    def f(s, a): return F(0) if a >= 2 * s.P else 1 - F(max(0, a - s.P), s.P)**2
    def age(s, t, d): return max(0, t - d - 1)
    def lies(s, n, t): b = s.box[n]; a = s.age(t, b["date"]); return b["x"] * s.f(max(a, b["was"])) / s.f(b["was"]) if s.f(b["was"]) else F(0)
    def happens(s, n, t, put=0, day=None, renews=True):
        b = s.box[n]; x = s.lies(n, t)
        if day is not None: b["named"] = max(b["named"], day)
        if renews: b["date"] = max(b["date"], min(t, b["named"] + s.P))
        b["x"], b["was"] = x + put, s.age(t, b["date"])
    def open(s, n, t, names): s.box[n] = dict(date=min(t, names + s.P), named=names, x=F(0), was=0)
    def fetch(s, n, start, amount, end, was, t): y, d = s.home[n, end]; return y * F(amount, end - was) * s.f(s.age(t, d))
    def parts(s, new, lay):
        """Which part of what's new can each one pay? In exact fractions, and asked from the other side: who is short? Whoever is not pays all of it. Those who are pass on what comes in, once around for each message."""
        due = {n: sum(x.values()) for n, x in new.items()}; short = []
        def part(n, k): return min(F(1), (lay[n] + sum(new[m].get(n, 0) * (part(m, k - 1) if m in short else 1) for m in new)) / due[n]) if k else F(0)
        def left(n): return lay[n] + sum(new[m].get(n, 0) * (part(m, len(new)) if m in short else 1) for m in new) - due[n]
        while True:
            more = [n for n in new if n not in short and left(n) < 0]
            if not more: return {n: part(n, len(new)) if n in short else F(1) for n in new}
            short += more

class Watched(Worlds):
    """Tells the test what the ledger itself has put into the boxes at the beginning of a day (new coins for the miners there)."""
    def begin_day(s, t):
        was = {n: b.into for n, b in s.boxes.items()}; Worlds.begin_day(s, t)
        for n, b in s.boxes.items():
            if b.into > was[n]: s.told(n, b.into - was[n], t)

def small(P=24, steps=4, cap=10**30): return Rules(cap=cap, tick_block=1, day=steps, period=P * steps, half=2 * P * steps, end=64 * P * steps)
def look(E): return dict(boxes={n: vars(b) for n, b in E.boxes.items()}, lots={k: (l[0], l[1], l[2], sorted(l[3])) for k, l in E.lots.items()}, idle={d: x for d, x in E.idle.items() if x}, dust=E.dust, wages=E.wages, prizes=E.prizes, coins=sorted((v, d, str(l)) for v, d, l in E.coins.values()))

def beside(seed, days=260):
    """Anything goes: messages that name what they like, alone or several together, gaps of any length, more given than there is."""
    r = random.Random(seed); E = Watched(small()); P = E.r.P; S = Slow(P); E.told = lambda n, x, t: S.happens(n, t, x, renews=False); E.START = 40; E.WEEK, E.LONG = 2, 6; most = 0; total = {}; height = {}; back = []; again = waits = 0
    for i in range(days * 4):
        does = []                                                # what this block does, as a list of things that can be done in any order
        def contents(E):
            nonlocal most, waits
            t = E.today(); lay = {n: S.lies(n, t) for n in E.boxes}; there = list(E.boxes)
            if len(E.boxes) < 4 and r.random() < .1: q = max(0, t - r.randint(0, P)); S.open(E.open(q), t, q)
            mine = [k for k, c in E.coins.items() if E.worth(k) > 10**6]
            if mine and there and r.random() < .3:
                k = r.choice(mine); w = E.worth(k); n = r.choice(there); x = r.randint(1, w); does.append(("give", k, n, x)); S.happens(n, t, x)
            while there and r.random() < .15:                    # a payment with one message or more
                those = {}
                for n in r.sample(there, r.randint(1, len(there))):
                    b = E.boxes[n]; new = {}; day = r.randint(max(0, t - 2 * P), t)
                    for to in [0] + [m for m in E.boxes if m != n]:
                        if r.random() < .5: total[n, to] = total.get((n, to), 0) + r.randint(10**6, 10**7 + b.coins * r.choice((1, 1, 1, 30))); new[to] = total[n, to]
                    if r.random() < .2: new = {to: x // 2 for to, x in new.items()}; total.update({(n, to): max(b.given.get(to, 0), x) for to, x in new.items()})          # sometimes one names less than has been booked
                    height[n] = height.get(n, 0) + 1; those[n] = dict(height=height[n], day=day, given=new, lists=sorted({r.randint(1, new[0]) for _ in range(r.choice((0, 0, 1, 3)))} | {new[0]}) if new.get(0) else None, work=t * 1000); there.remove(n)
                for n, m in those.items(): m["knows"] = {k: (those[k]["height"] if k in those else E.boxes[k].height) + r.choice((-1, 0, 0, 0, 1)) for k in E.boxes if k != n and r.random() < .3}
                does.append(("messages", those)); was = {(n, to): E.boxes[n].given.get(to, 0) for n, m in those.items() for to in m["given"]}
                fresh = {n: {to: x - was[n, to] for to, x in m["given"].items() if x > was[n, to]} for n, m in those.items() if m["given"]}; part = S.parts(fresh, lay)
                for n, m in those.items(): S.happens(n, t, day=m["day"])
                if any(n in part and part[n] < 1 and k in E.before and h > max(E.before[k][0], those[k]["height"] if k in those and those[k]["given"] else -1) for n, m in those.items() for k, h in m["knows"].items()): waits += 1; continue
                for n, x in sorted(fresh.items()):
                    for to, v in sorted(x.items()):
                        y = v * part[n]; S.happens(n, t, -y, renews=False)
                        if to in E.before: S.happens(to, t, y)
                        elif to: pass                                # a box that was opened in this very block gets nothing
                        else:
                            start = was[n, 0]
                            for end in [e for e in those[n]["lists"] if e > start]: S.home[n, end] = ((end - start) * part[n], t); a = r.randint(start, end - 1); back.append((t + r.randint(0, 2 * P + 3), n, a, r.randint(1, end - a), end, start, i)); start = end
            for g in [g for g in back if g[0] <= t and g[6] < i]:                                                     # (from the next block on)
                _, n, a, v, end, start, _ = g; q = E.worth_home(n, a, v); back.remove(g); y = S.fetch(n, a, v, end, start, t)
                if q is None: assert y < 10**3, (y, g); continue
                assert abs(q[1] - y) < 10**3, (q[1], float(y)); does.append(("fetch", n, a, v))
            def do(E, what):
                for w in what:
                    if w[0] == "give": x = E.spend(w[1]); E.give(w[2], w[3]); E.make(x - w[3], "m")
                    elif w[0] == "messages": assert E.messages(w[1]) is not None
                    else: E.make(E.spend_home(*w[1:]), "x")
            if len(does) > 1:                                    # once more in another order, on a copy
                told = E.told; E.told = None; C = copy.deepcopy(E); E.told = told; other = does[:]; r.shuffle(other); do(C, other); do(E, does); assert look(C) == look(E), (seed, i); again_[0] += 1
            else: do(E, does)
        again_ = [again]; E.block(stale=r.random() < .1, finder="m", named=["m"] * 3, contents=contents, work=1000); again = again_[0]; assert E.check(), (seed, i)
        t = (E.clock - 1) // E.r.DAY
        for n in list(S.box):
            if n not in E.boxes: assert S.lies(n, t) < 10**3, (seed, n, S.lies(n, t)); del S.box[n]; continue
            most = max(most, abs(E.boxes[n].coins - S.lies(n, t)))
    return most, again, waits

class Never(Worlds):
    """What if they never waited?"""
    def count(s, those): return Worlds.count(s, {n: dict(m, knows={}) for n, m in those.items()})

class Raises(Worlds):
    """What if a message that names no sums counted as if everything had been booked up to its block?"""
    def messages(s, those):
        ok = super().messages(those)
        for n, m in those.items():
            if not m["given"]: s.boxes[n].height = max(s.boxes[n].height, m["height"])
        return ok

class Told:
    """Notes for the test how much really moves from one box to another."""
    def messages(s, those):
        found = s.count(those); ok = super().messages(those)
        for n, x in (found[0].items() if ok else ()):
            for to, v in x.items(): s.moved[n, to] = s.moved.get((n, to), 0) + v * found[1][n][0] // found[1][n][1]
        return ok

class World:
    """One of three worlds that do what step 20 of the text says. It keeps a picture of each of its blocks: what it had given away, what it had read of the others, and which of our blocks it knew."""
    def __init__(w): w.into, w.out, w.read, w.home, w.blocks, w.sent, w.mail = 0, {}, {}, -1, [], -1, []

def honest(seed, days=500, lose=.0, kind=Worlds, together=True, cut=True, near=False, dies=False, along=False, thin=False, P=60, far=.93, naps=False, minds=True, gone=None, own_clock=False, signs=.0):
    """`kind`: when do sums have to wait? `together`: messages that need each other may come in together. `thin`: hardly anything lies in the boxes, and it goes back and forth all day. `cut`: each speaks of its last block before it heard of the end of our day (otherwise of its newest one, at an hour of its own). `near`: the three are neighbors, and light needs less than a block from one to the other. `dies`: one of them falls silent for good. `along`: each sends the others' messages along on which its own builds. `naps`: the first world sleeps for one to two periods, and wakes up. `minds`: a world gives away only what's sure to lie in its box here when word of it arrives (step 20). Otherwise it goes by its own books, and has never heard that something can decay here. `gone`: from that day on there's no ledger here anymore. `signs`: how many of its messages name no sums, because they aren't ready yet. `own_clock`: how a world reckons then when its word would get here, by its own clock or by the calendar of our last block."""
    r = random.Random(seed); E = type("E", (Told, kind), {})(small(P)); E.moved = {}; E.START, E.WEEK, E.LONG = 60, 2, 6; N = (1, 2, 3); R = P * 4 * far * .7; c = (r.uniform(-R, R) * .9, r.uniform(-R, R) * .9)
    pos = {n: (c[0] + r.uniform(-.3, .3), c[1] + r.uniform(-.3, .3)) if near else (r.uniform(-R, R), r.uniform(-R, R)) for n in N}; dist = lambda a, b: math.hypot(pos[a][0] - (pos[b][0] if b else 0), pos[a][1] - (pos[b][1] if b else 0))
    D = {n: math.ceil(dist(n, 0)) + 1 for n in N}; light = {(a, b): max(1, math.ceil(dist(a, b))) for a in N for b in N if a != b}; hour = {n: r.randrange(4) for n in N}; W = {n: World() for n in N}; posts, shown, pool, fetch, life = {}, {}, {n: {} for n in N}, [], {}
    res = dict(short=0, less=0, faded=0, gone=0, sums=0, sets=0, waited=0, proofs=0, fetched=0, left=0); death = r.randint(150, 250) * 4 if dies else None; last = {n: 0 for n in N}; nap = range(0) if not naps else range(a := r.randint(150, 200) * 4, a + int(P * 4 * r.uniform(1, 1.95))); res.update(misled=0, worst=0, held=0, still=0, last=0); end_here = gone * 4 if gone else 10**9
    def sure(n, i):
        """How much is sure to lie in the box of world n when word of its block i gets here? By the newest block of ours that it knows: what lay there, with what the others have given it since (unless our block shows the giver's box as decaying), less what it has given away since. And nothing, unless its box is whole and will be until then, by what it has written home itself."""
        w = W[n]; k = w.home
        if k not in shown or n not in shown[k]: return 0
        _, coins, date, booked = shown[k][n]; till = date + P
        for at, day in w.mail:
            if at > k and at // 4 <= till: till = max(till, min(at // 4 + P, day + 2 * P))
        if ((i + D[n]) if own_clock else k + 2 * D[n]) // 4 + (20 if lose else 3) > till: return 0                          # k + 2 D: when word gets here, by the calendar of our newest block that it knows
        return coins + sum(max(0, W[m].blocks[j][0].get(n, 0) - shown[k][m][3].get(n, 0)) for m, j in w.read.items() if m in shown[k] and E.age(k // 4, shown[k][m][2]) <= P) - sum(max(0, x - booked.get(to, 0)) for to, x in w.out.items())
    for i in range(days * 4):
        t = i // 4
        if E.opened == 3 and any(n not in E.boxes for n in N if not ((dies or naps) and n == 1)): res["gone"] = 3 - len(E.boxes); break
        def contents(E):
            if i == 4: E.open(0); E.open(0); E.open(0)
            mine = [k for k, x in E.coins.items() if x[2] == "m" and E.worth(k) > 10**6]
            if mine and len(E.before) == 3 and (r.random() < .1 if not thin else i == 8) and not (naps and i >= nap[0]): x = E.spend(r.choice(mine)); y = r.randint(1, x); E.give(r.choice(N), y); E.make(x - y, "m")
            for n, b in E.boxes.items():                         # until word comes from there, somebody here renews the box
                if b.height < 0 and i % 160 == 0: E.touch(b, t)
            if E.opened < 3: return
            for n in N: pool[n] = {h: m for h, m in pool[n].items() if n in E.boxes and (h > E.boxes[n].height or signs and any(x > E.boxes[n].given.get(to, 0) for to, x in m["given"].items()))}
            def hand_in(those):
                new, paid = E.count(those); res["short"] += sum(a < b for n, (a, b) in paid.items()); assert E.messages(those); res["proofs"] += len(those); res["sums"] += len(those)
                for n in those: last[n] = t
            for n in N:                                          # whoever has the newest message of a world hands it in
                if pool[n] and E.count({n: pool[n][max(pool[n])]}): hand_in({n: pool[n][max(pool[n])]})
            order = {n: sorted(pool[n]) if n not in E.heard and together else [] for n in N}                      # if its sums would have to wait, he looks for the newest ones that fit together
            newest = lambda n: order[n][-1] if order[n] else -1
            def fits(n): return not order[n] or all(k not in E.boxes or max(E.before[k][0], newest(k)) >= h for k, h in pool[n][newest(n)]["knows"].items())
            while not all(fits(n) for n in N):
                for n in N:
                    if not fits(n): order[n].pop()
            pick = {n: newest(n) if order[n] else None for n in N}
            those = {n: pool[n][h] for n, h in pick.items() if h is not None}
            if together and those: hand_in(those); res["sets"] += len(those) > 1
            for n in N:                                          # and if some don't fit yet, the newest one is a sign of life all the same
                if n not in E.heard and pool[n] and i % 40 == n: res["proofs"] += 1; E.messages({n: pool[n][max(pool[n])]})
                if n not in E.heard and n in life and n in E.boxes: res["proofs"] += 1; E.messages({n: life.pop(n)})
            for g in list(fetch):
                q = E.worth_home(*g[1:]) if t >= g[0] and i % 4 == 1 else None
                if q: fetch.remove(g); w = E.spend_home(*g[1:]); E.make(w, "x"); res["less"] += w < g[3]; res["fetched"] += 1
        if i < end_here: E.block(finder="m", named=["m"] * 3, contents=contents, work=1000); assert E.check()
        if i < end_here: shown[i] = {n: (b.into, b.coins, b.date, dict(b.given)) for n, b in E.boxes.items()}
        for n, w in W.items():                                   # one block of each world
            if dies and n == 1 and i >= death or naps and n == 1 and i in nap: w.blocks.append(w.blocks[-1]); continue
            k = i - D[n]
            if 0 <= k < end_here and n in shown[k]: w.home = k; w.into = shown[k][n][0]
            for _ in N:                                          # it reads the others' blocks, each only when it has read what that one builds on
                for m in N:
                    if m == n or len(W[m].blocks) <= i - light[n, m] or i < light[n, m]: continue
                    j = i - light[n, m]
                    while j > w.read.get(m, -1) and not (W[m].blocks[j][2] <= w.home and all(w.read.get(q, -1) >= h for q, h in W[m].blocks[j][1].items() if q != n)): j -= 1
                    if j > w.read.get(m, -1): w.read[m] = j
            ours = shown.get(w.home, {}); have = w.into + sum(max(W[m].blocks[j][0].get(n, 0), ours[m][3].get(n, 0) if m in ours else 0) for m, j in w.read.items()) - sum(w.out.values()); assert have >= 0 or kind is not Worlds or not minds      # by its own books: what we have put into its box, and what the others say or we have booked, less what it has given
            if minds or n > 1:
                x = sure(n, i); res["held"] += x != have and i > 640 and not (naps and n == 1); have = x
            if have > 1000 and r.random() < (.3 if not thin else .95) and not (naps and i > (days - 200) * 4):
                to = r.choice([0, 0] * (w.home > i - D[n] - 40) + [m for m in N if m != n]) if not thin else 0 if r.random() < .01 else r.choice([m for m in N if m != n]); a = r.randint(1, have) if not thin or to == 0 else have - r.randint(0, have // 10); start = w.out.get(to, 0); w.out[to] = start + a
                if to == 0: fetch.append((t + D[n] // 4 + r.randint(0, P - 9), n, start, a))
            if gone and i >= end_here + 2 * P * 4 and w.out != w.blocks[-1][0]: res["still"] += 1; res["last"] = max(res["last"], t)
            w.blocks.append((dict(w.out), dict(w.read), w.home))
            msg = lambda m, h: dict(height=h, day=max(0, W[m].blocks[h][2]) // 4, given={0: 0, **W[m].blocks[h][0]}, knows=dict(W[m].blocks[h][1]), work=h * 1000)
            if cut: end = (w.home + 1) // 4 * 4 - 1; go = w.home >= 0 and end > w.sent; h = max((j for j in range(len(w.blocks) - 1, -1, -1) if w.blocks[j][2] < end), default=None) if go else None
            else: go = w.home >= 0 and i % 4 == hour[n]; end = i; h = i
            if go and h is not None:
                w.sent = end; x = {(n, h): msg(n, h)}
                if along: x.update({(m, j): msg(m, j) for m, j in w.blocks[h][1].items()})
                w.mail = [y for y in w.mail if y[0] > w.home] + [((i if own_clock else w.home + D[n]) + D[n], max(0, w.blocks[h][2]) // 4)]
                if signs and r.random() < signs: x[n, h]["given"] = {}
                if r.random() >= lose: posts.setdefault(i + D[n], []).append(x)
        for x in posts.pop(i, []) if i < end_here else ():
            for (m, h), y in x.items():
                if y["given"] or not signs: pool[m][h] = y
                else: life[m] = y
        if E.opened == 3:
            for n in N:
                if not (dies and n == 1): res["waited"] = max(res["waited"], t - last[n]) if t > 160 else 0
            res["faded"] += i % 4 == 3 and sum(E.age(t, b.date) > P for n, b in E.boxes.items() if not ((dies or naps) and n == 1))
    if gone:                                                     # nothing gets lost between the worlds, and nothing is made: what each can still give away, and what's on its way
        k = end_here - 1; start = sum(shown[k][n][1] for n in N); have = sum(shown[k][n][1] + sum(max(0, W[m].blocks[-1][0].get(n, 0) - shown[k][m][3].get(n, 0)) for m in N if m != n) - sum(max(0, x - shown[k][n][3].get(to, 0)) for to, x in W[n].out.items()) for n in N) + sum(max(0, W[n].out.get(0, 0) - shown[k][n][3].get(0, 0)) for n in N); assert have == start
    res["left"] = sum(1 for g in fetch if g[0] + 40 < days)
    if naps:                                                     # when everything has been said: how much of what the sleeper gave straight to the others, and they counted on, has never moved?
        for n in (2, 3): x = W[1].blocks[W[n].read[1]][0].get(n, 0); gap = x - E.moved.get((1, n), 0); res["misled"] += gap > 0; res["worst"] = max(res["worst"], gap / x if x else 0)
    return res

def pay(seed, P=1024, first=100, years=60, growth=.03, swing=.0067, worlds=((1, .1, 0), (2, .05, 4.25), (3, .05, 12))):
    """What does the same work earn on another world, as a part of what it would have earned here on the day when it was done? The figures of Appendix B, New coins for other worlds. (One block is a day here, and P of them are 25.72 years.)"""
    r = random.Random(seed); Y = P / 25.7201; E = Watched(Rules(cap=2**236, tick_block=1, day=1, period=P, half=P, end=32 * P)); E.WEEK, E.LONG = P // 1024, P // 128; E.START = int(10 * Y); lead = int((first - 30) * Y); a, b = int(first * Y), int((first + years) * Y); level = 0.0; total = {n: 0 for n, _, _ in worlds}; done = {n: {} for n in total}; posts = {}; got = {n: 0 for n in total}; home = {}
    def told(n, x, t): got[n] += x * (t > a)
    E.told = told
    for t in range(b):
        level += r.gauss(growth / Y, swing * (365.25 / Y)**.5); w = int(1e15 * math.exp(level))
        def contents(E):
            if t == lead:
                for n, part, _ in worlds:
                    E.open(t); need = int(E.r.out(t) * part)
                    for k in sorted(E.coins, reverse=True):
                        if need <= 0: break
                        x = E.spend(k); y = min(x, need); need -= y; E.give(n, y); E.make(x - y, "m")
                    assert need <= 0
            newest = {n: (h, day, work) for n, h, day, work in posts.pop(t, [])}
            for n, (h, day, work) in newest.items(): assert E.message(n, h, day, work=work)
        E.block(finder="m", named=["m"], contents=contents, work=w if t < lead else int(w * (1 - sum(p for _, p, _ in worlds))))
        if t % 97 == 0 or t == b - 1: assert E.check()
        for n, part, d in worlds:
            if t >= lead: total[n] += int(w * part); done[n][t] = int(w * part); light = round(d * Y); posts.setdefault(t + max(1, light), []).append((n, t, max(0, t - light), total[n]))
        home[t] = (E.today_new, E.today_work)
    res = {}
    for n, part, d in worlds:
        light = max(1, round(d * Y)); res[n] = got[n] / sum(done[n].get(j, 0) * home[j][0] / home[j][1] for j in range(a - light, b - light) if j in done[n])
    return res

def one(x): return honest(x[0], **x[1])

if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 40; crew = multiprocessing.Pool()
    x = [beside(sd) for sd in range(N)]; print("1. %d histories in which anything goes, beside the second model: the two never differ by more than %.0f electrons in a box (out of 10^30), and every electron is accounted for after every block. (In %d payments with messages, the sums had to wait.) %d blocks were done once more in another order, and it made no difference" % (N, max(a for a, _, _ in x), sum(c for _, _, c in x), sum(b for _, b, _ in x)), flush=True)
    print("2. Three worlds that hear from each other all the time and write home once a day. How often does a box hold less than its world gives away, how many gifts bring less than their amount, on how many days has a box begun to decay, how many worlds are cut off for good? And what's the longest time that a world's sums had to wait?", flush=True)
    for how, k in (("as in the text, far apart, no message gets lost", {}), ("as in the text, near neighbors", dict(near=True)), ("as in the text, far apart, 40% of all messages get lost", dict(lose=.4)), ("as in the text, near neighbors, 40% get lost", dict(near=True, lose=.4)),
                   ("as in the text, near neighbors, hardly anything in the boxes, and it goes back and forth all day", dict(near=True, thin=True)), ("the same, 40% of all messages get lost", dict(near=True, thin=True, lose=.4)), ("the same, no message gets lost, but they can't come in together", dict(near=True, thin=True, together=False)),
                   ("no message gets lost, and they can, but each world writes at an hour of its own, about its newest block", dict(near=True, thin=True, cut=False)), ("the same, and each sends along the others' messages on which its own builds", dict(near=True, thin=True, cut=False, along=True)),
                   ("as in the text, near neighbors, one of them falls silent for good, and the others send its last message along", dict(near=True, dies=True, along=True)), ("the same, but nobody sends it along", dict(near=True, dies=True)),
                   ("near neighbors, 40% get lost, if sums never waited", dict(near=True, lose=.4, kind=Never, together=False)),
                   ("as in the text, far apart, no message gets lost, but half of them name no sums, because these aren't ready yet", dict(signs=.5)),
                   ("the same, if such a message counted as if everything had been booked up to its block", dict(signs=.5, kind=Raises))):
        tot = {}
        for x in crew.map(one, [(sd, k) for sd in range(N)]):
            for q, v in x.items(): tot[q] = max(tot.get(q, 0), v) if q == "waited" else tot.get(q, 0) + v
        print("   %s: %d, %d, %d and %d, and %d days (%d messages checked, %d times several that needed each other, %d gifts fetched at home, %d that should have been and weren't. From day 160 on, a world could give away less than what its own books said in %d blocks%s)" % (how, tot["short"], tot["less"], tot["faded"], tot["gone"], tot["waited"], tot["proofs"], tot["sets"], tot["fetched"], tot["left"], tot["held"], ": those farther away than five sixths of a period, because the margin for lost messages is a third of a period here" if tot["held"] and k.get("lose") and not k.get("near") else ""), flush=True)
    print("3. One of three worlds sleeps for one to two periods, and wakes up. How many of the others count on more than ever moves, how much of it is missing at worst, how often does a box hold less than its world gives away, and how many gifts bring less than their amount?", flush=True)
    for how, k in (("It gives away what its own books say, near neighbors", dict(near=True, minds=False)), ("the same, far apart", dict(minds=False)), ("the same, far apart, 40% of all messages get lost", dict(lose=.4, minds=False)), ("As in the text, near neighbors", dict(near=True)), ("as in the text, far apart", {}), ("as in the text, far apart, 40% of all messages get lost", dict(lose=.4))):
        x = crew.map(one, [(sd, dict(k, naps=True, days=800, along=True)) for sd in range(N)])
        print("   %s: %d of %d, %.0f%%, %d times, and %d gifts" % (how, sum(y["misled"] for y in x), 2 * N, 100 * max(y["worst"] for y in x), sum(y["short"] for y in x), sum(y["less"] for y in x)), flush=True)
    print("   And if there's no ledger here anymore from day 300 on? (Nobody sends anything home anymore once he hasn't heard from us for ten days longer than usual.) In how many blocks do the three still give something away after day 420, which is two periods later, and when was the last time?", flush=True)
    for how, k in (("each reckons by its own clock, near", dict(near=True, own_clock=True)), ("by the calendar of our last block, near", dict(near=True)), ("each by its own clock, far apart", dict(own_clock=True)), ("by the calendar of our last block, far apart", {})):
        x = crew.map(one, [(sd, dict(k, gone=300, days=1000)) for sd in range(N)]); print("   %s: %d blocks, on day %d of 1000" % (how, sum(y["still"] for y in x), max(y["last"] for y in x)), flush=True)
    x = [pay(sd) for sd in range(max(3, N // 10))]; print("4. The same work earns, as a part of what it would have earned here on the day when it was done, between the years 100 and 160 (%d histories): %s" % (len(x), ", ".join("%.0f%% %s" % (100 * sum(y[n] for y in x) / len(x), name) for n, name in ((1, "next door"), (2, "at the nearest star"), (3, "12 light-years away")))))
