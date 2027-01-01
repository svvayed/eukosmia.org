"""All the rules of Eukosmia as one program: what the Eukosmia Specification says (version 0.1, as of 30 December 2026), as far as it is about money, blocks or other worlds.
The numbers in the comments are those of the rules. "guess" marks a place where the text leaves a detail to the code.

Left out: signatures, proofs and fingerprints (3.1, 3.4, 5.1, 8.1), and what it costs to check them (6.4), how blocks travel (8.2), which of two chains counts (8.3), which prize a claim is for (10.2), and new versions (11).
Whole numbers only. Every // rounds down.          made_up_lives.py plays with this, and broken_rules.py breaks one rule after the other.
Written by an AI (Claude, December 2026). No person has checked it yet."""
from collections import Counter, deque
from decimal import Decimal, getcontext
getcontext().prec = 60

class Void(Exception): pass                                                         # what somebody hands in and the rules don't allow

ONE = 1 << 47                                                                       # s (6.1) is counted in parts of 2^-47, so that the time goes in exactly. What a block adds is rounded up
ROOT = [int((Decimal(2) ** (Decimal(1) / (1 << (i + 1)))) * (1 << 64)) for i in range(32)]
def two_to(n, d, v):                                                                # v * 2^(n/d), rounded down
    q, r = divmod(n, d); x = (r << 32) // d; m = 1 << 64
    for i in range(32):
        if x >> (31 - i) & 1: m = m * ROOT[i] >> 64
    y = v * m; k = 64 - q
    return y >> k if k >= 0 else y << -k
def age(t, d): return max(0, t - d - 1)                                             # whole days that lie between

class Rules:                                                                        # all numbers can be changed, so that a made-up life can be short
    PACE, END, STEP = 11, 2**64, 512                                                # 1.2: the curve behind the paper's numbers, which is not decided yet: each day brings PACE times as much as if what is still to come were spread evenly over the days that are left, and END is the tick at which the last new coin comes out (year 412). 7.5: by how much blocks may grow a day
    CAP, BLOCK, DAY, P = 2**236, 2**33, 2**47, 2**13                                # 1.2, 7.1, 4.1. P: days in a dormancy period
    FINDER, PRIZE, BACK = 20, 16, 8                                                 # 5.3, 10.1
    LATE, ROW, NAMED = 16, 3, 1024                                                  # 5.2
    EASE, PAUSE = 512, 2**48                                                        # 7.2: blocks for half or double, and for how many ticks a wait counts at most (two days)
    AIM, FULL = 2**18, 8                                                            # 7.5. (BLOCK, EASE and AIM are Earth's. Another world names its own in its first block. And no size is ever below AIM)
    DOUBLE, PLACE = 11, 4096                                                        # 6.1, 6.4
    ALONE, SHORT, LONG, LESS = 3200, 8, 64, 16                                      # 5.4, 5.6, 5.7, 7.4
    def __init__(r, **k): r.__dict__.update(k)
    def out(r, c):                                                                  # 1.2: what is out after c ticks. Only what is still to come gets rounded, so in the end all of it is out. (From the last day on, ticks need more than 64 bits)
        return r.CAP - r.CAP * (r.END - c)**r.PACE // r.END**r.PACE if c < r.END else r.CAP
    def f(r, a): return r.P**2 - max(0, a - r.P)**2 if a < 2 * r.P else 0             # 4.1, in parts of P * P
    def left(r, v, a): return v if a <= r.P else v * (r.P**2 - (a - r.P)**2) // r.P**2 if a < 2 * r.P else 0      # 4.1

class Box:                                                                          # 4.5, 9.1: a note of how much may still come back from another ledger, or from a layer (world None). One amount and one date, like a coin
    def __init__(b, r, number, world, day, named):
        b.r, b.number, b.world, b.day, b.named = r, number, world, day, named       # since when it has lain still, and the newest day of ours that a proof for it has named
        b.coins = b.into = 0; b.list = []                                           # all that has ever gone in, and the list of these gifts: [start, amount, lock over there]
        b.gave, b.height = {}, -1                                                   # 2.4: for each receiver (0: this ledger, or another box), the sum that is booked here, and the newest block over there that a message has named
        b.came = {}                                                                 # how much has really come in from each other box: less than the sum, if something had run out there. (Not in the paper yet, so that the world there can tell)
        b.mark = b.since = None; b.booked = b.credited = b.low = b.lost = 0; b.mosts = deque(maxlen=r.LONG)       # 5.5 to 5.7
    def whole(b, t): return age(t, b.day) <= b.r.P
    def anew(b, t): b.day = max(b.day, min(t, b.named + b.r.P))                     # 4.5: its time begins anew, but never later than one period after the newest block that was named
    def decay(b, t):                                                                # 4.5: from yesterday to today, and says how much has run out
        a, z = b.r.f(age(t - 1, b.day)), b.r.f(age(t, b.day)); x = b.coins * z // a if a else 0; gone = b.coins - x; b.coins = x; b.lost += gone; return gone
    def put(b, v, lock): b.list.append((b.into, v, lock)); b.into += v; b.coins += v
    def take(b, v): assert v <= b.coins, "2.3 a box pays more than it holds"; b.coins -= v      # 2.3

class Lot:                                                                          # 9.2: what has come from another ledger at one time. It ages like a coin
    def __init__(l, source, gifts, i, j, g0, g, y, day, height): l.source, l.gifts, l.i, l.j, l.g0, l.g, l.y, l.day, l.height, l.spent = source, gifts, i, j, g0, g, y, day, height, set()
    def worth(l, k): return l.gifts[k][1] * l.y // (l.g - l.g0)                     # what lies there for gift k of the list

class Pay:                                                                          # a payment, with everything that somebody hands in along with it
    def __init__(p, day, spends=(), makes=(), rest=None, gifts=(), prizes=0, claim=0, tip=0, most=0, before=0, size=8200, takes=(), messages=(), shows=(), fetches=()):
        p.day, p.spends, p.makes, p.rest = day, list(spends), list(makes), rest     # 4.4: the day that it names (-1: the very first block). makes: (amount, lock). rest: the lock that gets what is left
        p.gifts, p.prizes, p.claim, p.tip, p.most, p.before, p.size = list(gifts), prizes, claim, tip, most, before, size      # gifts: (amount, target). before: the block before which it doesn't count
        p.takes, p.messages, p.shows = list(takes), list(messages), list(shows)     # takes: (box of a layer, amount). shows: deposits whose key has signed twice
        p.fetches = list(fetches)                                                   # gifts from another ledger: (lot, number on its list)

class Message:                                                                      # 9.3: a heartbeat
    def __init__(m, box, world, there, knows, sums, known, work, ends=None):
        m.box, m.world, m.there, m.knows, m.sums, m.known, m.work = box, world, there, knows, sums, known, work      # there: its newest block. knows: the newest of ours that it has. known: the same for other worlds (box -> height)
        # sums: receiver (0: us, or another box here) -> (all that was ever given there, how many gifts that is, the list of them)
        m.ends = ends or [sums[0][:2] for _ in "1" if 0 in sums]                    # 9.2: where the lists of gifts to us end, which that ledger closes once a day: (sum, how many gifts). The last one is the sum of all
    def lines(m, to, g0, i):                                                        # what is new for this receiver: from where to where in the sum, and in the list
        out = []
        for g, j in m.ends if to == 0 else [m.sums[to][:2]]:
            if g > g0: out.append((g0, g, i, j)); g0, i = g, j
        return out

# A lock: ("key", owner), ("day", owner, day), ("rest", owner, days), ("deposit", owner, days).
# Where a gift goes: ("box", number, target), ("new", world, target) for the first one, and on another world's ledger ("home", target) and ("out", box at home, target).
# Its target says where it comes out over there: ("lock", lock), or ("box", number, target) if it is to go on by itself.

class Ledger:
    def __init__(s, r, name, home=None, block=None, aim=None, ease=None):           # block, aim, ease: what its first block names (7.1, 7.5, 7.2)
        s.r, s.name, s.home = r, name, home
        s.blocks = []; s.clock = s.late = s.last = 0; s.work = 0                    # blocks: (time, day). late: by how many blocks the chain is behind its timetable, in parts of 2^-47 (7.2)
        s.idle, s.prizes, s.wages, s.dust, s.expired, s.total = {}, 0, 0, 0, 0, 0   # expired: what has run out in boxes, and belongs to nobody here (4.5). total: all that is here, with that
        s.c = s.n = 0; s.of = {}                                                    # today's book (5.3): blocks, near misses, and for each lock its blocks, near misses and tips
        s.coins, s.places, s.boxes, s.numbers = {}, 0, {}, 0
        s.aim = aim or r.AIM; s.s = s.z = 0; s.BLOCK = block or r.BLOCK; s.EASE = ease or r.EASE
        s.answers, s.asked, s.votes = Counter(), Counter(), deque(maxlen=r.LONG)
        s.heard, s.stale = {}, {}                                                   # near misses and stale blocks that have been named -> height; stale blocks -> (height, how many in a row)
        s.cum_new, s.cum_work, s.worked = [0], [0], 0                               # what our own miners got of the new coins, and their work, that of stale blocks included, added up over all days that have begun. worked: all the work of today, for the check
        s.lots = []                                                                 # what has come from other ledgers, and hasn't decayed yet
        s.page, s.credited = None, 0; s.took, s.known, s.seen = {}, {}, {}          # for a world: the newest page from home, how many new coins it has seen, what it has taken in from each other ledger (sum, gifts), their newest blocks that it has, and what home had booked for each
        s.given = {}                                                                # for a world: receiver (0: home, or another box at home) -> [sum, list of gifts]
        s.careful, s.trip = True, 0                                                 # for a world, and no rule of ours: it counts what another world gives it only if that one's box at home stays whole for `trip` more days, until word of it gets there
        s.count = Counter()
    # ---- small things
    def lay(s, t, v):
        if v: s.idle[t] = s.idle.get(t, 0) + v                                      # everything that lies still since day t: coins, and what belongs to nobody (4.3)
    def coin(s, t, v, lock): s.coins[s.places] = [v, t, lock]; s.places += 1
    def behind(s, time): return s.late + min(time - s.last, s.r.PAUSE) * ONE // s.BLOCK if s.blocks else 0      # 7.2: each wait as a multiple of what a block was meant to take just then, less one for each block. So the difficulty doesn't jump when that changes (7.4)
    # ---- a day is over (5.3), and a new one begins
    def over(s, t):
        p = s.wages // (s.r.DAY // s.BLOCK); e = p // s.r.FINDER; q = s.c * (p - e) // s.n if s.n else 0; paid = 0
        for lock in sorted(s.of):
            b, m, tips = s.of[lock]; v = b * e + m * q + tips; paid += v - tips
            if v: s.coin(t, v, lock)
        assert paid <= s.wages, "5.3 more is paid than there is"
        new = s.cum_new[-1] - s.cum_new[-2]; got = new * s.c // (s.r.DAY // s.BLOCK); s.cum_new[-1] = s.cum_new[-2] + got          # 5.6: what stale blocks stand for reaches nobody
        assert not t or not s.n or 0 <= (got + 1) * s.wages - new * paid <= (s.c + s.n + 1) * s.wages, "5.6 the average counts new coins that no miner got"
        assert s.cum_work[-1] - s.cum_work[-2] == s.worked, "5.5 the work of some blocks is missing"; s.worked = 0
        s.lay(t, s.wages); s.wages = 0; s.c = s.n = 0; s.of = {}
    def dawn(s, t):
        r = s.r; PP = r.P**2
        if t:
            s.over(t - 1); n = sum(s.answers.values()); s.votes.append((n, s.asked[-1], s.asked[1]))
            if n:                                                                   # 7.5: larger if three quarters name more, smaller if more than half name less
                step = s.aim // r.STEP; more = sum(k for a, k in s.answers.items() if a > s.aim); less = sum(k for a, k in s.answers.items() if a < s.aim)
                if 4 * more >= 3 * n: s.aim += step; s.count["7.5 larger"] += 1
                elif 2 * less > n: s.aim = max(r.AIM, s.aim - step); s.count["7.5 smaller"] += 1
            s.answers, s.asked = Counter(), Counter()
            if t % r.P == 0:                                                        # 7.4
                n, half, twice = map(sum, zip(*s.votes))
                if n and 4 * half >= 3 * n and s.BLOCK > 1024: s.BLOCK //= 2; s.aim = max(r.AIM, s.aim // 2); s.count["7.4 half"] += 1
                elif n and 4 * twice >= 3 * n and s.BLOCK < r.DAY // 4: s.BLOCK *= 2; s.aim *= 2; s.count["7.4 twice"] += 1
        x = s.dust                                                                  # 4.1, 4.6
        for d, v in s.idle.items():
            k = age(t, d) - r.P
            if 1 <= k <= r.P: x += v * (2 * k - 1)
        decayed, s.dust = divmod(x, PP)
        for n in [n for n, c in s.coins.items() if age(t, c[1]) >= 2 * r.P]: del s.coins[n]
        for d in [d for d in s.idle if age(t, d) >= 2 * r.P]: del s.idle[d]
        to = decayed // r.PRIZE; s.prizes += to; back = s.prizes // (r.BACK * r.P); s.prizes -= back                  # 10.1
        s.lots = [l for l in s.lots if age(t, l.day) < 2 * r.P]
        for b in list(s.boxes.values()):                                            # 4.5: what runs out in a box pays nobody, because the coins themselves are over there
            if t: gone = b.decay(t); s.expired += gone; s.count["run out in boxes"] += gone
            if age(t, b.day) >= 2 * r.P: del s.boxes[b.number]; s.count["box gone"] += 1
        if s.home is None:                                                          # 1.2, 1.3, 5.4 to 5.7
            new = r.out((t + 1) * r.DAY) - r.out(t * r.DAY); s.total = r.out((t + 1) * r.DAY); there = 0
            every = r.out(t * r.DAY)
            for b in s.boxes.values():
                if b.world is None: continue
                most = new * b.low // every if t else 0; b.mosts.append(most); v = min(b.booked, most); there += v; s.count["new coins for worlds"] += v
                if v: b.credited += v; b.put(v, ("miners",))
                b.booked = min(b.booked - v, sum(b.mosts))
            assert there <= new, "5.7 more than the day's new coins"
            new -= there
        else: new = s.page.credited - s.credited if s.page else 0; s.credited += new; s.total += new; s.count["new coins"] += new
        s.cum_new.append(s.cum_new[-1] + new); s.cum_work.append(s.cum_work[-1])
        s.wages = new + decayed - to + back
        for b in s.boxes.values(): b.low = b.coins
    # ---- 5.6: what a piece of work is worth, as a fraction
    def rate(s, t, since):
        def window(e, n): i = max(0, e + 1 - n); return s.cum_new[e + 1] - s.cum_new[i], s.cum_work[e + 1] - s.cum_work[i]      # the n whole days up to and with day e
        a, w = window(t - 1, s.r.SHORT)
        for e in range(max(since, s.r.LONG - 1), t):
            x, y = window(e, s.r.LONG)
            if x * w < a * y: a, w = x, y
        return a, w
    # ---- gifts and messages (9.2 to 9.4)
    def give(s, t, v, target, named):                                               # somebody gives something to another ledger
        if target[0] in ("home", "out"):                                            # on a world's own ledger: away it goes
            g = s.given.setdefault(0 if target[0] == "home" else target[1], [0, []]); g[1].append((g[0], v, target[-1], s.time)); g[0] += v; s.total -= v; s.count["gifts home, or straight to another world"] += 1; return
        if target[0] == "new":                                                      # 9.1. (Here, a world never has two open boxes)
            b = next((b for b in s.boxes.values() if b.world == target[1] and b.world is not None), None)
            if b is None: s.numbers += 1; b = s.boxes[s.numbers] = Box(s.r, s.numbers, target[1], min(t, named + s.r.P), named); s.count["box opened"] += 1
        else: b = s.boxes[target[1]]
        b.anew(t); b.put(v, target[2]); s.count["gifts out"] += 1
    def hear(s, t, h, messages):                                                    # 9.3, 9.4: messages that somebody hands in together
        coins, height = s.before; s.wrote |= {m.box for m in messages}; s.count["heartbeats"] += len(messages)
        for m in messages: b = s.boxes[m.box]; day = s.blocks[m.knows][1]; b.named = max(b.named, day); b.anew(t); s.earn(t, b, m.work, day)          # each is a sign of life, whatever becomes of its sums
        messages = [m for m in messages if m.sums]; ns = [m.box for m in messages]; come = {m.box: m.there for m in messages}                         # and one that names no sums at all is no more than that
        gave = lambda n, to: s.boxes[n].gave.get(to, (0, 0))[:2]
        x = {m.box: {to: g - gave(m.box, to)[0] for to, (g, _, _) in m.sums.items() if g > gave(m.box, to)[0]} for m in messages}; X = {n: sum(v.values()) for n, v in x.items()}       # what is new in the sums
        def purse(n, Y): return coins[n] + sum(x[k][n] * Y[k] // X[k] if k in Y else x[k][n] for k in ns if k != n and n in x[k])      # what lay in the box before this block, and what comes in with this payment
        Y, short = {}, {n for n in ns if purse(n, {}) < X[n]}
        while short - set(Y):                                                       # somebody falls short: he passes on what he has, and all his receivers share alike
            Y = dict.fromkeys(short | set(Y), 0)
            for _ in ns: Y = {n: min(X[n], purse(n, Y)) for n in Y}
            short = {n for n in ns if n not in Y and purse(n, Y) < X[n]}
        for m in messages:
            if Y.get(m.box, X[m.box]) < X[m.box]:
                if any(k in s.before[0] and there > max(height.get(k, -1), come.get(k, -1)) for k, there in m.known.items()): s.count["payments with messages whose sums had to wait"] += 1; return
                s.count["messages with more gifts than there was in the box"] += 1; assert s.count["run out in boxes"] or s.count["box gone"], "9.4 a box holds less than its world has given away, although nothing has run out"
        moves = [(m, to, line, (line[1] - line[0]) * Y.get(m.box, X[m.box]) // X[m.box]) for m in messages for to in x[m.box] for line in m.lines(to, *gave(m.box, to))]
        for m, to, _, y in moves: s.boxes[m.box].coins -= y                         # all at once
        for m, to, (g0, g, i, j), y in moves:
            b = s.boxes[m.box]; z = m.sums[to][2]; b.gave[to] = g, j, z
            if to == 0: s.lots.append(Lot(b.number, z, i, j, g0, g, y, t, h)); s.lay(t, y); s.count["gifts that came home"] += j - i
            elif to in s.before[0]: c = s.boxes[to]; c.coins += y; c.came[b.number] = c.came.get(b.number, 0) + y; c.anew(t); s.count["gifts from box to box"] += j - i
            else: s.expired += y; s.count["gifts into a box that is gone"] += j - i         # 9.4: the coins are over there already
        for m in messages: b = s.boxes[m.box]; b.height = max(b.height, m.there); assert b.coins >= 0, "2.3 a box pays more than it holds"
    def earn(s, t, b, work, day):                                                   # 5.5, 5.6
        if s.home is not None or work is None or day < s.r.ALONE: return             # 5.4: work of the first ten years doesn't count, by the day that its message names. (And a message doesn't have to name its work)
        if b.mark is None: b.mark, b.since = work, day; return
        if work <= b.mark: return
        a, w = s.rate(t, b.since)
        if w: b.booked += (work - b.mark) * a * (s.r.LESS - 1) // (w * s.r.LESS)
        b.mark = work; b.since = max(b.since, day)
    # ---- a payment
    def opens(s, n, t, start):
        if n not in s.coins or n >= start: raise Void("2.2 that coin isn't there, or not yet")
        v, d, lock = s.coins[n]
        if not s.opened(lock, d, t): raise Void("3.2 the lock doesn't open yet")
        return s.r.left(v, age(t, d))
    @staticmethod
    def opened(lock, d, t): return t >= lock[2] if lock[0] == "day" else age(t, d) >= lock[2] if lock[0] in ("rest", "deposit") else True       # 3.2, 3.3: a day has to have come, or the coins have to have lain still
    def off(s, n, t):                                                               # a coin leaves the list
        v, d, _ = s.coins.pop(n); a = age(t, d); w = s.r.left(v, a); s.idle[d] -= v
        if not s.idle[d]: del s.idle[d]
        s.dust += (v - w) * s.r.P**2 - v * max(0, a - s.r.P)**2; return w
    def brings(s, l, k, t, h):                                                      # 9.2: a gift from another ledger, spent like a coin
        if l not in s.lots or l.height >= h or not l.i <= k < l.j or k in l.spent: raise Void("9.2 that gift isn't here, not yet, or not anymore")
        lock = l.gifts[k][2]
        if lock[0] in ("miners", "new"): raise Void("9.2 that belongs to the miners, or it is to go into a box that isn't open")
        if lock[0] == "lock" and not s.opened(lock[1], l.day, t): raise Void("3.2 the lock doesn't open yet")
        return s.r.left(l.worth(k), age(t, l.day))
    def fetch(s, l, k, t):
        l.spent.add(k); v = l.worth(k); a = age(t, l.day); w = s.r.left(v, a); s.count["gifts fetched"] += 1
        if v:
            s.idle[l.day] -= v
            if not s.idle[l.day]: del s.idle[l.day]
        s.dust += (v - w) * s.r.P**2 - v * max(0, a - s.r.P)**2; return w
    def pay(s, p, t, h, start, finder, room, seats):
        r = s.r
        if p.day >= t and not (t == 0 and p.day == -1) or age(t, p.day) > r.P: raise Void("4.4 the day that it names")
        if h < p.before: raise Void("4.4 not before")
        if len(set(p.spends + p.shows)) < len(p.spends + p.shows): raise Void("2.2 a coin twice")
        have = sum(s.opens(n, t, start) for n in p.spends) + p.claim; on = list(p.gifts)
        if len(set(p.fetches)) < len(p.fetches): raise Void("2.4 a gift twice")
        for l, k in p.fetches:
            w = s.brings(l, k, t, h); have += w; target = l.gifts[k][2]
            if target[0] != "lock":                                                 # 9.2: it goes on by itself, all of it
                if (w, target) not in on: raise Void("9.2 this gift is to go on")
                on.remove((w, target))
        if p.claim > s.free: raise Void("10.1 the prizes don't hold that much")
        for n in p.shows:
            if n not in s.coins or n >= start or s.coins[n][2][0] != "deposit": raise Void("3.3 no deposit")
        want = Counter()
        for number, v in p.takes:
            want[number] += v; b = s.boxes.get(number)
            if b is None or b.world is not None or want[number] > min(b.coins, s.before[0].get(number, 0)): raise Void("2.3 the box doesn't hold that much")
            have += v
        for m in p.messages:
            b = s.boxes.get(m.box)
            if b is None or b.world != m.world or m.box not in s.before[0] or m.knows >= h: raise Void("9.3 its box is gone")
            if m.box in s.wrote or sum(x.box == m.box for x in p.messages) > 1: raise Void("9.3 a second message from the same world in one block")
            if m.box in m.sums: raise Void("9.3 it names its own box as a receiver")
            if 0 in m.sums and (m.ends[-1] != m.sums[0][:2] or any(x[0] >= y[0] for x, y in zip(m.ends, m.ends[1:]))): raise Void("9.2 its lists don't grow from one to the next")
        home = sum(v for v, target in p.gifts if target[0] in ("home", "out"))
        if home and home > s.may_pass_on(): raise Void("2.5 this world hasn't received that much")
        for v, target in p.gifts:
            if target[0] == "box" and target[1] not in s.before[0]: raise Void("2.2 that box is gone, or has only been opened in this block")
        opens = [x[1] for _, x in p.gifts if x[0] == "new"]; new = opens.count(None) + len({w for w in opens if w is not None and all(b.world != w for b in s.boxes.values())}) + sum(len(m.lines(0, *s.boxes[m.box].gave.get(0, (0, 0))[:2])) for m in p.messages if 0 in m.sums) + sum(to != 0 and g > 0 and to not in s.boxes[m.box].gave for m in p.messages for to, (g, _, _) in m.sums.items())      # 6.4: boxes that it opens, lists of gifts that come home, and worlds that a box's messages name for the first time. guess: they count even if the sums have to wait
        places = len(p.makes) + (p.rest is not None) + new - len(p.spends) - len(p.shows)              # 6.4: by how many entries it makes what every node has to keep longer (or shorter). What is left for the payer counts as a coin, even if it's nothing
        if p.size > room: raise Void("7.5 the block is full")
        if 0 < places > seats: raise Void("6.4 the block has no room for so many new entries")
        base = two_to(s.s, r.DOUBLE * ONE, p.size) + two_to(s.z, r.DOUBLE * ONE, max(0, places))   # 6.1, and once more for the new entries (6.4), each rounded down once for each payment
        if base > p.most: raise Void("6.3 the base fee is more than it wants to pay")
        tip = min(p.tip, p.most - base) if finder is not None else 0
        rest = have - sum(v for v, _ in p.makes) - sum(v for v, _ in p.gifts) - p.prizes - base - tip                                # 2.1
        if rest < 0 or rest and p.rest is None or any(v < 1 for v, _ in p.makes + p.gifts): raise Void("2.1 it doesn't come out even")
        p.paid = base, tip, rest                                                    # from here on, it counts
        for n in p.spends: s.off(n, t)
        for n in p.shows: s.lay(t, s.off(n, t)); s.count["deposits lost"] += 1       # 3.3
        s.prizes += p.prizes - p.claim; s.free -= p.claim                           # 2.2: no more than they held before this block
        for l, k in p.fetches: s.fetch(l, k, t)
        for number, v in p.takes: b = s.boxes[number]; b.named = max(b.named, p.day); b.anew(t); b.take(v)
        for v, lock in p.makes + ([(rest, p.rest)] if rest else []): s.coin(t, v, lock); s.lay(t, v)
        s.lay(t, base)
        if tip: s.lay(t, tip); s.of[finder][2] += tip
        if p.messages: s.hear(t, h, p.messages)
        for v, target in p.gifts: s.give(t, v, target, p.day)
        return p.size, places
    # ---- a world: what its ledger lets out, against pages from home and messages from other worlds, and what it may pass on (2.5)
    def read(s, t, h, page, letters=()):
        def arrive(source, gifts, g, j, y=None):                                    # everything that is new comes in as one lot
            g0, i, been = s.took.get(source, (0, 0, 0))
            if g <= g0: return
            y = g - g0 if y is None else y; s.took[source] = g, j, been + y; there = sum(x[1] for x in gifts[i:j] if x[2][0] == "miners")         # (new coins for the miners come with the next day)
            s.lots.append(Lot(source, gifts, i, j, g0, g, y, t, h)); s.lay(t, y - there); s.total += y - there; s.count["gifts arrived"] += j - i
        if page is not None:
            s.page = page; s.seen.update({n: y for n, (_, y) in page.booked.items()}); arrive(0, page.list, page.into, page.length)
        for m in letters:                                                           # 9.4: gifts from another world, on its own ledger's word
            g = s.page
            if g is None or not m.sums or m.box not in g.alive or m.there <= s.known.get(m.box, -1): continue        # only if it would count at home as well
            if s.careful and age(g.day + s.trip, g.dates[m.box]) > s.r.P: s.count["messages of a world whose box at home is about to decay"] += 1; continue         # its box has to stay whole until word of this gets there
            s.known[m.box] = m.there; z = m.sums.get(s.number); s.count["messages from another world"] += 1
            if z: arrive(m.box, z[2], z[0], z[1])
        if s.careful and page is not None:                                          # otherwise it waits until home has booked them, and goes by what has really moved there
            for n, ((v, j, z), y) in page.booked.items():
                if v > s.took.get(n, (0, 0, 0))[0]: arrive(n, z, v, j, max(0, y - s.took.get(n, (0, 0, 0))[2])); s.count["gifts that waited until home had booked them"] += 1
    def may_pass_on(s):
        g = s.page
        if g is None: return 0
        come = 0
        for n, (_, _, y) in s.took.items():
            if n: x = y - s.seen.get(n, 0); come += x if n in g.alive else min(0, x)         # what has come straight from other worlds, and isn't booked at home yet
        return g.coins + come - sum(v - g.gave.get(to, 0) for to, (v, _) in s.given.items())
    # ---- a block
    def named(s, x, h):                                                             # 5.2, 2.6: may block h name this near miss or stale block?
        if x.name in s.heard: raise Void("5.2 each only once")
        if x.ledger != s.name: raise Void("2.6 work for another ledger")
        if isinstance(x.parent, int): height, row = x.parent + 1, 0
        elif x.parent in s.stale: height, row = s.stale[x.parent][0] + 1, s.stale[x.parent][1]
        else: raise Void("5.2 it builds on a stale block that nobody has named")
        if not 0 <= h - height <= s.r.LATE: raise Void("5.2 too late")
        if row > s.r.ROW: raise Void("5.2 too many stale blocks in a row")
        return height, row
    def block(s, time, finder, stale, near, payments, page=None, letters=()):
        """What a miner puts together: whatever isn't allowed is left out, and counted. Returns the payments that got in."""
        r, h = s.r, len(s.blocks)
        if h and time <= s.last: raise Void("7.3")
        ease = two_to(s.behind(time), s.EASE * ONE, 1 << 80); wait = time - s.last if h else 0; took = wait * ONE // s.BLOCK; s.late += min(wait, r.PAUSE) * ONE // s.BLOCK; s.last = s.time = time; start = s.places
        def step():
            if s.clock % r.DAY == 0: s.dawn(s.clock // r.DAY)
        ok, s.why = [], {}; w = max(1, (1 << 160) // ease)                          # how much work the block stands for. guess: a stale block stands for as much as the one that names it
        for x in list(stale) + list(near):
            try:
                if len(ok) == r.NAMED: raise Void("5.2 more than 1,024")
                height, row = s.named(x, h)
            except Void as e: s.why[x.name] = str(e); continue
            s.heard[x.name] = height; ok.append(x)
            if x.stale: s.stale[x.name] = height, row + 1; step(); s.worked += w; s.work += w; s.cum_work[-1] += w; s.clock += s.BLOCK; s.late -= ONE; s.count["stale blocks"] += 1
        s.ok = ok; step(); t = s.clock // r.DAY; first = h == 0; finder = None if first else finder
        s.blocks.append((time, t)); s.c += 1; s.n += len(ok)
        if finder is not None: s.of.setdefault(finder, [0, 0, 0])[0] += 1
        for x in ok: s.of.setdefault(x.lock, [0, 0, 0])[1] += 1; s.answers[x.answer] += 1; s.asked[x.vote] += 1
        s.worked += w; s.work += w; s.cum_work[-1] += w                             # 5.5: the work of the chain's blocks, and of the stale ones that they name
        s.read(t, h, page, letters)
        used, seats, inside, before = 0, 0, [], s.entries(); s.before = {n: b.coins for n, b in s.boxes.items()}, {n: b.height for n, b in s.boxes.items()}; s.wrote = set(); s.free = s.prizes
        for p in payments:
            try: a, b = s.pay(p, t, h, start, finder, r.FULL * s.aim - used, r.FULL * s.aim // r.PLACE - seats); used += a; seats += b; inside.append(p)
            except Void as e: s.count["refused: " + str(e)] += 1
        assert s.entries() - before <= seats, "6.4 the ledger got longer than the payments count for"
        s.s = max(0, s.s + -(-used * ONE // s.aim) - took)                          # 6.1. s is kept as a multiple, and not in bytes. When a vote changes the block time (7.4), the wait before that day's first block still counts by the old one, here and in 7.2
        s.z = max(0, s.z + -(-seats * r.PLACE * ONE // s.aim) - took); s.count["new entries"] += seats                  # 6.4: blocks aim at one more entry for every PLACE bytes of the size that they aim at, all their payments together
        s.clock += s.BLOCK; s.late -= ONE
        for b in s.boxes.values(): b.low = min(b.low, b.coins)
        if h % 64 == 0:
            for x in [x for x, k in s.heard.items() if k < h - 4 * r.LATE]: del s.heard[x]
            for x in [x for x, k in s.stale.items() if k[0] < h - 4 * r.LATE]: del s.stale[x]
        s.count["blocks"] += 1; s.count["near misses"] += len(ok); s.count["payments"] += len(inside); return inside
    def entries(s): return len(s.coins) + len(s.boxes) + len(s.lots) + sum(len(set(b.gave) - {0}) for b in s.boxes.values())                 # 6.4: what every node has to keep
    # ---- what always holds
    def check(s):
        assert min(s.idle.values(), default=0) >= 0, "4.3 less than nothing lies still since some day"
        r = s.r; t = s.blocks[-1][1]; PP = r.P**2
        a = sum(v * (PP - max(0, age(t, d) - r.P)**2) for d, v in s.idle.items()) + s.dust + PP * (s.prizes + s.wages + s.expired + sum(b.coins for b in s.boxes.values()))
        assert a == PP * s.total, "%s: something is lost or made, %s" % (s.name, a - PP * s.total)
        if len(s.coins) < 500 or t % 8 == 0 and t != s.__dict__.get("looked"):      # (with many coins, this part only every eighth day)
            by = Counter(); s.looked = t
            for v, d, _ in s.coins.values(): by[d] += v
            for l in s.lots: by[l.day] += sum(l.worth(k) for k in range(l.i, l.j) if k not in l.spent and l.gifts[k][2][0] != "miners")
            assert all(v <= s.idle.get(d, 0) for d, v in by.items()), "more coins of a date than its sum"
        assert max(s.s, s.z) <= (r.DOUBLE * r.CAP.bit_length() + r.FULL) * ONE, "6.1 more has come in than anybody could have paid for"
        assert min(s.s, s.z) >= 0 and s.aim >= r.AIM and min([s.prizes, s.wages] + [b.coins for b in s.boxes.values()]) >= 0, "7.5 a size below the first one, or less than nothing somewhere"
        assert 1024 <= s.BLOCK <= r.DAY // 4 and r.DAY % s.BLOCK == 0, "7.1 or 7.4 a block that is too short, or longer than a quarter of a day"
        assert all(b.mark is None or b.since >= r.ALONE for b in s.boxes.values()), "5.4 work of the first ten years has been written down"
        assert all(t <= b.named + 2 * r.P + 1 for b in s.boxes.values() if b.whole(t)), "4.5 a box is awake for longer than two periods after the newest block named"

class Found:                                                                        # a near miss or a stale block
    __slots__ = ("name", "ledger", "parent", "lock", "answer", "vote", "stale")
    def __init__(x, name, ledger, parent, lock, answer, vote, stale): x.name, x.ledger, x.parent, x.lock, x.answer, x.vote, x.stale = name, ledger, parent, lock, answer, vote, stale

class Page:                                                                         # what a block of home's shows of one box, and of the others there
    __slots__ = ("time", "height", "day", "coins", "into", "length", "list", "credited", "gave", "booked", "alive", "heights", "dates")
    def __init__(g, time, height, L, b):
        g.time, g.height, g.day, g.coins, g.into, g.length, g.list, g.credited = time, height, L.blocks[height][1], b.coins, b.into, len(b.list), b.list, b.credited; g.gave = {to: x[0] for to, x in b.gave.items()}
        others = [x for x in L.boxes.values() if x is not b and x.world is not None]; g.alive = {x.number for x in others}; g.booked = {x.number: (x.gave[b.number], b.came.get(x.number, 0)) for x in others if b.number in x.gave}; g.dates = {x.number: x.day for x in others}; g.heights = {x.number: x.height for x in others}
