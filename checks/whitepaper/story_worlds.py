"""Makes `numbers_worlds.json`: a story with small numbers in which everything happens that steps 11 to 22 in Part 3 of the Eukosmia Specification speak of, with the whole state after each block. Whoever writes a program from the text can hold it against this.
Some payments in it break one rule each, and don't count. A program that never refuses anything would play a story without them just as well.
    python3 story_worlds.py        makes the story, every 16 blocks of it by the luck of one number. The seven at the end of this file were found by trying many (seven others can be given instead)
Written by Claude, a model made by Anthropic (28 to 30 December 2026). No person has checked it yet."""
import json, random, sys
from worlds_ref import *
PAY = "2.2: yesterday's pay, in the very block with which it comes onto the list"
RULES = dict(cap=1_000_000, tick_block=1, day=4, period=12, pace=3, end=48); START, WEEK, LONG = 3, 2, 3

def state(E):
    return dict(clock=E.clock, coins={str(k): list(c) for k, c in sorted(E.coins.items())}, idle={str(d): x for d, x in sorted(E.idle.items()) if x}, dust=E.dust, prizes=E.prizes, wages=E.wages, expired=E.expired,
                boxes={str(n): dict(date=b.date, named=b.named, coins=b.coins, into=b.into, given={str(m): x for m, x in sorted(b.given.items())}, height=b.height, work=b.work, work_day=b.work_day, booked=b.booked, least=b.least, room=b.room) for n, b in sorted(E.boxes.items())},
                lots=[[n, l[0], end, l[1], l[2], sorted(l[3])] for (n, end), l in sorted(E.lots.items())], pay=E.pay[-1], done=E.done[-1],
                places=E.places, opened=E.opened, work_today=E.today_work, gone_today=E.r.new((E.clock - 1) // E.r.DAY) - E.today_new, book=dict(blocks=E.blocks, misses=E.misses, locks={k: v[:] for k, v in sorted(E.book.items())}))

class Story(Worlds):                                             # step 14 read wrongly: as if a day's new coins made a box's time begin anew. Does it ever matter?
    def __init__(s, rules): Worlds.__init__(s, rules); s.renewed, s.matters, s.morning = {}, False, False; s.touched, s.old, s.zero, s.dates = [], [], [], {}
    def touch(s, b, t): s.touched.append(id(b)); Worlds.touch(s, b, t)
    def begin_day(s, t):
        lost = lambda b, d: s.older(b.coins, s.age(t - 1, d), s.age(t, d)); into = {n: b.into for n, b in s.boxes.items()}
        s.matters |= any(lost(b, b.date) != lost(b, max(b.date, s.renewed.get(n, 0))) for n, b in s.boxes.items())
        if t: s.morning |= any(s.r.new(t) * b.least // s.r.out(t * s.r.DAY) != s.r.new(t) * min(b.least, lost(b, b.date)) // s.r.out(t * s.r.DAY) for b in s.boxes.values() if s.age(t, b.date) < 2 * s.r.P)
        Worlds.begin_day(s, t)
        for n, b in s.boxes.items():
            if b.into > into[n]: s.renewed[n] = min(t, b.named + s.r.P)

def by_turns(new, coins):                                        # step 16 read wrongly: those who fall short are worked out one after the other, and not all at once
    whole = {n: sum(x.values()) for n, x in new.items()}; short = {}
    while True:
        gets = lambda n: coins[n] + sum(new[k].get(n, 0) * (short[k] if k in short else 1) // (whole[k] if k in short else 1) for k in new)
        short = {n: 0 for n in short}
        for _ in new:
            for n in short: short[n] = min(whole[n], gets(n))
        more = [n for n in new if n not in short and gets(n) < whole[n]]
        if not more: return {n: (short.get(n, whole[n]), whole[n]) for n in new}
        short.update({n: 0 for n in more})

def in_rounds(new, coins, rounds):                               # step 16 with another number of rounds
    whole = {n: sum(x.values()) for n, x in new.items()}; short = {}
    while True:
        gets = lambda n: coins[n] + sum(new[k].get(n, 0) * (short[k] if k in short else 1) // (whole[k] if k in short else 1) for k in new)
        short = {n: 0 for n in short}
        for _ in range(rounds(len(new), len(short))): short = {n: min(whole[n], gets(n)) for n in short}
        more = [n for n in new if n not in short and gets(n) < whole[n]]
        if not more: return {n: (short.get(n, whole[n]), whole[n]) for n in new}
        short.update({n: 0 for n in more})

def going_on(new, coins):                                        # step 16 read wrongly: when somebody joins those who fall short, the rounds go on from the last amounts, and not from nothing
    whole = {n: sum(x.values()) for n, x in new.items()}; short = {}
    while True:
        gets = lambda n: coins[n] + sum(new[k].get(n, 0) * (short[k] if k in short else 1) // (whole[k] if k in short else 1) for k in new)
        for _ in new: short = {n: min(whole[n], gets(n)) for n in short}
        more = [n for n in new if n not in short and gets(n) < whole[n]]
        if not more: return {n: (short.get(n, whole[n]), whole[n]) for n in new}
        short.update({n: 0 for n in more})

def tell(luck, blocks=112, hurry=False):                         # luck: seven numbers, one for every 16 blocks
    r = random.Random(); E = Story(Rules(**RULES)); E.START, E.WEEK, E.LONG = START, WEEK, LONG; story = []; seen = set(); home = []; fetched = []; hush = {}; gone_coins = {}
    for i in range(blocks):
        if i % 16 == 0: r.seed(luck[i // 16])
        if i == 24 and hurry and not EARLY <= seen: break        # these can only happen at the beginning, so don't go on without them
        does = []; first = E.places; newest = max(0, (E.clock - 1) // E.r.DAY)        # what comes onto the list with this block, yesterday's pay included, can't be spent in it (rule 2.2). And no message can name a day of which there is no block yet
        had = {n: (b.coins, b.date) for n, b in E.boxes.items()}; E.touched, E.old, E.zero = [], [], []
        for n in had:                                              # now and then, a world falls silent for a while, and nobody gives it anything
            if r.random() < (.12 if E.boxes[n].booked and SILENT not in seen else .02) and hush.get(n, 0) < i: hush[n] = i + r.choice((12, 21, 25))
        def contents(E):
            t = E.today(); there = sorted(E.boxes); awake = [n for n in there if hush.get(n, 0) <= i]; free = awake[:]; came = []; now = []; E.free = E.held = E.prizes; spent_worth = lambda k: E.r.left(gone_coins[k][0], E.age(t, gone_coins[k][1])); gone = [n for n in range(1, E.opened + 1) if n not in E.boxes]; nobody = gone + [E.opened + 7]; fresh = []
            if t > newest and any(x > 9 and E.age(t - 1, d) > E.r.P and E.age(t, d) < 2 * E.r.P for x, d in had.values()): seen.add("a box runs out for more than one day in a row")
            def message(n, b):                                 # what a world may write
                day = min(newest, max(0, t - r.randint(0, 3 * E.r.P if r.random() < .35 else E.r.P))); old = t - 2 * E.r.P - 2
                if 0 < b.named <= old and r.random() < .7: day = old          # word from a world that had fallen silent, and that knows of nothing newer
                others = [m for m in awake if m != n]; h = max(0, b.height + r.randint(-1, 4)); given = {}
                for to in [0] + others + ([n + 50] if r.random() < .05 else []) + (fresh if r.random() < (.3 if OPENED in seen else .9) else []):
                    if r.random() < .5: given[to] = max(0, b.given.get(to, 0) + r.randint(-50, 3 * (b.coins + 5)))
                lists = sorted({r.randint(max(1, b.given.get(0, 0) - 60), given[0]) for _ in range(r.choice((0, 0, 1, 2)))} | {given[0]}) if given.get(0) else [0] if 0 in given else []
                return dict(height=h, day=day, given=given, lists=lists, knows={}, work=None if r.random() < .3 else b.work - r.choice((0, 0, r.randint(1, 99))) if b.work is not None and r.random() < .2 else 100 * i + r.randint(-150, 60))
            def write(those): return [dict(box=n, height=m["height"], day=m["day"], given=[[to, x] for to, x in sorted(m["given"].items())], lists=m["lists"], knows=[[k, x] for k, x in sorted(m["knows"].items())], work=m["work"]) for n, m in sorted(those.items())]
            def would(g):                                      # what a gift would bring, if it could be fetched now
                return next((E.r.left(g[2] * l[1] // (end - l[0]), E.age(t, l[2])) for (m, end), l in E.lots.items() if m == g[0] and l[0] <= g[1] and g[1] + g[2] <= end), 0)
            def wrong(kind=None):                                 # a payment that breaks one rule, and nothing else is wrong with it. It doesn't count
                good = [k for k in sorted(E.coins) if k < first and E.worth(k) > 40]; twice = [k for k in now if spent_worth(k)]; early = [k for k in sorted(E.coins) if k >= first]; spent = {k: E.r.left(v, E.age(t, d)) for k, (v, d) in gone_coins.items()}; spent = [(k, x) for k, x in spent.items() if x]; k = r.choice([x for x, name in KINDS.items() if name not in seen] or list(range(18))) if kind is None and r.random() < .5 else r.randrange(18) if kind is None else kind; k = r.choice((k, 4, 8)) if fresh and kind is None else k; to = fresh or nobody; pay = dict(opens=[], gives=[], makes=[])
                if k == 0 and early: n = r.choice(early); pay.update(spends=n, makes=[[E.worth(n), "p"]]); why = PAY if E.coins[n][1] < t else "2.2: a coin that another payment of this block makes"
                elif k == 1 and spent: n, x = r.choice(spent[-9:]); pay.update(spends=n, makes=[[x, "p"]]); why = "2.2: a coin that has been spent before"
                elif k == 2 and any(map(would, came)): g = r.choice([g for g in came if would(g)]); pay.update(spends_gift=list(g), makes=[[would(g), "p"]]); why = "step 17: a gift whose message has come with this very block"
                elif k == 3 and any(map(would, fetched)): g = r.choice([g for g in fetched if would(g)]); pay.update(spends_gift=list(g), makes=[[would(g), "p"]]); why = "step 17: a gift that has been fetched before"
                elif k == 4 and good: n = r.choice(good); x = r.randint(1, 40); pay.update(spends=n, gives=[[r.choice(to), x]], makes=[[E.worth(n) - x, "p"]] if E.worth(n) > x else []); why = "step 15: a box that another payment of this block has opened" if fresh else "step 15: a box that isn't on the list"
                elif k == 5 and good: n = r.choice(good); pay.update(spends=n, makes=[[E.worth(n) + 1, "p"]]); why = "step 7: it makes more than it brings"
                elif k == 10 and good: n = r.choice(good); pay.update(spends=n, makes=[[E.worth(n) - 1, "p"]]); why = "step 7: it makes less than it brings"
                elif k == 11 and good: n = r.choice(good); pay.update(spends=n, makes=[[E.worth(n), "p"], [0, "p"]]); why = "step 7: a coin of nothing"
                elif k == 12 and twice: n = r.choice(twice); pay.update(spends=n, makes=[[spent_worth(n), "p"]]); why = "2.2: a coin that another payment of this block has spent"
                elif k == 13 and good: n = r.choice(good); x = E.free + r.randint(1, 9); pay.update(spends=n, claims=x, makes=[[E.worth(n) + x, "p"]]); why = "step 7: it claims more than the prizes still hold"
                elif k == 14 and good and E.prizes > E.free: n = r.choice(good); x = r.randint(E.free + 1, E.prizes); pay.update(spends=n, claims=x, makes=[[E.worth(n) + x, "p"]]); why = "step 7: it claims what has been paid into the prizes with this very block"
                elif k == 9 and good and t: n = r.choice(good); q = r.choice((t, t - E.r.P - 2)); x = r.randint(1, 40); pay.update(spends=n, opens=[[E.opened + 1, q]], gives=[[E.opened + 1, x]], makes=[[E.worth(n) - x, "p"]] if E.worth(n) > x else []); why = "4.4: a payment that names a day that isn't over" if q == t else "4.4: a payment that names a day too long ago"
                elif k == 16 and free:
                    n = r.choice(free); why = "step 16: two messages for the same box in one payment"; seen.add(why); does.append(dict(messages=write({n: message(n, E.boxes[n])}) + write({n: message(n, E.boxes[n])}), void=why)); return
                elif (5 < k < 9 or k in (15, 17)) and there + fresh:
                    n = r.choice(there or fresh); k = k if there else 8; those = {n: message(n, E.boxes[n])}; those[n]["given"].pop(n, None); other = [m for m in free if m != n]
                    if other and r.random() < .5: m = r.choice(other); those[m] = message(m, E.boxes[m])
                    if n in E.heard: why = "step 16: a second message for the same box in this block"
                    elif k == 6: those[n]["day"] = t + r.randint(1, 2); why = "step 16: a day later than today"
                    elif k == 15: those[n]["given"][n] = r.randint(0, 99); why = "step 16: a message that names its own box as a receiver"
                    elif k in (7, 17): x = r.randint(2, 9999); those[n]["given"][0] = x; those[n]["lists"] = [x, x] if k == 7 else [x + 1, x]; why = "step 16: a line that says no more than the one before" if k == 7 else "step 16: a line that says less than the one before"
                    else: x = r.choice(to); those[x] = those.pop(n); those[x]["given"].pop(x, None); why = "step 16: a box that has only been opened in this block" if fresh else "step 16: a box that isn't on the list"
                    if k != 15 and any(set(m["given"]) - {0} == {n} for n, m in those.items()): return
                    assert E.messages(those) is None, why; seen.add(why)
                    if len(those) > 1: seen.add("a wrong message that spoils another one with it")
                    does.append(dict(messages=write(those), void=why)); return
                else: return
                if pay["opens"] and pay["opens"][0][1] < 0: return
                seen.add(why); does.append(dict(payment=pay, void=why))
            def opens(q):                                       # a payment opens a box, and names day q
                gone and E.opened == max(gone) and E.opened not in E.boxes and seen.add("a box is opened after the newest one has left the list"); n = E.open(q); fresh.append(n); pay["opens"].append([n, q])
                if q + E.r.P + 1 == t: seen.add(LAST)
                return n
            nothing = [k for k in sorted(E.coins) if k < first and not E.worth(k)]
            if nothing and r.random() < .3: k = r.choice(nothing); gone_coins[k] = E.coins[k][:2]; E.spend(k); does.append(dict(payment=dict(opens=[], gives=[], makes=[], spends=k))); seen.add("a coin that is worth nothing anymore is spent")
            for part in r.sample(("payment", "messages", "messages", "wrong", "wrong"), 5):
                if part == "wrong":
                    if r.random() < .3: wrong()
                    continue
                mine = [k for k, c in sorted(E.coins.items()) if k < first and E.worth(k) > 40]; ready = [g for g in home if E.worth_home(*g)]
                if part == "payment" and (mine or ready) and r.random() < .6:      # a coin or a gift from another world goes, some of it into a box or two, the rest comes back
                    pay = dict(opens=[], gives=[], makes=[])
                    if ready and r.random() < .5 or not mine:
                        g = r.choice(ready); home.remove(g); fetched.append(g); v, w, l = E.worth_home(*g); w = E.spend_home(*g); pay["spends_gift"] = list(g); seen.add("a gift from another world is spent")
                        if v < g[2]: seen.add("a gift of which there was less in the box")
                        if w < v: seen.add("a gift that was fetched late")
                    else: k = r.choice(mine); gone_coins[k] = E.coins[k][:2]; now.append(k); w = E.spend(k); pay["spends"] = k
                    left = w; new = None
                    if E.free > 1 and r.random() < .1: x = r.randint(1, E.free); E.free -= x; E.prizes -= x; left += x; pay["claims"] = x; seen.add("somebody claims a prize")
                    if left > 10 and r.random() < .1: x = r.randint(1, left // 4); E.prizes += x; left -= x; pay["into_prizes"] = x; seen.add("somebody adds to the prizes")
                    if len(E.boxes) < 3 and left > 10 and r.random() < .5: q = t - E.r.P - 1 if LAST not in seen and t > E.r.P and r.random() < .7 else max(0, t - r.randint(1, E.r.P + 1)); one_more = len(E.boxes) < 2 and left > 60 and r.random() < .4; new = opens(q); opens(q) if one_more else None
                    for n in [n for n, _ in pay["opens"]] + awake:
                        if left > 10 and (r.random() < .5 or n in fresh): x = r.randint(1, left // 3); E.give(n, x); pay["gives"].append([n, x]); left -= x
                    if new and left > 10 and r.random() < .3: x = r.randint(1, left // 2); E.give(new, x); pay["gives"].append([new, x]); left -= x; seen.add("a payment that puts two gifts into the box that it opens")
                    if len(pay["opens"]) > 1: seen.add("a payment that opens two boxes")
                    if left > 40 and r.random() < .3: E.make(1, "p"); pay["makes"].append([1, "p"]); left -= 1
                    if left: E.make(left, "p"); pay["makes"].append([left, "p"])
                    does.append(dict(payment=pay))
                    if pay.get("into_prizes") and r.random() < .5: wrong(14)
                    if new and r.random() < .7: wrong()
                if part == "messages":
                    those = {n: None for n in list(free) if r.random() < .22 * (1 if n % 3 else .3)}
                    if len(those) == 1 and len(free) > 1 and r.random() < (.7 if ROUNDS in seen else .9): those[r.choice([n for n in free if n not in those])] = None
                    if len(those) == 2 and len(free) > 2 and r.random() < (.5 if ROUNDS in seen else .9): those[r.choice([n for n in free if n not in those])] = None
                    if not those: continue
                    for n in those:
                        free.remove(n); those[n] = message(n, E.boxes[n])
                    for n, m in those.items():
                        know = {k: (those[k]["height"] + (r.random() < .2) if k in those and r.random() < .7 else E.boxes[k].height + r.choice((-2, -1, 0, 0, 0, 0, 1))) for k in there if k != n and r.random() < .5}; know.update({k: r.randint(0, 9) for k in gone if r.random() < .3}); know.update({k: 0 for k in fresh}); m["knows"] = {k: x for k, x in know.items() if x >= 0}
                    was = {n: (E.before[n], E.boxes[n].booked, E.age(t, E.boxes[n].date), dict(E.boxes[n].given)) for n in those}; mark = {n: (E.boxes[n].work, E.boxes[n].work_day) for n in those}; alone = [E.count({n: m}) is not None for n, m in those.items()]; dates = {k: b.date for k, b in E.boxes.items()}; ok = E.messages(those); assert ok is not None
                    does.append(dict(messages=write(those), sums_count=ok))
                    if not ok and all(E.boxes[k].height < x <= those[k]["height"] and not those[k]["given"] if k in those else k not in E.boxes or E.before.get(k, (0,))[0] >= x for n, m in those.items() if m["given"] for k, x in m["knows"].items()): seen.add("sums that wait for those of a message that names none")
                    every = those; those = {n: m for n, m in every.items() if m["given"]}          # (one without sums is only a sign of life)
                    new = {n: {to: x - was[n][3].get(to, 0) for to, x in m["given"].items() if x > was[n][3].get(to, 0)} for n, m in those.items()}; paid = E.shared(new, {n: was[n][0][1] for n in those}); short = [n for n in those if paid[n][0] < paid[n][1]]
                    if ok and E.shared(new, {n: had[n][0] for n in those}) != paid: seen.add("a day begins with this block, and it matters what a box has lost or got that morning")
                    if ok and in_rounds(new, {n: was[n][0][1] for n in those}, lambda all_, short: short) != paid: seen.add("three messages, and as many rounds as fall short would be too few")
                    if ok and going_on(new, {n: was[n][0][1] for n in those}) != paid: seen.add("somebody joins those who fall short, and it matters that the rounds begin anew")
                    if ok and in_rounds(new, {n: was[n][0][1] for n in those}, lambda all_, short: all_ - 1) != paid: seen.add("three messages, and one round less would be too few")
                    if ok and by_turns(new, {n: was[n][0][1] for n in those}) != paid: seen.add("two that fall short, and it matters that both are worked out at once")
                    lacks = lambda n, k, x: k in E.boxes and x > E.before.get(k, (-1,))[0] and k not in those          # what would be missing if any message in the same payment did
                    if not ok and not any(lacks(n, k, x) for n in short for k, x in those[n]["knows"].items()): seen.add("a message that builds on a newer block than the one of which the message beside it speaks")
                    lacking = {n for n in those for k, x in those[n]["knows"].items() if k in E.before and x > max(E.before[k][0], those[k]["height"] if k in those else -1)}
                    if ok and short and lacking - set(short): seen.add("one falls short, and something is missing only for another message beside it")
                    if not ok and not any(k in E.boxes and x > max(E.boxes[k].height, those[k]["height"] if k in those else -1) for n in short for k, x in those[n]["knows"].items()): seen.add("a message that builds on one that has come in with another payment of the same block")
                    if ok and any(k in fresh for n in short for k in those[n]["knows"]): seen.add(TOO_NEW)
                    if ok and any(k not in E.boxes for n in short for k in those[n]["knows"]): seen.add("a message that builds on a world whose box is gone, and doesn't wait for it")
                    if ok:
                        gets = {}
                        for n, x in new.items():
                            for to, v in x.items(): gets.setdefault(to, []).append(v * paid[n][0] // paid[n][1])
                        E.zero += [(k, dates[k]) for k, y in gets.items() for q in y if k in E.boxes and k in E.before and not q]
                        old = {k for m in those.values() for k in m["given"]} - set(gets) - set(every) - {0}
                        E.old += [k for k in old if k in E.before and k in E.boxes]
                        if any(l[1] == 0 and l[2] == t and n in new and end in every[n]["lists"] and end > was[n][3].get(0, 0) for (n, end), l in E.lots.items()): seen.add("a list that brings nothing, and is written down all the same")
                        if any(k in E.boxes and k and k not in E.before and any(y) for k, y in gets.items()): seen.add("something for a box that another payment of this block has opened")
                    for n, m in every.items():
                        b = E.boxes[n]; (height, coins), booked, age, base = was[n]
                        if not m["given"]: seen.add("a message that names no sums")
                        if b.booked > booked: seen.add("work is booked")
                        w, day = mark[n]
                        if m["work"] is not None and t < E.START: seen.add("work that is named too early, and doesn't count")
                        if m["work"] is not None and m["day"] < E.START <= t: seen.add("work of a day before START, in a message that comes in later, and doesn't count")
                        if w is not None and m["work"] == w and m["day"] > day: seen.add("the same work once more, on a later day")
                        if w is not None and m["work"] is not None and m["work"] < w and m["day"] > day: seen.add("less work than before, on a later day")
                        if w is not None and m["work"] is not None and m["work"] > w:
                            e = len(E.pay) - 1; exact = lambda x, y: x[0] * y[1] < y[0] * x[1]; rough = lambda x, y: x[1] and y[1] and x[0] // x[1] < y[0] // y[1]
                            def books(first, less=exact):          # what would be booked if the runs of LONG days counted from this one on?
                                best = E.rate(e, E.WEEK)
                                for j in range(max(first, E.LONG), e + 1):
                                    if less(E.rate(j, E.LONG), best): best = E.rate(j, E.LONG)
                                return (m["work"] - w) * best[0] * (E.SHARE - 1) // (best[1] * E.SHARE) if best[1] else 0
                            if m["day"] >= E.START:
                                right = books(day + 1); assert b.booked == booked + right
                                if books(day + 1, rough) != right: seen.add("two rates that differ only behind the point")
                                if books(max(day + 1, e)) != right: seen.add("LONG days that ended before yesterday were the cheapest")
                                if books(day + 2) != right: seen.add("LONG days that ended on `work_day` itself were the cheapest")
                                if books(day) != right: seen.add("LONG days that ended too early would have been cheaper")
                                if books(0) != books(day): seen.add("LONG days that ended long before `work_day` would have been cheaper still")
                        if age > E.r.P and coins: seen.add("a box that had begun to run out is heard from")
                        if E.age(t, b.date) > E.r.P and b.coins: seen.add("a message that is too old to keep the box whole")
                        if not m["given"]: continue
                        if not ok: seen.add("sums that have to wait"); continue
                        new = {to: x - base.get(to, 0) for to, x in m["given"].items() if x > base.get(to, 0)}; comes = sum(max(0, q["given"].get(n, 0) - was[k][3].get(n, 0)) for k, q in those.items())
                        if any(k in E.before and k not in those and E.before[k][0] < x for k, x in m["knows"].items()): seen.add("a message that builds on something that isn't here, and counts because the box can pay")
                        if any(x < base.get(to, 0) for to, x in m["given"].items()): seen.add("a sum that is smaller than what has been booked")
                        if any(to > 40 for to in new): seen.add("something for a box that isn't there")
                        if sum(new.values()) > coins + comes: seen.add("less in the box than was given")
                        if comes and coins < sum(new.values()) <= coins + comes: seen.add("a box that can pay only because of what comes in with the same payment")
                        if any(to in E.boxes for to in new): seen.add("straight from one world to another")
                        if 0 in new:
                            a = base.get(0, 0); ends = [e for e in m["lists"] if e > a]
                            if len(ends) > 1: seen.add("a message with more than one new list")
                            if len(ends) < len(m["lists"]): seen.add("a list that has been booked before, beside a new one")
                            for end in ends:
                                while a < end: v = r.randint(1, end - a); came.append((n, a, v)); a += v
                    if ok and len(those) > 1 and not any(alone): seen.add("messages that need each other")
                    if ok and len(short) > 1: seen.add("two that fall short in one payment")
            good = [k for k in sorted(E.coins) if k < first and E.worth(k) > 40]
            if E.free < E.held and good:                       # somebody has claimed a prize in this block. Now another claims all that the prizes held before it
                n = good[0]; does.append(dict(payment=dict(opens=[], gives=[], makes=[[E.worth(n) + E.held, "p"]], spends=n, claims=E.held), void=KINDS[13])); seen.add(TOGETHER)
            if came and r.random() < .15: wrong(2)
            home.extend(came)
        boxes = set(E.boxes); lots = set(E.lots); swing = r.choice((1, 2, 5)) if i % 4 == 0 else swing; stale = int(r.random() < .15); work = [r.randint(10, 100) * swing for _ in range(stale + 1)]
        E.block(stale=stale, finder="f" if i else None, named=["a", "b"], contents=contents, work=work); assert E.check(), i
        t = (E.clock - 1) // E.r.DAY
        for k in {k for k, _ in E.zero}:
            if E.touched.count(id(E.boxes[k])) == sum(x == k for x, _ in E.zero) and E.boxes[k].date != min(d for x, d in E.zero if x == k): seen.add("a gift from another world that brings nothing, and yet the box's time begins anew")
        if any(E.boxes[k].date < min(t, E.boxes[k].named + E.r.P) for k in E.old): seen.add("a message that names only an old sum for another world, whose box's time does not begin anew")
        if boxes - set(E.boxes): seen.add("a box leaves the list")
        if E.matters: seen.add("a box runs out although new coins have come into it")
        if E.morning: seen.add("it matters that `least` leaves out what has run out this morning")
        if lots - set(E.lots): seen.add("a lot leaves the list")
        story.append(dict(block=i, work=work, stale=stale, does=does, then=state(E)))
    return story, seen

SILENT = "a box runs out although new coins have come into it"
OPENED, LAST, ROUNDS = "something for a box that another payment of this block has opened", "a box that a payment opens on the last day on which it counts", "three messages, and as many rounds as fall short would be too few"        # rare, so the story looks for them
KINDS = {0: PAY, 1: "2.2: a coin that has been spent before", 2: "step 17: a gift whose message has come with this very block", 3: "step 17: a gift that has been fetched before", 4: "step 15: a box that isn't on the list", 5: "step 7: it makes more than it brings", 6: "step 16: a day later than today", 7: "step 16: a line that says no more than the one before", 8: "step 16: a box that isn't on the list", 9: "4.4: a payment that names a day too long ago", 10: "step 7: it makes less than it brings", 11: "step 7: a coin of nothing", 12: "2.2: a coin that another payment of this block has spent", 13: "step 7: it claims more than the prizes still hold", 14: "step 7: it claims what has been paid into the prizes with this very block", 15: "step 16: a message that names its own box as a receiver", 16: "step 16: two messages for the same box in one payment", 17: "step 16: a line that says less than the one before"}
WHAT = "A story with small numbers. Each block is found by the lock 'f' (the very first one by nobody), names one near miss each of the locks 'a' and 'b' (where 'stale' is 1, that of 'a' is the stale block), and holds the payments under 'does', in this order. work: how much work each of its steps stands for, the stale block's first. 'messages' are those that come in one payment, and sums_count says whether their sums count. A payment with 'void' doesn't count at all, and says which rule it breaks. (On the real chain, no node accepts a block that holds one. Here the rest of the block stands, so that one story can show many.) 'then' is the whole state after the block. spends_gift: [box, where it begins in that world's count, amount]. gives: [box, amount]. claims: what a claim brings out of the prizes. into_prizes: what is added to them. given: [receiver, sum]. lists: where the lists of gifts to our own ledger end. knows: [box, height]. lots: [box, from, to, what left the box for it, day, where the gifts begin that have been spent]. pay and done: up to the end of the last whole day."
NUMBERS = dict(CAP=RULES["cap"], BLOCK=1, DAY=4, P=3, PACE=3, END=48, FINDER=20, PRIZE=16, BACK=8, START=START, SHARE=16, WEEK=WEEK, LONG=LONG)
EVERYTHING = {"a gift from another world is spent", "a gift of which there was less in the box", "a gift that was fetched late", "sums that have to wait", "messages that need each other", "a message that builds on something that isn't here, and counts because the box can pay", "a box that can pay only because of what comes in with the same payment", "two that fall short in one payment", "a sum that is smaller than what has been booked", "something for a box that isn't there", "less in the box than was given", "straight from one world to another", "work is booked",
              "a box that had begun to run out is heard from", "a message that is too old to keep the box whole", "a box runs out although new coins have come into it", "a day begins with this block, and it matters what a box has lost or got that morning", "a box leaves the list", "a lot leaves the list", "a message with more than one new list",
              "a message that names no sums", "sums that wait for those of a message that names none",
              "a box runs out for more than one day in a row", "a message that builds on a world whose box is gone, and doesn't wait for it", "a message that builds on a newer block than the one of which the message beside it speaks", "a list that has been booked before, beside a new one", "one falls short, and something is missing only for another message beside it", "the same work once more, on a later day", "less work than before, on a later day", "two that fall short, and it matters that both are worked out at once", "LONG days that ended too early would have been cheaper", "work that is named too early, and doesn't count", "work of a day before START, in a message that comes in later, and doesn't count", "a message that builds on one that has come in with another payment of the same block",
              PAY, "2.2: a coin that has been spent before", "4.4: a payment that names a day that isn't over", "4.4: a payment that names a day too long ago", "a box that a payment opens on the last day on which it counts", "step 7: it makes more than it brings", "step 15: a box that isn't on the list", "step 17: a gift whose message has come with this very block", "step 17: a gift that has been fetched before",
              "step 16: a box that isn't on the list", "step 15: a box that another payment of this block has opened", "step 16: a box that has only been opened in this block", "step 16: a day later than today", "step 16: a line that says no more than the one before", "step 16: a line that says less than the one before", "step 16: a second message for the same box in this block", "a wrong message that spoils another one with it"}
EVERYTHING |= {"step 7: it makes less than it brings", "step 7: a coin of nothing", "2.2: a coin that another payment of this block has spent", "step 7: it claims more than the prizes still hold", "somebody claims a prize", "somebody adds to the prizes",
               "step 7: it claims what has been paid into the prizes with this very block", "somebody joins those who fall short, and it matters that the rounds begin anew", "a gift from another world that brings nothing, and yet the box's time begins anew", "something for a box that another payment of this block has opened", "LONG days that ended before yesterday were the cheapest", "LONG days that ended on `work_day` itself were the cheapest", "LONG days that ended long before `work_day` would have been cheaper still", "it matters that `least` leaves out what has run out this morning", "2.2: a coin that another payment of this block makes", "step 16: a message that names its own box as a receiver", "step 16: two messages for the same box in one payment", "a payment that puts two gifts into the box that it opens", "a payment that opens two boxes",
               "a box is opened after the newest one has left the list", "a coin that is worth nothing anymore is spent", "a message that names only an old sum for another world, whose box's time does not begin anew", "a list that brings nothing, and is written down all the same",
               "three messages, and as many rounds as fall short would be too few", "three messages, and one round less would be too few", "two rates that differ only behind the point"}
TOGETHER, TOO_NEW = "two claims in one block that bring more than the prizes held, though neither does so by itself", "a message that builds on a world whose box has only been opened in this block, and doesn't wait for it"
EVERYTHING |= {TOGETHER, TOO_NEW}
EARLY = {"work that is named too early, and doesn't count", "work of a day before START, in a message that comes in later, and doesn't count"}
if __name__ == "__main__":
    luck = [int(x) for x in sys.argv[1:8]] or [100604, 79295, 198050, 942146, 407552, 997112, 141380]; story, seen = tell(luck); assert EVERYTHING <= seen, EVERYTHING - seen
    json.dump(dict(what=WHAT, rules=NUMBERS, story=story), open("numbers_worlds.json", "w"), separators=(",", ":"))
    print("luck %s, %d blocks, %d payments that don't count: %s" % (luck, len(story), sum("void" in q for b in story for q in b["does"]), "; ".join(sorted(seen))))
