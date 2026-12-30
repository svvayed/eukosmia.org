"""Boxes and other worlds, by the rules of 1 January 2027 (the Eukosmia Specification, 2.3 to 2.5, 4.5, 5.4 to 5.7 and 9.1 to 9.4), in whole numbers. The reference program to steps 11 to 22 in its Part 3, which it follows step by step.
It stands on `money_ref.py`, the program for the money itself. No cryptography, no network: whether a message is genuine, and whether a gift stands on a list, is somebody else's business.
Python 3.8 or later, nothing to install. Written by Claude, a model made by Anthropic (28 to 30 December 2026). No person has checked it yet."""
from money_ref import Rules, Money

class Box:
    def __init__(s, date, named):
        s.date, s.named = date, named                            # `date` is like a coin's. `named` is the newest day of ours that a message from there has named, or, before the first one, the day that the payment named which opened the box
        s.coins = 0                                              # what lies in it
        s.into = 0                                               # all that our own ledger has ever put into it. (That's what the other ledger reads here. What other worlds have given, it reads in their own messages)
        s.given = {}                                             # for each receiver (0 is our own ledger): how much of all that this world has ever given to it has been booked here
        s.height = -1                                            # the newest block over there up to which that has been done
        s.work = s.work_day = None                               # the most work that a message has named, and the newest day of ours that such a message named
        s.booked, s.least, s.room = 0, 0, []                     # what its miners have earned and not got yet, the least that lay in the box today, and the most that it could have been paid on each of the last LONG days

class Worlds(Money):
    START, SHARE, WEEK, LONG = 3200, 16, 8, 64                   # step 11
    def __init__(s, rules):
        Money.__init__(s, rules); s.boxes = {}; s.opened = 0
        s.lots = {}                                              # what has come home: (giver, up to which total) -> [from which total, what left the box for it, day, which gifts on it have been spent]
        s.pay, s.done = [0], [0]                                 # up to the end of each day: all new coins that have reached our own miners, and all the work in our own blocks and in the stale ones that they have named
        s.today_work = s.today_new = 0
        s.expired = 0                                            # all that has ever run out in boxes. Nobody gets it: the coins themselves are over there
        s.before, s.ready, s.heard = {}, set(), set()            # for one block only: height and coins of each box before it, the lots that were there before it, and the worlds of which it has a message already

    # ---- step 13: how old is what lies in a box?
    def f(s, a): P = s.r.P; return 0 if a >= 2 * P else P**2 - max(0, a - P)**2
    def older(s, x, a, b): return x if b <= a else x * s.f(b) // s.f(a) if s.f(a) else 0
    def touch(s, b, t): b.date = max(b.date, min(t, b.named + s.r.P))

    # ---- step 14: when a day begins
    def begin_day(s, t):
        r = s.r
        if t: s.done.append(s.done[-1] + s.today_work); s.pay.append(s.pay[-1] + s.today_new * s.blocks // r.STEPS); s.today_work = 0       # what stale blocks stand for reaches nobody
        Money.begin_day(s, t)
        for n in sorted(s.boxes):                                # what runs out in the boxes is struck off, and nobody gets it
            b = s.boxes[n]; new = s.age(t, b.date); x = s.older(b.coins, s.age(t - 1, b.date), new); s.expired += b.coins - x; b.coins = x
            if new >= 2 * r.P: del s.boxes[n]
        s.lots = {k: l for k, l in s.lots.items() if s.age(t, l[2]) < 2 * r.P}
        away = 0                                                 # new coins for the miners there
        for n in sorted(s.boxes):
            b = s.boxes[n]; most = r.new(t) * b.least // r.out(t * r.DAY) if t else 0
            x = min(b.booked, most); b.room = (b.room + [most])[-s.LONG:]; b.booked = min(b.booked - x, sum(b.room)); away += x
            b.coins += x; b.into += x; b.least = b.coins
        s.wages -= away; s.today_new = r.new(t) - away

    # ---- step 15: a gift from our own ledger. (Whoever makes it has spent coins for it, as with any payment.)
    def open(s, names):
        s.opened += 1; t = s.today(); s.boxes[s.opened] = Box(min(t, names + s.r.P), names); return s.opened
    def give(s, n, amount): b = s.boxes[n]; b.coins += amount; b.into += amount; s.touch(b, s.today())

    # ---- step 16: messages from other worlds. One payment can bring those of several worlds
    def messages(s, those):
        """`those`: for each world (the number of its box) its message, a dictionary with `height`, `day`, and, if it likes, `given` (for each receiver, all that this world has ever given to it up to its block `height`. Without it, the message is only a sign of life), `lists` (for our own ledger, the sums at which its lists of gifts end, if more than one is new. The last one ends at `given`), `knows` (for each other world, the newest block of it on which this builds) and `work`.
        Returns None if one of them isn't right (then the payment is void), False if they're only a sign of life because their sums have to wait, and True if the sums count."""
        t = s.today()
        ends = {n: [e for e in m.get("lists") or () if e < m["given"][0]] + [m["given"][0]] if 0 in m.get("given", {}) else [] for n, m in those.items()}
        if any(n not in s.before or n in s.heard or m["day"] > t or n in (m.get("given") or {}) or list(m.get("lists") or ends[n]) != sorted(set(ends[n])) for n, m in those.items()): return None
        for n, m in those.items():                               # each is a sign of life, and its work counts
            b = s.boxes[n]; s.heard.add(n); b.named = max(b.named, m["day"]); s.touch(b, t)
            if m.get("work") is not None and m["day"] >= s.START: s.count_work(b, m["day"], m["work"])
        those = {n: m for n, m in those.items() if m.get("given")}                 # one that names no sums at all is nothing more than that
        found = s.count(those)
        if found is None: return False
        new, paid = found
        for n in sorted(those):                                  # everything that's new moves at once
            b = s.boxes[n]; b.height = max(b.height, those[n]["height"])
            for to, x in sorted(new[n].items()):
                was = b.given.get(to, 0); b.given[to] = was + x
                for end in ([e for e in ends[n] if e > was] if to == 0 else [was + x]):             # for our own ledger, one lot for each list that's new
                    y = (end - was) * paid[n][0] // paid[n][1]; b.coins -= y
                    if to == 0: s.lots[n, end] = [was, y, t, set()]; s.add(t, y); was = end
                    elif to in s.before: s.boxes[to].coins += y; s.touch(s.boxes[to], t)
                    else: s.expired += y                         # that world has no box here anymore
        return True
    def message(s, n, height, day, given=None, knows=None, work=None, lists=None): return s.messages({n: dict(height=height, day=day, given=given or {}, lists=lists, knows=knows or {}, work=work)})

    def count(s, those):
        """What's new in these messages, and how much of it can be paid? Returns None if the sums have to wait: somebody can't pay all that's new, and something on which his message builds isn't here."""
        new = {n: {to: g - s.boxes[n].given.get(to, 0) for to, g in m.get("given", {}).items() if g > s.boxes[n].given.get(to, 0)} for n, m in those.items()}
        paid = s.shared(new, {n: s.before[n][1] for n in those}); here = lambda k: max(s.before.get(k, (-1,))[0], those[k]["height"] if k in those else -1)
        if any(k in s.before and here(k) < h for n, m in those.items() if paid[n][0] < paid[n][1] for k, h in m.get("knows", {}).items()): return None
        return new, paid

    @staticmethod
    def shared(new, coins):
        """How much of what's new can each world pay? Returns for each (what it pays, all that's new). Unless something has decayed, or a ledger is broken, that's all of it for everybody."""
        whole = {n: sum(x.values()) for n, x in new.items()}; short = {}
        while True:
            sure = {n: coins[n] + sum(new[k].get(n, 0) for k in new if k not in short) for n in new}
            gets = lambda n: sure[n] + sum(new[k].get(n, 0) * p // whole[k] for k, p in short.items())
            short = {n: 0 for n in short}
            for _ in new: short = {n: min(whole[n], gets(n)) for n in short}
            more = [n for n in new if n not in short and gets(n) < whole[n]]
            if not more: return {n: (short.get(n, whole[n]), whole[n]) for n in new}
            short.update({n: 0 for n in more})

    # ---- step 17: a gift that has come home is spent like a coin, from the next block on. `start` and `amount`: where it stands in the giver's total
    def worth_home(s, n, start, amount):
        for (m, end), l in s.lots.items():
            if m == n and (m, end) in s.ready and l[0] <= start and start + amount <= end and start not in l[3]: v = amount * l[1] // (end - l[0]); return v, s.r.left(v, s.age(s.today(), l[2])), l
        return None
    def spend_home(s, n, start, amount):
        v, w, l = s.worth_home(n, start, amount); P = s.r.P; l[3].add(start); s.idle[l[2]] = s.idle.get(l[2], 0) - v
        s.dust += (v - w) * P**2 - v * max(0, s.age(s.today(), l[2]) - P)**2
        return w

    # ---- step 18: what work there earns
    def rate(s, i, w): a = max(0, i - w); return s.pay[i] - s.pay[a], s.done[i] - s.done[a]          # new coins that have reached our own miners, and all of their work, in the w days that ended with day i - 1
    def count_work(s, b, day, work):
        t = s.today(); i = len(s.pay) - 1
        if b.work is not None and work > b.work and i:
            best = s.rate(i, s.WEEK)
            for j in range(b.work_day + 1, i + 1):
                x = s.rate(j, s.LONG)
                if j >= s.LONG and x[0] * best[1] < best[0] * x[1]: best = x
            if best[1]: b.booked += (work - b.work) * best[0] * (s.SHARE - 1) // (best[1] * s.SHARE)
        if b.work is None or work > b.work: b.work = work; b.work_day = max(day, -1 if b.work_day is None else b.work_day)

    def block(s, stale=0, finder=None, named=(), contents=None, work=0):         # as for the money, and `work` says how much work each of its steps stands for: the stale blocks' first, and then its own. (One number, if they're all alike)
        def inside(E):
            s.before = {n: (b.height, b.coins) for n, b in s.boxes.items()}; s.ready = set(s.lots); s.heard = set()
            if contents: contents(E)
        s.works = work if isinstance(work, (list, tuple)) else [work] * (stale + 1); Money.block(s, stale, finder, named, inside)
        for b in s.boxes.values(): b.least = min(b.least, b.coins)
    def counted(s, i): s.today_work += s.works[i]

    # ---- step 19: what always holds
    def check(s):
        r, P = s.r, s.r.P; t = (s.clock - r.BLOCK) // r.DAY
        x = sum(S * (P**2 - max(0, s.age(t, d) - P)**2) for d, S in s.idle.items())
        assert all(b.coins >= 0 and b.booked >= 0 for b in s.boxes.values()) and s.wages >= 0 and all(S >= 0 for S in s.idle.values())
        return x + s.dust + P**2 * (s.prizes + s.wages + s.expired + sum(b.coins for b in s.boxes.values())) == P**2 * r.out((t + 1) * r.DAY)
