"""A small made-up universe in which all the rules run together: Earth, two to four worlds that have a box there, and C, whose box lies on B's ledger. Each has blocks of its own length. Everybody is honest.
Payments, renewals, locks, deposits, prizes, layers, gifts, heartbeats and new coins for other worlds, stale blocks and near misses. Letters get lost, come late, twice, or in the wrong order,
some gifts wait for years, worlds fall silent, miners leave, and wallets make mistakes.
What is checked, to the last electron. After every block: nothing is lost or made on any ledger, no coin or gift is spent twice, no lock opens too early, and both prices, the room in a block and the count behind the difficulty come out the same when they are worked out another way. After every eighth of Earth's: every world counts on just what
lies in its box at home, together with what is still on its way (unless it relied on somebody who had slept too long, and gave away more than his box still held). On all ledgers together, people never have more coins than have come out, even after boxes have run out. And whoever keeps writing loses nothing.
    python3 made_up_lives.py 0 200         two hundred short lives, all of them different (two to three minutes)
    python3 made_up_lives.py poor 0 60     lives in which neighbors pass on nearly everything they have, at once, and four letters in ten get lost (one minute)
    python3 made_up_lives.py long 1        two hundred years, a line for every six of them, with worlds that fall silent (some nine minutes; long 2: without)
    python3 made_up_lives.py real          Earth alone, the first two days with all the real numbers (a minute)
Written by an AI (Claude, December 2026). No person has checked it yet."""
import bisect, math, random
from collections import Counter
from all_the_rules import *

class World:
    def __init__(w, u, name, home, distance, power=1.0, first=(None, None, None)):
        w.u, w.name, w.home, w.D, w.power, w.r, w.named = u, name, home, distance, power, u.r, first            # named: how long its blocks take at first, how large they are, and how fast its difficulty adjusts (7.1, 7.5, 7.2)
        w.L = Ledger(u.r, name, home.L if home else None, *first); w.pace = w.L.BLOCK; w.children, w.pages, w.letters, w.pool, w.wait, w.post, w.due = [], deque(), [], [], [], [], []
        w.number, w.silent, w.serial, w.strays, w.over = None, [], 0, [], False; w.next = None; w.once, w.wrote, w.kept, w.closed = set(), -1, {}, []       # closed: where its lists of gifts home end. post: what other worlds have written to us. kept: their newest messages
        if home: home.children.append(w)
        n = u.rnd.randint(2, 6); q = [u.rnd.random() for _ in range(n)]; w.miners = [(x / sum(q), int(u.r.AIM * math.exp(u.rnd.gauss(u.grow, .5)))) for x in q]
    def miner(w): return w.u.rnd.choices(range(len(w.miners)), [m[0] for m in w.miners])[0]
    def plan(w, now):                                                               # when does the next block come? (7.2: the longer one waits, the easier the target)
        L, r = w.L, w.r; e = w.u.rnd.expovariate(1); b = L.late / ONE / L.EASE; half = L.EASE * L.BLOCK; k = math.log(2) / half; x = 0.0
        edges = sorted({z - now for a, d, _, who in w.u.away if who is w for z in (a, a + d) if z > now} | {float(r.PAUSE)}) + [math.inf]
        for z in edges:                                                             # up to the moment when somebody comes or goes, or when waiting doesn't help anymore
            rate = w.power * w.u.leave(w, now + x + 1) / w.pace * 2.0 ** max(-900, min(900, b + min(x, r.PAUSE) / half))
            if x >= r.PAUSE: step = e / rate
            else: step = math.log1p(e * k / rate) / k
            if x + step <= z: x += step; break
            e -= rate * (z - x) if x >= r.PAUSE else rate / k * math.expm1((z - x) * k); x = z
        w.next = now + max(1, int(x))
    # ---- what miners find besides
    def finds(w):
        L, R, u = w.L, w.u.rnd, w.u; h = len(L.blocks)
        if not h: return
        def one(stale):
            w.serial += 1; i = w.miner(); parent = h - 1
            if w.strays and R.random() < (.35 if stale else .06): parent = R.choice(w.strays[-3:])
            x = Found((L.name, "x", w.serial), L.name if R.random() > .002 else "elsewhere", parent, ("key", w.name + "m%d" % i), int(w.miners[i][1] * R.uniform(.9, 1.1)), u.vote(w), stale)
            if stale: w.strays.append(x.name)
            late = 0 if R.random() < .8 else R.choice((1, 1, 2, 3, 5, 9, 16, 17, 20)); w.pool.append((h + late, x))
        for _ in range(u.poisson(u.near)): one(False)
        while R.random() < u.stale: one(True)
        w.strays = w.strays[-6:]
    # ---- what the people do
    def owners(w): return ("key", w.name + "o%d" % w.u.rnd.randrange(12))
    def lock(w, t):
        R = w.u.rnd; k = R.random()
        if k < .9: return w.owners()
        if k < .94: return ("deposit", w.owners()[1], R.randint(0, w.r.P // 2 + 1))
        if k < .97: return ("day", w.owners()[1], t + R.randint(1, w.r.P))
        return ("rest", w.owners()[1], R.randint(1, w.r.P // 2 + 1))
    def worth(w, n, t): v, d, _ = w.L.coins[n]; return w.r.left(v, age(t, d))
    def there(w, child):                                                   # a target on the ledger of a child world: somebody's lock, or on into the next box
        R = w.u.rnd
        on = [c for c in child.children if not c.over]
        if on and R.random() < .4:
            c = on[0]
            if c.number: return ("box", c.number, ("lock", c.owners()))             # (9.2: only into a box that is open)
        return ("lock", child.owners())
    def people(w, now):
        L, R, r, u = w.L, w.u.rnd, w.r, w.u; out = []
        if not L.blocks or not L.coins: return out
        t = L.blocks[-1][1]; coins = list(L.coins); price = lambda size, places=2: two_to(L.s, r.DOUBLE * ONE, size) + two_to(L.z, r.DOUBLE * ONE, places)
        def good(n): return L.opened(L.coins[n][2], L.coins[n][1], t)
        def pay(**k):
            size = u.size + 96 * len(k.get("spends", ())) + 1000 * len(k.get("fetches", ())); return Pay(t - 1, size=size, most=k.pop("most", price(size, 2) // 2 if R.random() < .03 else price(size * 4, 4 * (len(k.get("makes", ())) + 2)) * R.choice((1, 3, 30)) + 9), tip=k.pop("tip", R.choice((0, 0, 1, u.size))), rest=k.pop("rest", w.lock(t)), **k)
        for _ in range(u.poisson(u.busy) + (R.randint(20, 60) if R.random() < u.rush else 0)):
            pick = [n for n in R.sample(coins, min(len(coins), R.choice((1, 1, 1, 2, 3)))) if good(n)]; have = sum(w.worth(n, t) for n in pick)
            if not have: continue
            k = R.random(); some = lambda: R.randint(1, max(1, have * 9 // 10))
            if k < .40:                                                             # an ordinary payment
                v = some(); makes = [(v, w.lock(t))]
                if R.random() < .3 and have - v > 100: makes.append((R.randint(1, max(1, (have - v) * 4 // 5)), w.owners()))
                if R.random() < .02 and have > 100: makes = [(have // 60, w.owners()) for _ in range(R.randint(5, 40))]        # somebody pays many at once
                p = pay(spends=pick, makes=makes)
            elif k < .55:                                                           # a renewal: the oldest coin of a few
                n = min(R.sample(coins, min(len(coins), 8)), key=lambda n: L.coins[n][1])
                if not good(n) or not w.worth(n, t): continue
                p = pay(spends=[n], rest=L.coins[n][2] if L.coins[n][2][0] != "day" else w.owners())
            elif k < .72 and w.children and (not w.home or R.random() < .4):        # a gift to a world that has its box here
                c = R.choice([c for c in w.children if not c.over])
                if now < c.born or c.number and R.random() < u.poor * .9: continue
                where = lambda: ("box", c.number, w.there(c)) if c.number and R.random() < .95 else ("new", c.name, w.there(c))
                p = pay(spends=pick, gifts=[(some(), where())] if R.random() < .8 else [(max(1, have // 12), where()) for _ in range(R.randint(2, 8))])
            elif k < .72 and w.home:                                                # a gift home, or straight to another world
                most = L.may_pass_on()
                if most <= 0 and R.random() < .8: continue                          # (now and then somebody tries all the same)
                others = [c for c in w.home.children if c is not w and c.number and not c.over and L.page and c.number in L.page.alive]; to = ("home", ("lock", w.home.owners()))
                if others and R.random() < .5: c = R.choice(others); to = ("out", c.number, w.there(c)) if R.random() < .7 else ("home", ("box", c.number, w.there(c)))
                if most > 0 and R.random() < u.poor:                                # nearly everything that is there goes away at once
                    pick = [n for n in sorted(coins, key=lambda n: -w.worth(n, t))[:6] if good(n)]; have = sum(w.worth(n, t) for n in pick)
                    if have > 9: out.append(pay(spends=pick, gifts=[(min(have * 9 // 10, most), to)]))
                    continue
                p = pay(spends=pick, gifts=[(min(some(), R.randint(1, most)) if most > 0 and R.random() < .97 else some(), to)])
            elif k < .725: p = pay(spends=pick, gifts=[(some(), ("box", L.numbers + 1, ("lock", w.owners())))])                    # somebody guesses the number of a box that isn't there yet, or that this very block opens
            elif k < .78:                                                           # a layer: money goes in, or comes out against a proof
                layers = [b for b in L.boxes.values() if b.world is None]
                if not layers or R.random() < .1: p = pay(spends=pick, gifts=[(some(), ("new", None, None))])
                elif R.random() < .5: p = pay(spends=pick, gifts=[(some(), ("box", R.choice(layers).number, None))])
                else:
                    b = R.choice(layers)
                    if not b.coins: continue
                    p = pay(spends=pick, takes=[(b.number, R.randint(1, b.coins))])
            elif k < .80: p = pay(spends=pick, prizes=some() // 10)
            elif k < .81 and L.prizes > 0: p = pay(spends=pick, claim=R.randint(1, L.prizes // 3 + 1))
            elif k < .83:                                                           # a deposit whose key has signed twice
                lost = [n for n in R.sample(coins, min(len(coins), 12)) if L.coins[n][2][0] == "deposit" and n not in pick][:1]; p = pay(spends=pick, shows=lost)
            else:                                                                   # signed today, handed in much later by a friend
                p = pay(spends=pick, makes=[(max(1, have * R.randint(1, 7) // 10), w.owners())], most=price(u.size * 9) * 99 + 9); p.day = t - 1; w.wait.append((now + int(R.random() ** 2 * 1.2 * r.P * r.DAY), p)); continue
            if R.random() < .05: p.before = len(L.blocks) + R.randint(0, 5)
            k = R.random()                                                          # and some wallets make mistakes
            if k < .01 and p.spends: p.spends.append(p.spends[0])
            elif k < .02: p.spends.append(L.places + R.randint(0, 3))
            elif k < .04: p.spends += [n for n in R.sample(coins, min(len(coins), 20)) if not good(n)][:1]
            out.append(p)
        now_due = [x for x in w.due if x[0] <= now and x[1] in L.lots and x[2] not in x[1].spent]; w.due = [x for x in w.due if x[0] > now] + now_due[24:]      # gifts from other ledgers, that somebody asks for now
        for x in now_due[:24]:
            _, l, k, tries = x; target = l.gifts[k][2]; v = r.left(l.worth(k), age(t, l.day)); R.random() < .1 or w.due.append([now + r.DAY // 2, l, k, tries + 1] if tries < 30 else [math.inf, l, k, 99])
            n = max(R.sample(coins, min(len(coins), 9)), key=lambda n: w.worth(n, t) if good(n) else 0); mine = [n] if good(n) and (target[0] != "lock" or R.random() < .5) else []
            if target[0] == "lock": out.append(pay(spends=mine, fetches=[(l, k)], rest=target[1] if R.random() < .5 else w.owners()))
            elif v and mine: out.append(pay(spends=mine, fetches=[(l, k)], gifts=[(v, target)] if R.random() < .95 else [], rest=L.coins[n][2] if L.coins[n][2][0] == "key" else w.owners()))       # (now and then somebody tries to keep a gift that is to go on)
            if R.random() < .03 and out: out.append(out[-1])                        # somebody else hands in the same
        return out
    # ---- a block
    def block(w):
        u, L, r = w.u, w.L, w.r; now = w.next; R = u.rnd; w.finds(); h = len(L.blocks)
        ready = [x for k, x in w.pool if k <= h]; stale = [x for x in ready if x.stale]; near = [x for x in ready if not x.stale]
        todo = w.people(now); later = [p for k, p in w.wait if k <= now]; w.wait = [z for z in w.wait if z[0] > now]
        for z in [z for z in w.letters if z[0] <= now]:                             # letters for a box that is gone are thrown away, and those that couldn't bring anything new
            b = L.boxes.get(z[1].box)
            if b is None or b.world != z[1].world or z[2] > 40: w.letters.remove(z); L.count["letters for a box that is gone" if z[2] <= 40 else "letters that nobody could hand in"] += 1
        mail = [z for z in w.letters if z[0] <= now]; mail = mail[-2:][::-1] + mail[:-2][:3]; carried = []          # the newest ones first, and then those that have waited the longest
        if mail and L.coins and h > 1:
            t = L.blocks[-1][1]; rich = sorted((n for n in R.sample(list(L.coins), min(60, len(L.coins))) if L.coins[n][2][0] == "key"), key=lambda n: -w.worth(n, t))[:9]
            for z, n in zip(mail, rich):
                with_it = [] if R.random() >= u.carry else [x for x in z[3] if x.box in L.boxes and L.boxes[x.box].world == x.world and L.boxes[x.box].height < x.there]            # what belongs to it, and isn't here yet
                p = Pay(t - 1, [n], rest=L.coins[n][2], messages=with_it + [z[1]], size=u.message * (1 + len(with_it)), most=w.worth(n, t), tip=1); carried.append((z, p))
        busy = {n for _, p in carried for n in p.spends}; todo = [p for p in todo + later if not busy & set(p.spends)]; R.shuffle(todo)
        page, post = None, []
        if w.home:
            while w.pages and w.pages[0].time <= now - w.D: page = w.pages.popleft()       # the newest page of home's that light has brought by now
            while w.post and w.post[0][0] <= now: post += w.post.pop(0)[1]                 # and what other worlds have written
            L.number = w.number; L.trip = 2 * w.D // w.r.DAY + 2 + w.r.P // 16; L.careful = u.careful
            if u.daily and page and L.page and h > 1 and page.day > L.page.day and R.random() < u.often and not any(a <= now < b for a, b in w.silent): w.write(now)       # once a day of home's, about its last block before it has heard of the next one
        places, numbers = L.places, L.numbers; was = {n: L.coins[n][1:] for p in todo for n in p.spends if n in L.coins}
        inside = L.block(now, ("key", w.name + "m%d" % w.miner()), stale, near, [p for _, p in carried] + todo, page, post)
        for m in post:
            if L.known.get(m.box, -1) == m.there: w.kept[m.box] = m
        for l in L.lots[::-1]:                                                      # new gifts from other ledgers. Some wait for years until somebody asks for them, or for ever
            if l.height < h: break
            for k in range(l.i, l.j):
                if l.gifts[k][2][0] != "miners": x = R.random(); w.due.append([now + 1 if x < u.prompt else now + int(R.uniform(0, 1.9 if x < .5 + u.prompt / 2 else 9) * u.T), l, k, 0])
        assert all(target[1] <= numbers for p in inside for _, target in p.gifts if target[0] == "box"), "2.2 a gift went into a box that was opened in the same block"
        gone = {id(p) for p in inside}; spent = [n for p in inside for n in p.spends]
        assert all(p.paid[1] >= 0 and p.paid[0] + p.paid[1] <= p.most and age(L.blocks[-1][1], p.day) <= r.P for p in inside), "6.3 or 4.4 a payment paid more than it had said, or was too old"
        assert all(l.gifts[k][2][0] == "lock" or any(target == l.gifts[k][2] for _, target in p.gifts) for p in inside for l, k in p.fetches), "9.2 a gift that was to go on has come out here"
        assert all(L.blocks[-1][1] >= k[2] if k[0] == "day" else L.blocks[-1][1] > d + k[2] or not k[2] if len(k) > 2 else True for d, k in (was[n] for p in inside for n in p.spends if n in was)), "3.2 or 3.3 a lock has opened too early"
        assert len(set(spent)) == len(spent) and all(n < places for n in spent), "2.2 a coin was spent twice, or in the block that made it"
        for z, p in carried:
            if id(p) in gone and (not z[1].sums or z[1].box not in L.boxes or L.boxes[z[1].box].height >= z[1].there) and R.random() < .9: w.letters.remove(z)       # (now and then, somebody else hands in the same letter)
            else: z[2] += 1
        for x in L.ok: assert x.name not in w.once and x.ledger == L.name, "5.2 or 2.6 named twice, or work for another ledger"; w.once.add(x.name)
        for k, x in w.pool:
            if x.name not in L.heard and k <= h - 24: L.count["never named: " + L.why.get(x.name, "?")] += 1
        w.pool = [(k, x) for k, x in w.pool if (x.name not in L.heard or R.random() < .1) and k > h - 24]                 # now and then, somebody names one again
        for c in list(w.children):
            b = next((b for b in L.boxes.values() if b.world == c.name), None)
            if c.number and not b and not c.over: c.over = True; u.again(c, now)
            if b and c.number and b.number != c.number: continue                    # a late gift has opened another box for a ledger that is over. Nobody there goes by that name
            if b: c.number = b.number; c.pages.append(Page(now, h, L, b))
        if not u.daily and w.home and L.page is not None and w.L.blocks[-1][1] > w.wrote and R.random() < u.often and not any(a <= now < b for a, b in w.silent): w.write(now)       # once a day at most
        w.plan(now); L.check(); b = w.home and w.home.L.boxes.get(w.number); assert h % 16 or not b or b.lost or w.tainted() or L.may_pass_on() >= 0, "2.5 a world has passed on more than it had"
    def write(w, now):                                                              # a heartbeat, on its way home and to the other worlds that have a box there
        L, R, g, u = w.L, w.u.rnd, w.L.page, w.u; w.wrote = L.blocks[-1][1]
        if 0 in L.given and (not w.closed or L.given[0][0] > w.closed[-1][0]): w.closed.append((L.given[0][0], len(L.given[0][1])))        # it closes its list of gifts home
        m = Message(w.number, w.name, len(L.blocks) - 1, g.height, {} if R.random() < u.bare else {0: (0, 0, []), **{to: (v, len(z), z) for to, (v, z) in L.given.items()}}, dict(L.known), L.work, [e for e in w.closed if e[0] > g.gave.get(0, 0)] or w.closed[-1:]); kept = [x for n, x in w.kept.items() if n in g.alive]
        slow = lambda: 0 if R.random() < .9 else int(R.random() * .3 * w.r.P * w.r.DAY)         # some letters lie about for years, and some get lost
        if R.random() >= u.lost: bisect.insort(w.home.letters, [now + w.D + slow(), m, 0, [x for x in kept if g.heights.get(x.box, -1) < x.there]], key=lambda z: z[0])
        for o in w.home.children:
            if o is not w and o.number and not o.over and R.random() >= u.lost: bisect.insort(o.post, (now + u.between(w, o) + slow(), [x for x in kept if x.box != o.number] + [m]), key=lambda z: z[0])
    # ---- does this ledger count on just what lies in its box?
    def tainted(w):                                                                 # it has relied on another world that gave away more than its box at home still held, or whose box is gone
        H = w.home.L; b = H.boxes.get(w.number); return any(n and (x[2] != w.L.seen.get(n, 0) if n not in H.boxes else b is not None and H.boxes[n].gave.get(w.number, (0,))[0] > b.came.get(n, 0)) for n, x in w.L.took.items())
    def books_agree(w):
        H, L = w.home.L, w.L; b = H.boxes.get(w.number)
        if b is None or b.lost or L.page is None or w.tainted(): return None
        come = sum(x[2] - b.came.get(n, 0) for n, x in L.took.items() if n) - sum(y for n, y in b.came.items() if n not in L.took)
        x = b.coins - (b.into - L.took.get(0, (0, 0, 0))[0]) - (L.page.credited - L.credited) + come - sum(v - b.gave.get(to, (0, 0))[0] for to, (v, _) in L.given.items())
        assert x == L.total, "%s counts on %d, and its box says %d" % (w.name, L.total, x); return True

class Universe:
    def __init__(u, seed, r, periods, near=3.0, stale=.12, busy=1.5, rush=.02, often=.3, distances=None, size=8200, message=360000, powers=(1, .3, .5, .2), grow=0.0, silence=True, leave=True, prompt=.97, lost=.1, carry=1.0, daily=True, poor=0, more=0, careful=True, bare=.05, own=True):
        u.bare = bare; u.prompt = prompt; u.lost, u.carry, u.daily, u.poor, u.careful = lost, carry, daily, poor, careful; u.rnd = R = random.Random(seed); u.r, u.near, u.stale, u.busy, u.rush, u.often, u.size, u.message, u.grow = r, near, stale, busy, rush, often, size, message, grow
        T = u.T = r.P * r.DAY; u.end = int(periods * T); dA, dB, dC = distances or [R.uniform(.02, 1.05) for _ in range(3)]
        first = lambda: (R.choice([r.DAY // k for k in (4, 8, 16, 32) if r.DAY // k >= 1024]), r.AIM * R.choice((1, 1, 2, 4)), R.choice((r.EASE, r.EASE // 2))) if own else (None, None, None)                # 7.1, 7.5, 7.2: what a world's first block names
        u.E = World(u, "E", None, 0, powers[0]); u.A = World(u, "A", u.E, int(dA * T), powers[1], first()); u.B = World(u, "B", u.E, int(dB * T), powers[2], first()); u.C = World(u, "C", u.B, int(dC * T), powers[3], first()); u.all = [u.E, u.A, u.B, u.C] + [World(u, "FGHI"[i], u.E, int(R.choice((dA, dB)) * R.uniform(.7, 1) * T), powers[3], first()) for i in range(more)]
        for w in u.all: x = R.random() * 2 * math.pi; w.at = w.D * math.cos(x), w.D * math.sin(x)
        for w in u.all: w.first = w
        for w in u.all: w.born = 0 if w is u.E else int(R.uniform(0, .3) * T) if w is not u.C else int(R.uniform(.3, 1) * T)
        for w in u.all[1:]:
            if silence and R.random() < .5: a = R.uniform(.5, periods) * T; w.silent.append((a, a + R.uniform(.1, 2.6) * T))
        u.away = [(R.uniform(0, u.end), R.uniform(.01, .2) * T, 10 ** R.uniform(-5, -1), R.choice(u.all)) for _ in range(3 if leave else 0)]       # most miners leave a ledger for a while
        u.ask = {w.name: R.choice((0, 0, -1, 1)) for w in u.all}; u.ok = u.looked = u.kept = u.through = u.exact = 0; u.P_ok = r.P >= 10
    def again(u, c, now):                                                           # a box is gone for good, so the people of that world begin a new ledger, under a new name
        w = World(u, c.name + "'", c.home, c.D, c.power, c.named); w.born = now; w.first = c.first; u.all.append(w); u.ask[w.name] = 0; w.plan(now)
    def poisson(u, m):
        if m > 30: return max(0, int(u.rnd.gauss(m, math.sqrt(m)) + .5))
        k, p, q = 0, 1.0, math.exp(-m)
        while True:
            p *= u.rnd.random()
            if p <= q: return k
            k += 1
    def between(u, a, b): return max(1, int(math.dist(a.first.at, b.first.at)))
    def leave(u, w, now): return next((x for a, d, x, who in u.away if who is w and a <= now < a + d), 1.0)
    def vote(u, w):
        want = u.ask[w.name]; k = w.L.blocks[-1][1] // u.r.P if w.L.blocks else 0
        return want if want and k in (1, 4) and u.rnd.random() < .85 else 0
    def run(u, look=8):
        for w in u.all: w.plan(w.born)
        while True:
            w = min(u.all, key=lambda w: w.next)
            if w.next > u.end: break
            w.block()
            if w is u.E and len(w.L.blocks) % look == 0: u.together(w.next)
        for w in u.all[1:]:                                                         # 9.3: a world that keeps writing loses nothing
            b = w.home.L.boxes.get(w.number)
            if b and u.r.P >= 10 and u.prompt == 1 and u.often >= .5 and (u.lost == 0 or w.D < .2 * u.T and u.r.P >= 16) and not w.silent and not w.home.silent and w.D < .48 * u.T: u.kept += 1; assert not b.lost, "9.3 %s has lost something although it kept writing" % w.name
            if b and not b.lost and not w.silent and not w.home.silent and u.P_ok and u.carry == 1 and u.often >= .5 and not w.tainted():        # and no gift is stuck for ever
                for to, (_, z) in w.L.given.items():
                    old = [x for x in z if x[3] < u.end - 4 * w.D - 2 * u.T]; u.through += len(old); assert not old or b.gave.get(to, (0, 0))[0] >= old[-1][0] + old[-1][1], "9.2 stuck for ever: a gift of %s, %s" % (w.name, old[-1])
        return u
    def together(u, now):                                                           # all worlds taken together never have, and never count on, more coins than there are
        E = u.E.L; t = E.blocks[-1][1]; u.looked += 1
        have = sum(w.L.total - w.L.expired - sum(b.coins for b in w.L.boxes.values() if b.world is not None) for w in u.all)         # what people have. (What lies in a world's box is only a note, and the coins are over there)
        for w in u.all[1:]:                                                         # and what is still on its way: from home, back home, and straight to other worlds
            L = w.L; b = w.home.L.boxes.get(w.number)
            if b: have += b.into - L.took.get(0, (0,))[0] + (L.page.credited - L.credited if L.page else 0) + (L.given[0][0] - b.gave.get(0, (0,))[0] if 0 in L.given else 0)
            for to, (v, _) in L.given.items(): have += sum(v - o.L.took.get(w.number, (0,))[0] for o in w.home.children if to and o.number == to)
        assert have <= E.total, "4.5, 9.4 there are %d electrons more than have come out" % (have - E.total)
        if not any(w.L.count[x] for w in u.all for x in ("run out in boxes", "box gone")): u.exact += 1; assert have == E.total, "%d electrons are missing between the ledgers, although nothing has run out" % (E.total - have)
        for w in u.all[1:]:
            if w.number and w.L.blocks and w.books_agree(): u.ok += 1
        for home, worlds in ((h, h.children) for h in u.all if h.children):
            H = home.L
            if not H.blocks: continue
            t = H.blocks[-1][1]
            if all(w.L.page is None or now - w.L.page.time <= u.T for w in worlds):
                hands = sum(u.r.left(v, age(t, d)) for v, d, _ in H.coins.values()) + H.wages + H.prizes; claims = sum(max(0, w.L.may_pass_on()) for w in worlds if w.L.blocks)
                assert hands + claims <= H.total, "too many coins: %d and %d, of %d" % (hands, claims, H.total)

def over(s, t, old=Ledger.over):                                                    # 5.3, worked out once more: only the chain's own blocks pay, and the very first one has no finder
    p = s.wages // (s.r.DAY // s.BLOCK); most = s.c * p - (p // s.r.FINDER if t == 0 else 0); tips = sum(x[2] for x in s.of.values()); n = s.places; old(s, t)
    assert sum(s.coins[k][0] for k in range(n, s.places)) - tips <= most, "5.3 more is paid out than the chain's own blocks stand for"
Ledger.over = over
def give(s, t, v, target, named, old=Ledger.give):
    old(s, t, v, target, named); assert target[0] not in ("home", "out") or s.may_pass_on() >= 0, "2.5 a world passes on more than it has received"
Ledger.give = give
WAITS = "payments with messages whose sums had to wait"
def pay(s, p, t, h, start, finder, room, seats, old=Ledger.pay):                    # 6.1 and 6.4, worked out once more: by how many entries did the list of coins really get longer, and what do both prices come to?
    n, waits = s.entries(), s.count[WAITS]; size, places = old(s, p, t, h, start, finder, room, seats); longer = s.entries() - n + (p.rest is not None and not p.paid[2]) if s.count[WAITS] == waits else places
    fee = p.size * 2 ** (s.s / ONE / s.r.DOUBLE) + max(0, longer) * 2 ** (s.z / ONE / s.r.DOUBLE); s.really[0] += p.size; s.really[1] += longer
    assert abs(p.paid[0] - fee) <= 2 + fee / 1e9, "6.1 or 6.4 a payment has paid %d, and both prices come to %.0f" % (p.paid[0], fee); return size, places
Ledger.pay = pay
def block(s, time, finder, stale, near, payments, page=None, letters=(), old=Ledger.block):        # the same for a whole block: its room, and how it moves both prices, the difficulty and the count of work
    s.really = [0, 0]; wait, B = (time - s.last if s.blocks else 0), s.BLOCK; byte, entry, late, work = s.s / ONE, s.z / ONE, s.late / ONE, s.work; inside = old(s, time, finder, stale, near, payments, page, letters)
    size, longer = s.really; r = s.r; steps = 1 + sum(x.stale for x in s.ok); late += min(wait, r.PAUSE) / B; near_ = lambda x, y: abs(x - y) <= 1e-6 * max(1, abs(y))
    assert size <= r.FULL * s.aim and longer <= r.FULL * s.aim // r.PLACE, "6.4 or 7.5 a block holds more than eight times what it aims at"
    assert near_(s.s / ONE, max(0, byte + size / s.aim - wait / B)) and near_(s.z / ONE, max(0, entry + longer * r.PLACE / s.aim - wait / B)), "6.1 or 6.4 a price has moved by too much or too little"
    assert near_(s.late / ONE, late - steps) and near_(s.work - work, steps * max(1, 2 ** (80 - late / s.EASE))), "7.2 or 5.5 the count behind the difficulty, or the work of a block"; return inside
Ledger.block = block
def dawn(s, t, old=Ledger.dawn):                                                    # 1.2: if new coins end, all of them are out on the last day, none come afterward, and nothing waits for ever
    had = {n: b.credited for n, b in s.boxes.items()}; was, block, said = s.aim, s.BLOCK, sorted(s.answers.elements()); old(s, t); r = s.r
    if said and s.BLOCK == block:                                                   # 7.5 from the other side: the answer that a quarter of all do not go beyond, and the one in the middle
        low, mid = said[len(said) // 4], said[len(said) // 2]; assert s.aim == (was + was // r.STEP if low > was else max(r.AIM, was - was // r.STEP) if mid < was else was), "7.5 blocks grow without three quarters of the answers, or shrink without more than half"
    if s.home is None:
        came = s.cum_new[-1] - s.cum_new[-2] + sum(b.credited - had.get(n, 0) for n, b in s.boxes.items()); left = r.END // r.DAY - 1 - t; s.count["days after the last new coin"] += left < 0
        if left <= 0: assert s.total == r.CAP and (left == 0 or came == 0), "1.2 not all coins are out on the last day, or some come afterward"
        if left < -r.LONG: assert not any(b.booked for b in s.boxes.values()), "5.7 something waits for ever"
        if left == 0: s.count["lives that saw the last new coin"] += 1; s.count["worlds' boxes open on that day"] += sum(b.world is not None for b in s.boxes.values())
Ledger.dawn = dawn

def small(seed):                                                                    # a short life with small numbers, all of them different
    R = random.Random(seed); steps = R.choice((4, 8, 16)); P = R.choice((4, 6, 10, 16, 30)); B = 2**12; day = B * steps
    r = Rules(CAP=R.choice((2**60, 2**90, 2**236)), BLOCK=B, DAY=day, P=P, PACE=R.choice((11, 11, 4)), EASE=(ease := R.choice((4, 8))), PAUSE=64 * ease * B, ALONE=R.choice((0, P // 3, P)), LONG=R.choice((3, 8)), SHORT=2, NAMED=R.choice((4, 1024)), STEP=R.choice((16, 512)), PLACE=R.choice((4096, 1024)), AIM=R.choice((2**18, 2**15)))
    Q = random.Random(10**6 + seed); fast = Q.random() < 1 / 3; r.END = (Q.randint(P, 4 * P) if fast else 16 * P) * day    # in a third of the lives, the last new coin comes out on the way (1.2)
    if fast: r.PACE = Q.choice((1, 2, 3))
    if Q.random() < 1 / 4: r.PAUSE = 2 * day                                        # and in a quarter, a wait counts for two days only, as on Earth (7.2), so that some standstills last longer than that
    return Universe(seed, r, R.uniform(3, 7), near=R.choice((.5, 3, 6)), stale=R.choice((0, .1, .3)), busy=R.choice((.5, 1.5, 3)), often=R.choice((.1, .5, 1)), message=R.choice((int(r.AIM * 1.4), 9000, 2500)), prompt=R.choice((1.0, 1.0, .97)), lost=R.choice((0, .1, .4)), carry=R.choice((1.0, 1.0, .5, 0)), daily=R.random() < .7, poor=R.choice((0, 0, .5, 1)), more=R.choice((0, 0, 0, 1, 2)), grow=R.choice((-1, 0, 1)))

def long_life(seed, P=256, steps=32, periods=7.8, **k):                             # 200 years, if a period of P days stands for 25.72 years
    B = 2**33; day = B * steps; R = random.Random(seed)
    r = Rules(BLOCK=B, DAY=day, P=P, PACE=11, END=16 * P * day, EASE=8, PAUSE=512 * B, ALONE=3200 * P // 8192)
    return Universe(seed, r, periods, **{**dict(near=8, stale=.06, busy=1.2, rush=.004, often=.7, distances=(.16, .47, .39), message=360000, prompt=.98), **k})

def poor(seed, carry=0, daily=True, lost=.4, **k):                                  # neighbors that pass on nearly everything they have, at once, while many letters get lost
    R = random.Random(seed); B = 2**12; day = B * 8; P = 30
    r = Rules(BLOCK=B, DAY=day, P=P, PACE=11, END=16 * P * day, EASE=8, PAUSE=512 * B, ALONE=10**9, LONG=4, SHORT=2)
    return Universe(seed, r, 3.0, **{**dict(near=.5, stale=.05, busy=1.5, rush=0, often=1.0, message=9000, prompt=1.0, lost=lost, carry=carry, daily=daily, poor=1, silence=False, leave=False, distances=[R.uniform(.02, .45) for _ in range(3)]), **k})

def real():                                                                         # Earth alone, the first two days with all the real numbers
    r = Rules(); u = Universe(7, r, 2.02 / r.P, near=64, stale=.05, busy=.5, rush=0, leave=False); E = u.E; E.children = []; E.miners = [(1 / 100, int(r.AIM * 1.2))] * 100; E.plan(0)
    L, pay = E.L, []
    while E.next <= u.end:
        E.block()
        if L.clock > r.DAY and not pay: pay = [L.coins[n][0] / 1e60 for n in L.coins if L.coins[n][1] == 0 and n >= L.places - 110]
    print("%d blocks, %d near misses, %d stale blocks. The chain's clock says %.3f days, and the miners' clocks %.3f" % (len(L.blocks), L.count["near misses"], L.count["stale blocks"], L.clock / r.DAY, L.last / r.DAY))
    print("New coins of the first day: %d electrons. %d miners got %.0f to %.0f coins each for it" % (r.out(r.DAY), len(pay), min(pay), max(pay)))

def show(u, seed):                                                                  # the same, but it says every six years how things stand
    import time
    E = u.E.L; r = u.r; start = time.time(); old = Ledger.dawn
    def dawn(s, t):
        old(s, t)
        if s is E and t % (r.P // 4) == 0:
            boxes = "  ".join("%s %4.1f%%" % (w.name, 100 * E.boxes[w.number].coins / E.total) for w in u.all[1:] if w.home is u.E and w.number in E.boxes)
            print("year %5.1f   out %4.1f%%   the miners' pay %7.3f%% a year   blocks aim at %4d KB, one in %.1f s   in the boxes %-22s   coins on the list %5d   (%d s)" % (t / r.P * 25.72, 100 * E.total / r.CAP, 100 * E.wages * r.P / 25.72 / E.total, E.aim >> 10, E.BLOCK / 1420405751.768, boxes, len(E.coins), time.time() - start), flush=True)
    Ledger.dawn = dawn; u.run(512); Ledger.dawn = old
    print("A world's books held against its box: %d times. All worlds together looked at: %d times. Nothing was missing after any of the blocks" % (u.ok, u.looked))
    for w in u.all: c = w.L.count; print("%-2s %4.1f light-years from home, %6d blocks, %7d near misses, %6d payments, %5d messages from it, %6d gifts that came to it, %5d that it gave" % (w.name, w.D / u.T * 25.72, c["blocks"], c["near misses"], c["payments"], w.home.L.count["heartbeats"] if w.home else 0, c["gifts arrived"] + c["gifts that came home"], c["gifts out"] + c["gifts home, or straight to another world"]))

if __name__ == "__main__":
    import sys, time
    if sys.argv[1] == "real": real(); sys.exit()
    if sys.argv[1] == "poor":
        for title, k in (("Whoever hands in a message leaves out the ones on which it builds", dict(carry=0)), ("Whoever hands in a message brings along the ones on which it builds", dict(carry=1))):
            c = Counter()
            for seed in range(int(sys.argv[2]), int(sys.argv[3])):
                for w in poor(seed, more=2, **k).run().all: c.update(w.L.count)
            print("%s: %d messages, %d gifts between worlds. Payments whose sums had to wait: %d. Boxes that held less than their world had given away: %d" % (title, c["heartbeats"], c["gifts from box to box"] + c["gifts that came home"], c["payments with messages whose sums had to wait"], c["messages with more gifts than there was in the box"]))
        sys.exit()
    if sys.argv[1] == "long": show(long_life(*map(int, sys.argv[2:]), silence=sys.argv[2] != "2"), int(sys.argv[2])); sys.exit()
    a, b = int(sys.argv[1]), int(sys.argv[2]); all_, start, ok = Counter(), time.time(), 0
    for seed in range(a, b):
        u = small(seed)
        try: u.run()
        except AssertionError as e: print("life %d: %s" % (seed, str(e)[:300])); all_["LIVES THAT BROKE"] += 1; continue
        ok += u.ok; all_["all ledgers together: looked at"] += u.looked; all_["all ledgers together: not an electron too few, either"] += u.exact; all_["worlds that kept writing, and lost nothing"] += u.kept; all_["gifts from worlds that kept writing, looked at: none stuck for ever"] += u.through
        for w in u.all: all_.update(w.L.count)
    print("%d lives of Earth and three to five other worlds, %.0f s. %s A world's books held against its box: %d times" % (b - a, time.time() - start, "%d OF THEM BROKE." % all_["LIVES THAT BROKE"] if all_["LIVES THAT BROKE"] else "No check failed.", ok))
    for k, v in sorted(all_.items(), key=lambda z: str(z[0])): print("   %-55s %s" % (k, v if v < 1e15 else "%.3g" % v))
