"""Makes `numbers_worlds.json`: a story with small numbers in which everything happens that steps 11 to 22 in Part 3 of the Eukosmia Specification speak of, with the whole state after each block. Whoever writes a program from the text can hold it against this.
Written by Claude, a model made by Anthropic (28 and 29 December 2026). No person has checked it yet."""
import json, random, sys
from worlds_ref import *
RULES = dict(cap=1_000_000, tick_block=1, day=4, period=12, half=24, end=48); START, WEEK, LONG = 3, 2, 3

def state(E):
    return dict(clock=E.clock, coins={str(k): list(c) for k, c in sorted(E.coins.items())}, idle={str(d): x for d, x in sorted(E.idle.items()) if x}, dust=E.dust, prizes=E.prizes, wages=E.wages, expired=E.expired,
                boxes={str(n): dict(date=b.date, named=b.named, coins=b.coins, into=b.into, given={str(m): x for m, x in sorted(b.given.items())}, height=b.height, work=b.work, work_day=b.work_day, booked=b.booked, least=b.least, room=b.room) for n, b in sorted(E.boxes.items())},
                lots=[[n, l[0], end, l[1], l[2], sorted(l[3])] for (n, end), l in sorted(E.lots.items())], pay=E.pay[-1], done=E.done[-1])

def tell(seed, blocks=96):
    r = random.Random(seed); E = Worlds(Rules(**RULES)); E.START, E.WEEK, E.LONG = START, WEEK, LONG; story = []; seen = set(); home = []
    for i in range(blocks):
        does = []
        def contents(E):
            t = E.today(); there = sorted(E.boxes); free = there[:]; first = E.places; came = []
            for part in r.sample(("payment", "messages", "messages"), 3):
                mine = [k for k, c in sorted(E.coins.items()) if k < first and E.worth(k) > 40]; ready = [g for g in home if E.worth_home(*g)]
                if part == "payment" and (mine or ready) and r.random() < .6:      # a coin or a gift from another world goes, some of it into a box or two, the rest comes back
                    pay = dict(opens=[], gives=[], makes=[])
                    if ready and r.random() < .5 or not mine:
                        g = r.choice(ready); home.remove(g); v, w, l = E.worth_home(*g); w = E.spend_home(*g); pay["spends_gift"] = list(g); seen.add("a gift from another world is spent")
                        if v < g[2]: seen.add("a gift of which there was less in the box")
                        if w < v: seen.add("a gift that was fetched late")
                    else: k = r.choice(mine); w = E.spend(k); pay["spends"] = k
                    left = w; new = None
                    if len(E.boxes) < 3 and left > 10 and r.random() < .5: q = max(0, t - r.randint(1, E.r.P)); new = E.open(q); pay["opens"].append([new, q])
                    for n in there + ([new] if new else []):
                        if left > 10 and (r.random() < .5 or n == new): x = r.randint(1, left // 2); E.give(n, x); pay["gives"].append([n, x]); left -= x
                    if left: E.make(left, "p"); pay["makes"].append([left, "p"])
                    does.append(dict(payment=pay))
                if part == "messages":
                    those = {n: None for n in list(free) if r.random() < .22 * (1 if n % 3 else .3)}
                    if len(those) == 1 and len(free) > 1 and r.random() < .5: those[r.choice([n for n in free if n not in those])] = None
                    if not those: continue
                    for n in those:
                        free.remove(n); b = E.boxes[n]; day = max(0, t - r.randint(0, 3 * E.r.P if r.random() < .35 else E.r.P)); others = [m for m in there if m != n]; h = max(0, b.height + r.randint(-1, 4)); given = {}
                        for to in [0] + others + ([n + 50] if r.random() < .05 else []):
                            if r.random() < .5: given[to] = max(0, b.given.get(to, 0) + r.randint(-50, 3 * (b.coins + 5)))
                        lists = sorted({r.randint(max(1, b.given.get(0, 0) - 60), given[0]) for _ in range(r.choice((0, 0, 1, 2)))} | {given[0]}) if given.get(0) else [0] if 0 in given else []
                        those[n] = dict(height=h, day=day, given=given, lists=lists, work=None if r.random() < .3 else 100 * i + r.randint(-150, 60))
                    for n, m in those.items():
                        know = {k: (those[k]["height"] if k in those and r.random() < .7 else E.boxes[k].height + r.choice((-2, -1, 0, 0, 0, 0, 1))) for k in there if k != n and r.random() < .5}; m["knows"] = {k: x for k, x in know.items() if x >= 0}
                    was = {n: (E.before[n], E.boxes[n].booked, E.age(t, E.boxes[n].date), dict(E.boxes[n].given)) for n in those}; alone = [E.count({n: m}) is not None for n, m in those.items()]; ok = E.messages(those); assert ok is not None
                    does.append(dict(messages=[dict(box=n, height=m["height"], day=m["day"], given=[[to, x] for to, x in sorted(m["given"].items())], lists=m["lists"], knows=[[k, x] for k, x in sorted(m["knows"].items())], work=m["work"]) for n, m in sorted(those.items())], sums_count=ok))
                    if not ok and all(E.boxes[k].height < x <= those[k]["height"] and not those[k]["given"] if k in those else E.before[k][0] >= x for n, m in those.items() if m["given"] for k, x in m["knows"].items()): seen.add("sums that wait for those of a message that names none")
                    for n, m in those.items():
                        b = E.boxes[n]; (height, coins), booked, age, base = was[n]
                        if not m["given"]: seen.add("a message that names no sums")
                        if b.booked > booked: seen.add("work is booked")
                        if age > E.r.P and coins: seen.add("a box that had begun to decay is heard from")
                        if E.age(t, b.date) > E.r.P and b.coins: seen.add("a message that is too old to keep the box awake")
                        if not ok: seen.add("sums that have to wait"); continue
                        new = {to: x - base.get(to, 0) for to, x in m["given"].items() if x > base.get(to, 0)}; comes = sum(max(0, q["given"].get(n, 0) - was[k][3].get(n, 0)) for k, q in those.items())
                        if any(E.before[k][0] < x and k in E.boxes and k not in those for k, x in m["knows"].items()): seen.add("a message that builds on something that isn't here, and counts because the box can pay")
                        if any(x < base.get(to, 0) for to, x in m["given"].items()): seen.add("a sum that is smaller than what has been booked")
                        if any(to > 40 for to in new): seen.add("something for a box that isn't there")
                        if sum(new.values()) > coins + comes: seen.add("less in the box than was given")
                        if comes and coins < sum(new.values()) <= coins + comes: seen.add("a box that can pay only because of what comes in with the same payment")
                        if any(to in E.boxes for to in new): seen.add("straight from one world to another")
                        if 0 in new:
                            a = base.get(0, 0); ends = [e for e in m["lists"] if e > a]
                            if len(ends) > 1: seen.add("a message with more than one new list")
                            for end in ends:
                                while a < end: v = r.randint(1, end - a); came.append((n, a, v)); a += v
                    if ok and len(those) > 1 and not any(alone): seen.add("messages that need each other")
                    if ok and len(those) > 1:
                        paid = E.shared({n: {to: x - was[n][3].get(to, 0) for to, x in m["given"].items() if x > was[n][3].get(to, 0)} for n, m in those.items()}, {n: was[n][0][1] for n in those})
                        if sum(a < b for a, b in paid.values()) > 1: seen.add("two that fall short in one payment")
            home.extend(came)
        boxes = set(E.boxes); lots = set(E.lots); work = r.randint(50, 100); stale = int(r.random() < .15)
        E.block(stale=stale, finder="f", named=["a", "b"], contents=contents, work=work); assert E.check(), i
        if boxes - set(E.boxes): seen.add("a box leaves the list")
        if lots - set(E.lots): seen.add("a lot leaves the list")
        story.append(dict(block=i, work=work, stale=stale, does=does, then=state(E)))
    return story, seen

WHAT = "A story with small numbers. Each block is found by the lock 'f' (the very first one, too, in this story), names one near miss each of the locks 'a' and 'b', and holds the payments under 'does', in this order. 'messages' are those that come in one payment, and sums_count says whether their sums count. 'then' is the whole state after the block. spends_gift: [box, where it begins in that world's count, amount]. gives: [box, amount]. given: [receiver, sum]. lists: where the lists of gifts to our own ledger end. knows: [box, height]. lots: [box, from, to, what left the box for it, day, where the gifts begin that have been spent]. pay and done: up to the end of the last whole day."
NUMBERS = dict(CAP=RULES["cap"], BLOCK=1, DAY=4, P=3, HALF=24, END=48, FINDER=20, PRIZE=16, BACK=8, START=START, SHARE=16, WEEK=WEEK, LONG=LONG)
EVERYTHING = {"a gift from another world is spent", "a gift of which there was less in the box", "a gift that was fetched late", "sums that have to wait", "messages that need each other", "a message that builds on something that isn't here, and counts because the box can pay", "a box that can pay only because of what comes in with the same payment", "two that fall short in one payment", "a sum that is smaller than what has been booked", "something for a box that isn't there", "less in the box than was given", "straight from one world to another", "work is booked",
              "a box that had begun to decay is heard from", "a message that is too old to keep the box awake", "a box leaves the list", "a lot leaves the list", "a message with more than one new list", "a message that names no sums", "sums that wait for those of a message that names none"}
if __name__ == "__main__":
    for seed in range(20000):
        story, seen = tell(seed)
        if EVERYTHING <= seen: break
    else: raise SystemExit("no such story")
    json.dump(dict(what=WHAT, rules=NUMBERS, story=story), open("numbers_worlds.json", "w"), separators=(",", ":"))
    print("seed %d, %d blocks: %s" % (seed, len(story), "; ".join(sorted(seen))))
