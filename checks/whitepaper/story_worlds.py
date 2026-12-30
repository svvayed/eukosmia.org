"""Makes `numbers_worlds.json`: a story with small numbers in which everything happens that steps 11 to 22 in Part 3 of the Eukosmia Specification speak of, with the whole state after each block. Whoever writes a program from the text can hold it against this.
Some payments in it break one rule each, and don't count. A program that never refuses anything would play a story without them just as well.
    python3 story_worlds.py 10975 70     makes the story: the first half by the luck of one number, the second by that of the other (with one number or none, it looks for another story, which can take more than an hour)
Written by Claude, a model made by Anthropic (28 and 29 December 2026). No person has checked it yet."""
import json, random, sys
from fractions import Fraction
from worlds_ref import *
RULES = dict(cap=1_000_000, tick_block=1, day=4, period=12, half=24, end=48); START, WEEK, LONG = 3, 2, 3

def state(E):
    return dict(clock=E.clock, coins={str(k): list(c) for k, c in sorted(E.coins.items())}, idle={str(d): x for d, x in sorted(E.idle.items()) if x}, dust=E.dust, prizes=E.prizes, wages=E.wages, expired=E.expired,
                boxes={str(n): dict(date=b.date, named=b.named, coins=b.coins, into=b.into, given={str(m): x for m, x in sorted(b.given.items())}, height=b.height, work=b.work, work_day=b.work_day, booked=b.booked, least=b.least, room=b.room) for n, b in sorted(E.boxes.items())},
                lots=[[n, l[0], end, l[1], l[2], sorted(l[3])] for (n, end), l in sorted(E.lots.items())], pay=E.pay[-1], done=E.done[-1])

class Story(Worlds):                                             # step 14 read wrongly: as if a day's new coins made a box's time begin anew. Does it ever matter?
    def __init__(s, rules): Worlds.__init__(s, rules); s.renewed, s.matters = {}, False
    def begin_day(s, t):
        lost = lambda b, d: s.older(b.coins, s.age(t - 1, d), s.age(t, d)); into = {n: b.into for n, b in s.boxes.items()}
        s.matters |= any(lost(b, b.date) != lost(b, max(b.date, s.renewed.get(n, 0))) for n, b in s.boxes.items()); Worlds.begin_day(s, t)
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

def tell(seed, blocks=96, hurry=False, again=None):                # again: from block 48 on, go on with the luck of this number
    r = random.Random(seed); E = Story(Rules(**RULES)); E.START, E.WEEK, E.LONG = START, WEEK, LONG; story = []; seen = set(); home = []; fetched = []; hush = {}; gone_coins = {}
    for i in range(blocks):
        if i == 48 and again is not None: r.seed(again)
        if i == 24 and hurry and not EARLY <= seen: break        # these can only happen at the beginning, so don't go on without them
        does = []; first = E.places; newest = max(0, (E.clock - 1) // E.r.DAY)        # what comes onto the list with this block, yesterday's pay included, can't be spent in it (rule 2.2). And no message can name a day of which there is no block yet
        had = {n: (b.coins, b.date) for n, b in E.boxes.items()}
        for n in had:                                              # now and then, a world falls silent for a while, and nobody gives it anything
            if r.random() < .02 and hush.get(n, 0) < i: hush[n] = i + r.choice((12, 21, 25))
        def contents(E):
            t = E.today(); there = sorted(E.boxes); awake = [n for n in there if hush.get(n, 0) <= i]; free = awake[:]; came = []; gone = [n for n in range(1, E.opened + 1) if n not in E.boxes]; nobody = gone + [E.opened + 7]; fresh = []
            if t > newest and any(x > 9 and E.age(t - 1, d) > E.r.P and E.age(t, d) < 2 * E.r.P for x, d in had.values()): seen.add("a box runs out for more than one day in a row")
            def message(n, b):                                 # what a world may write
                day = min(newest, max(0, t - r.randint(0, 3 * E.r.P if r.random() < .35 else E.r.P))); old = t - 2 * E.r.P - 2
                if 0 < b.named <= old and r.random() < .7: day = old          # word from a world that had fallen silent, and that knows of nothing newer
                others = [m for m in awake if m != n]; h = max(0, b.height + r.randint(-1, 4)); given = {}
                for to in [0] + others + ([n + 50] if r.random() < .05 else []):
                    if r.random() < .5: given[to] = max(0, b.given.get(to, 0) + r.randint(-50, 3 * (b.coins + 5)))
                lists = sorted({r.randint(max(1, b.given.get(0, 0) - 60), given[0]) for _ in range(r.choice((0, 0, 1, 2)))} | {given[0]}) if given.get(0) else [0] if 0 in given else []
                return dict(height=h, day=day, given=given, lists=lists, knows={}, work=None if r.random() < .3 else b.work - r.choice((0, 0, r.randint(1, 99))) if b.work is not None and r.random() < .2 else 100 * i + r.randint(-150, 60))
            def write(those): return [dict(box=n, height=m["height"], day=m["day"], given=[[to, x] for to, x in sorted(m["given"].items())], lists=m["lists"], knows=[[k, x] for k, x in sorted(m["knows"].items())], work=m["work"]) for n, m in sorted(those.items())]
            def would(g):                                      # what a gift would bring, if it could be fetched now
                return next((E.r.left(g[2] * l[1] // (end - l[0]), E.age(t, l[2])) for (m, end), l in E.lots.items() if m == g[0] and l[0] <= g[1] and g[1] + g[2] <= end), 0)
            def wrong(kind=None):                                 # a payment that breaks one rule, and nothing else is wrong with it. It doesn't count
                good = [k for k in sorted(E.coins) if k < first and E.worth(k) > 40]; early = [k for k in sorted(E.coins) if k >= first]; spent = {k: E.r.left(v, E.age(t, d)) for k, (v, d) in gone_coins.items()}; spent = [(k, x) for k, x in spent.items() if x]; k = r.randrange(10) if kind is None else kind; k = r.choice((k, 4, 8)) if fresh else k; to = fresh or nobody; pay = dict(opens=[], gives=[], makes=[])
                if k == 0 and early: n = r.choice(early); pay.update(spends=n, makes=[[E.worth(n), "p"]]); why = "2.2: a coin that comes onto the list with this very block"
                elif k == 1 and spent: n, x = r.choice(spent[-9:]); pay.update(spends=n, makes=[[x, "p"]]); why = "2.2: a coin that has been spent before"
                elif k == 2 and any(map(would, came)): g = r.choice([g for g in came if would(g)]); pay.update(spends_gift=list(g), makes=[[would(g), "p"]]); why = "step 17: a gift whose message has come with this very block"
                elif k == 3 and any(map(would, fetched)): g = r.choice([g for g in fetched if would(g)]); pay.update(spends_gift=list(g), makes=[[would(g), "p"]]); why = "step 17: a gift that has been fetched before"
                elif k == 4 and good: n = r.choice(good); x = r.randint(1, 40); pay.update(spends=n, gives=[[r.choice(to), x]], makes=[[E.worth(n) - x, "p"]] if E.worth(n) > x else []); why = "step 15: a box that another payment of this block has opened" if fresh else "step 15: a box that isn't on the list"
                elif k == 5 and good: n = r.choice(good); pay.update(spends=n, makes=[[E.worth(n) + 1, "p"]]); why = "step 7: it makes more than it brings"
                elif k == 9 and good and t: n = r.choice(good); q = r.choice((t, t - E.r.P - 2)); x = r.randint(1, 40); pay.update(spends=n, opens=[[E.opened + 1, q]], gives=[[E.opened + 1, x]], makes=[[E.worth(n) - x, "p"]] if E.worth(n) > x else []); why = "4.4: a payment that names a day that isn't over" if q == t else "4.4: a payment that names a day too long ago"
                elif 5 < k < 9 and there + fresh:
                    n = r.choice(there or fresh); k = k if there else 8; those = {n: message(n, E.boxes[n])}; other = [m for m in free if m != n]
                    if other and r.random() < .5: m = r.choice(other); those[m] = message(m, E.boxes[m])
                    if n in E.heard: why = "step 16: a second message from the same world in this block"
                    elif k == 6: those[n]["day"] = t + r.randint(1, 2); why = "step 16: a day later than today"
                    elif k == 7: x = r.randint(2, 9999); those[n]["given"][0] = x; those[n]["lists"] = r.choice(([x, x], [x + 1, x])); why = "step 16: lines that don't grow"
                    else: those[r.choice(to)] = those.pop(n); why = "step 16: a box that has only been opened in this block" if fresh else "step 16: a box that isn't on the list"
                    if any(set(m["given"]) - {0} == {n} for n, m in those.items()): return
                    assert E.messages(those) is None, why; seen.add(why)
                    if len(those) > 1: seen.add("a wrong message that spoils another one with it")
                    does.append(dict(messages=write(those), void=why)); return
                else: return
                if pay["opens"] and pay["opens"][0][1] < 0: return
                seen.add(why); does.append(dict(payment=pay, void=why))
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
                    else: k = r.choice(mine); gone_coins[k] = E.coins[k][:2]; w = E.spend(k); pay["spends"] = k
                    left = w; new = None
                    if len(E.boxes) < 3 and left > 10 and r.random() < .5: q = max(0, t - r.randint(1, E.r.P + 1)); new = E.open(q); q + E.r.P + 1 == t and seen.add("a box that a payment opens on the last day on which it counts"); fresh.append(new); pay["opens"].append([new, q])
                    for n in ([new] if new else []) + awake:
                        if left > 10 and (r.random() < .5 or n == new): x = r.randint(1, left // 2); E.give(n, x); pay["gives"].append([n, x]); left -= x
                    if left: E.make(left, "p"); pay["makes"].append([left, "p"])
                    does.append(dict(payment=pay))
                    if new and r.random() < .7: wrong()
                if part == "messages":
                    those = {n: None for n in list(free) if r.random() < .22 * (1 if n % 3 else .3)}
                    if len(those) == 1 and len(free) > 1 and r.random() < .7: those[r.choice([n for n in free if n not in those])] = None
                    if not those: continue
                    for n in those:
                        free.remove(n); those[n] = message(n, E.boxes[n])
                    for n, m in those.items():
                        know = {k: (those[k]["height"] + (r.random() < .2) if k in those and r.random() < .7 else E.boxes[k].height + r.choice((-2, -1, 0, 0, 0, 0, 1))) for k in there if k != n and r.random() < .5}; know.update({k: r.randint(0, 9) for k in gone if r.random() < .3}); m["knows"] = {k: x for k, x in know.items() if x >= 0}
                    was = {n: (E.before[n], E.boxes[n].booked, E.age(t, E.boxes[n].date), dict(E.boxes[n].given)) for n in those}; mark = {n: (E.boxes[n].work, E.boxes[n].work_day) for n in those}; alone = [E.count({n: m}) is not None for n, m in those.items()]; ok = E.messages(those); assert ok is not None
                    does.append(dict(messages=write(those), sums_count=ok))
                    if not ok and all(E.boxes[k].height < x <= those[k]["height"] and not those[k]["given"] if k in those else k not in E.boxes or E.before[k][0] >= x for n, m in those.items() if m["given"] for k, x in m["knows"].items()): seen.add("sums that wait for those of a message that names none")
                    every = those; those = {n: m for n, m in every.items() if m["given"]}          # (one without sums is only a sign of life)
                    new = {n: {to: x - was[n][3].get(to, 0) for to, x in m["given"].items() if x > was[n][3].get(to, 0)} for n, m in those.items()}; paid = E.shared(new, {n: was[n][0][1] for n in those}); short = [n for n in those if paid[n][0] < paid[n][1]]
                    if ok and E.shared(new, {n: had[n][0] for n in those}) != paid: seen.add("a day begins with this block, and it matters what a box has lost or got that morning")
                    if ok and by_turns(new, {n: was[n][0][1] for n in those}) != paid: seen.add("two that fall short, and it matters that both are worked out at once")
                    lacks = lambda n, k, x: k in E.boxes and x > E.before.get(k, (-1,))[0] and k not in those          # what would be missing if any message in the same payment did
                    if not ok and not any(lacks(n, k, x) for n in short for k, x in those[n]["knows"].items()): seen.add("a message that builds on a newer block than the one of which the message beside it speaks")
                    lacking = {n for n in those for k, x in those[n]["knows"].items() if k in E.boxes and x > max(E.before[k][0], those[k]["height"] if k in those else -1)}
                    if ok and short and lacking - set(short): seen.add("one falls short, and something is missing only for another message beside it")
                    if not ok and not any(k in E.boxes and x > max(E.boxes[k].height, those[k]["height"] if k in those else -1) for n in short for k, x in those[n]["knows"].items()): seen.add("a message that builds on one that has come in with another payment of the same block")
                    if ok and any(k not in E.boxes for n in short for k in those[n]["knows"]): seen.add("a message that builds on a world whose box is gone, and doesn't wait for it")
                    for n, m in every.items():
                        b = E.boxes[n]; (height, coins), booked, age, base = was[n]
                        if not m["given"]: seen.add("a message that names no sums")
                        if b.booked > booked: seen.add("work is booked")
                        w, day = mark[n]
                        if m["work"] is not None and t < E.START: seen.add("work that is named too early, and doesn't count")
                        if w is not None and m["work"] == w and m["day"] > day: seen.add("the same work once more, on a later day")
                        if w is not None and m["work"] is not None and m["work"] < w and m["day"] > day: seen.add("less work than before, on a later day")
                        if w is not None and m["work"] is not None and m["work"] > w:
                            e = len(E.pay) - 1; low = min([E.rate(e, E.WEEK)] + [E.rate(k, E.LONG) for k in range(max(day + 1, E.LONG), e + 1)], key=lambda q: Fraction(*q)); less = lambda k: 0 < k and Fraction(*E.rate(k, E.LONG)) < Fraction(*low)
                            if any(less(k) for k in range(day + 1, E.LONG)): seen.add("fewer than LONG days would have been cheaper")
                            elif day >= E.LONG and less(day): seen.add("LONG days that ended too early would have been cheaper")
                        if age > E.r.P and coins: seen.add("a box that had begun to run out is heard from")
                        if E.age(t, b.date) > E.r.P and b.coins: seen.add("a message that is too old to keep the box whole")
                        if not m["given"]: continue
                        if not ok: seen.add("sums that have to wait"); continue
                        new = {to: x - base.get(to, 0) for to, x in m["given"].items() if x > base.get(to, 0)}; comes = sum(max(0, q["given"].get(n, 0) - was[k][3].get(n, 0)) for k, q in those.items())
                        if any(k in E.boxes and k not in those and E.before[k][0] < x for k, x in m["knows"].items()): seen.add("a message that builds on something that isn't here, and counts because the box can pay")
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
            if came and r.random() < .15: wrong(2)
            home.extend(came)
        boxes = set(E.boxes); lots = set(E.lots); swing = r.choice((1, 2, 5)) if i % 4 == 0 else swing; work = r.randint(10, 100) * swing; stale = int(r.random() < .15)
        E.block(stale=stale, finder="f", named=["a", "b"], contents=contents, work=work); assert E.check(), i
        if boxes - set(E.boxes): seen.add("a box leaves the list")
        if E.matters: seen.add("a box runs out although new coins have come into it")
        if lots - set(E.lots): seen.add("a lot leaves the list")
        story.append(dict(block=i, work=work, stale=stale, does=does, then=state(E)))
    return story, seen

WHAT = "A story with small numbers. Each block is found by the lock 'f' (the very first one, too, in this story), names one near miss each of the locks 'a' and 'b' (where 'stale' is 1, that of 'a' is the stale block), and holds the payments under 'does', in this order. 'messages' are those that come in one payment, and sums_count says whether their sums count. A payment with 'void' doesn't count at all, and says which rule it breaks. 'then' is the whole state after the block. spends_gift: [box, where it begins in that world's count, amount]. gives: [box, amount]. given: [receiver, sum]. lists: where the lists of gifts to our own ledger end. knows: [box, height]. lots: [box, from, to, what left the box for it, day, where the gifts begin that have been spent]. pay and done: up to the end of the last whole day."
NUMBERS = dict(CAP=RULES["cap"], BLOCK=1, DAY=4, P=3, HALF=24, END=48, FINDER=20, PRIZE=16, BACK=8, START=START, SHARE=16, WEEK=WEEK, LONG=LONG)
EVERYTHING = {"a gift from another world is spent", "a gift of which there was less in the box", "a gift that was fetched late", "sums that have to wait", "messages that need each other", "a message that builds on something that isn't here, and counts because the box can pay", "a box that can pay only because of what comes in with the same payment", "two that fall short in one payment", "a sum that is smaller than what has been booked", "something for a box that isn't there", "less in the box than was given", "straight from one world to another", "work is booked",
              "a box that had begun to run out is heard from", "a message that is too old to keep the box whole", "a box runs out although new coins have come into it", "a day begins with this block, and it matters what a box has lost or got that morning", "a box leaves the list", "a lot leaves the list", "a message with more than one new list",
              "a message that names no sums", "sums that wait for those of a message that names none",
              "a box runs out for more than one day in a row", "a message that builds on a world whose box is gone, and doesn't wait for it", "a message that builds on a newer block than the one of which the message beside it speaks", "a list that has been booked before, beside a new one", "one falls short, and something is missing only for another message beside it", "the same work once more, on a later day", "less work than before, on a later day", "two that fall short, and it matters that both are worked out at once", "fewer than LONG days would have been cheaper", "LONG days that ended too early would have been cheaper", "work that is named too early, and doesn't count", "a message that builds on one that has come in with another payment of the same block",
              "2.2: a coin that comes onto the list with this very block", "2.2: a coin that has been spent before", "4.4: a payment that names a day that isn't over", "4.4: a payment that names a day too long ago", "a box that a payment opens on the last day on which it counts", "step 7: it makes more than it brings", "step 15: a box that isn't on the list", "step 17: a gift whose message has come with this very block", "step 17: a gift that has been fetched before",
              "step 16: a box that isn't on the list", "step 15: a box that another payment of this block has opened", "step 16: a box that has only been opened in this block", "step 16: a day later than today", "step 16: lines that don't grow", "step 16: a second message from the same world in this block", "a wrong message that spoils another one with it"}
EARLY = {"work that is named too early, and doesn't count", "fewer than LONG days would have been cheaper"}
if __name__ == "__main__":
    if len(sys.argv) > 2: seed = int(sys.argv[1]); story, seen = tell(seed, again=int(sys.argv[2])); assert EVERYTHING <= seen, EVERYTHING - seen
    else:
        for seed in range(int(sys.argv[1]) if len(sys.argv) > 1 else 0, 10**7):          # (python3 story_worlds.py SEED begins the search there)
            story, seen = tell(seed, hurry=True)
            if EVERYTHING <= seen: break
    json.dump(dict(what=WHAT, rules=NUMBERS, story=story), open("numbers_worlds.json", "w"), separators=(",", ":"))
    print("seed %d, %d blocks: %s" % (seed, len(story), "; ".join(sorted(seen))))
