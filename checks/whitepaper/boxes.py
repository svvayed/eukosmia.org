"""Boxes for other worlds: what the *Eukosmia Specification* (draft 0.1, 1 January 2027) says about them, and section 9 of the whitepaper.

Python 3, no packages. Run it with:   python3 boxes.py                            (about a minute)
and to count the stars as well:       python3 boxes.py The10pcSample_v2.csv
(The catalog is not ours. It is "The 10 parsec sample" by Reyle and others, in the version of 2023, free at https://gruze.org/10pc/)

It was written from the rules (4.1, 4.5 and 9.2 to 9.4), and not from the programs that first gave the figures.
Coins that go to another world are crossed off here, and a box on the ledger that they left notes how many may still come back. The box ages like a coin,
but it holds no money: what runs out in it pays nobody, and the coins over there stay as good as before. Ledgers don't tell each other about single gifts, but how much they have ever given, in all.
Any payment into it and any message from its world start its time anew, but nothing keeps it awake for longer than two periods after the newest
block of ours that such a message has named. All times are in years, and all distances in light-years.
Written by Claude, a model made by Anthropic (December 2026). No person has checked it yet."""
import csv, heapq, math, random, sys

T = 2**60 / 1420405751.768 / 86400 / 365.25              # one period, 25.72 years

def left(idle):                                          # 4.1: what is left of a coin that has lain still for so long
    return 1.0 if idle <= T else max(0.0, 1 - (idle / T - 1)**2)

class Box:
    """One box. `till`: up to then it is awake. `named`: the newest block of ours that was named by a message from its world, or, before the first one, by the payment that opened the box."""
    second_limit = True                                  # switched off in point 2, to show what it is for
    def __init__(self, now, named): self.now, self.named, self.coins, self.till = now, named, 0.0, now; self.renew(now)
    def renew(self, now): self.till = max(self.till, min(now + T, self.named + 2 * T) if Box.second_limit else now + T)
    def age(self): return max(0.0, self.now - (self.till - T))
    def pass_time(self, now):                            # what has run out by now is struck off
        a = left(self.age()); self.now = now; b = left(self.age()); x = self.coins; self.coins = x * b / a if a else 0.0; return x - self.coins
    def put(self, now, amount): lost = self.pass_time(now); self.coins += amount; self.renew(now); return lost       # a gift, or one electron that somebody pays in to keep the box awake
    def message(self, now, names): lost = self.pass_time(now); self.named = max(self.named, names); self.renew(now); return lost      # 9.3: `names` is the newest block of ours that is known there
    def take(self, amount): y = min(amount, self.coins); self.coins -= y; return y

def how_long():
    print("\n1. How long does a box wait? (Rule 4.5, and Part 7, How far does one step reach?)")
    def what_is_left(D, pause, years=600):               # a world D light-years away sends word every `pause` years. The first message that knows of the box is here after 2 D
        b = Box(0, 0); b.put(0, 1.0)
        for day in range(1, int(2 * D) + 1): b.put(day, 0)                               # until then, somebody here renews it
        t = 2 * D
        while t < years: b.message(t, t - 2 * D); t += pause
        return b.coins
    print("   Light-years away | the longest pause between two messages, by the formula | what is left after 600 years with that pause | with one that is a year longer")
    for D in (4.25, 10, 12.86, 15, 20, 25, 25.7):
        pause = min(T, 2 * T - 2 * D); print("   %16s | %56.1f | %46.0f%% | %29.0f%%" % (D, pause, 100 * what_is_left(D, pause), 100 * what_is_left(D, pause + 1)))
    def a_year(D):                                       # a little farther away, and with a message every day: how much is lost in a year? (There is no cliff)
        b = Box(0, 0); b.put(0, 1.0); x = []
        for d in range(1, int(2 * D * 365.25)): b.put(d / 365.25, 0)
        for d in range(int(2 * D * 365.25), int((2 * D + 20) * 365.25)): b.message(d / 365.25, d / 365.25 - 2 * D); x.append(b.coins)
        return 100 * (1 - (x[-1] / x[-3653])**.1)
    print("   A little farther away, a box that hears from its world every day loses %s" % ", ".join("%.1f%% a year at %g light-years" % (a_year(D), D) for D in (26, 27, 28, 30)))
    b = [Box(0, 0) for _ in range(3)]
    for x, D in zip(b, (12.8, 15, 20)): x.put(0, 1.0); x.message(2 * D, 0)
    print("   A first gift, if nobody here renews the box: %.0f%% is left at 12.8 light-years, %.0f%% at 15, %.0f%% at 20, and nothing from %.0f on" % (*(100 * x.coins for x in b), T))

def one_evening():
    print("\n2. How long can somebody keep his coins awake with what he writes in one evening, if a small program hands it in as late as it counts? (Rules 4.4 and 9.3)")
    def messages(limit):                                 # he calls a ledger of his own a world. All of its messages name the block of that evening
        Box.second_limit = limit; b = Box(0, 0); b.put(0, 1.0); t = 0
        while t < 40 * T and b.coins == 1: t = b.till if b.till > t else t + 1; b.message(t, 0); b.pass_time(t + 1e-6)
        Box.second_limit = True; return t / T
    def many_worlds(n, named):                           # or n such ledgers, and each of them passes the coins on into the box of the next one. (By rule 9.2 all of those have to be open already. Here each is opened just in time, which is no worse for him)
        t = 0; b = Box(0, 0); b.put(0, 1.0)
        for k in range(n):
            while True:                                  # a payment of one electron, as often as it helps
                t = b.till; b.put(t, 0)
                if b.till == t: break
            if k < n - 1: b = Box(t, 0 if named else t); b.put(t, 1.0)
            b.pass_time(t + 1e-6)
            if b.coins < 1: break
        return t / T
    print("   a coin on the ledger itself: 2.0 periods (by a renewal that is signed today, and that somebody hands in a period later, see rule 4.4)")
    print("   a stack of messages from a world of his own: %.1f periods. Without the second limit: %s" % (messages(True), "no end" if messages(False) >= 39 else "?"))
    print("   a hundred worlds of his own, one after the other: %.1f periods. If a gift that goes on by itself could open a new box, and that went by the block in which it was opened: %.0f" % (many_worlds(100, True), many_worlds(100, False)))

def honest_worlds(histories=30, years=300, lose=.4):
    print("\n3. Does an honest world ever lose anything, even if many messages get lost? (Rules 9.2 to 9.4)")
    def play(seed):                                      # Earth and three worlds up to 24 light-years away. Once a month, each world gives, and writes how much it has ever given to each of the others
        r = random.Random(seed); P = [(0.0, 0.0, 0.0)]
        while len(P) < 4:
            p = tuple(r.uniform(-24, 24) for _ in range(3)); P += [p] if math.hypot(*p) <= 24 else []
        far = lambda a, b: int(12 * math.dist(P[a], P[b])) + 1; N = (1, 2, 3); box = {n: Box(0, 0) for n in N}; into = dict.fromkeys(N, 0); height = dict.fromkeys(N, -1); booked = {}; pool = {}; news = {}; post = {}; short = cut = 0
        W = {n: dict(have=0, into=0, out={}, took={}, knows={}, kept={}) for n in N}
        for t in range(12 * years):
            if r.random() < .2: n = r.choice(N); x = r.randint(1, 1000); box[n].put(t / 12, x); into[n] += x
            for bundle in post.pop((0, t), []): pool.update(bundle)
            for (n, h), (day, given, knows) in pool.items(): box[n].message(t / 12, day / 12)                    # each message is a sign of life
            again = True
            while again:                                 # and its gifts wait only if the box cannot pay for them and something is missing on which it builds
                again = False
                for (n, h), (day, given, knows) in sorted(pool.items(), key=lambda z: z[0][1]):
                    if h <= height[n]: del pool[n, h]; continue
                    new = {to: total - booked.get((n, to), 0) for to, total in sorted(given.items()) if total > booked.get((n, to), 0)}; there = box[n].coins; box[n].message(t / 12, day / 12); full = there + 1e-6 * sum(given.values()) >= sum(new.values())
                    if not full and any(height[m] < k for m, k in knows.items()): continue
                    height[n] = h; del pool[n, h]; again = True; short += not full
                    for to, x in new.items():
                        y = box[n].take(x if full else x * there / sum(new.values())); booked[n, to] = given[to]
                        if to: box[to].put(t / 12, y)
            for n in N:
                if height[n] < 0: box[n].put(t / 12, 0)  # until the first message comes, somebody here renews the box
                cut += box[n].pass_time(t / 12) > 0; w = W[n]
                for bundle in post.pop((n, t), []):
                    for (m, h), (day, given, knows) in sorted(bundle.items(), key=lambda z: z[0][1]):
                        if m != n:
                            w["kept"][m, h] = (day, given, knows)
                            if h > w["knows"].get(m, -1): w["have"] += given.get(n, 0) - w["took"].get(m, 0); w["took"][m] = given.get(n, 0); w["knows"][m] = h
                if t - far(0, n) not in news: continue
                here, seen = news[t - far(0, n)]; w["have"] += here[n] - w["into"]; w["into"] = here[n]            # all that had gone into the box by that block has arrived
                if w["have"] and r.random() < .3: to = r.choice([m for m in (0, 1, 2, 3) if m != n]); x = r.randint(1, w["have"]); w["have"] -= x; w["out"][to] = w["out"].get(to, 0) + x
                w["kept"] = {k: v for k, v in w["kept"].items() if k[1] > seen[k[0]]}; me = {(n, t): (t - far(0, n), dict(w["out"]), dict(w["knows"]))}
                for m in (0, 1, 2, 3):
                    if m != n and r.random() >= lose: post.setdefault((m, t + far(n, m)), []).append({**w["kept"], **me})      # and it sends along whatever it builds on, until it has seen that it is here
            news[t] = (dict(into), dict(height)); news.pop(t - 12 * 60, None)
        return short, cut, sum(booked.values())
    a = [play(s) for s in range(histories)]
    print("   %d histories of %d years, with three worlds up to 24 light-years away, and %.0f%% of all messages lost: %s, and a box held less than its world had given away %d times" % (histories, years, 100 * lose, "no box ever began to run out" if not sum(x[1] for x in a) else "SOME BOXES RAN OUT", sum(x[0] for x in a)))

def neighbors():
    print("\n4. From neighbor to neighbor: does the way home stay open behind a world that has died out? (Section 9, and Part 7, Farther out)\n   Earth keeps a box for B, and B one for C. Then B dies out. (The coins on C stay as good as before over there)")
    def after(EB, BC, EC, carries_on, notice=.1):        # B dies out on day 0. All that lies in its box here belongs to people behind it. C hears no more of B after BC years, and goes on with B's ledger from its copy a month later
        b = Box(-60, -60); b.put(-60, 1.0); first = None
        for month in range(-12 * 60 + 1, 12 * 300):
            t = month / 12
            if t - EB <= 0 and t - 2 * EB >= -60: b.message(t, t - 2 * EB)                               # what B wrote while it lived. (It is here EB years later)
            elif t - EB <= 0: b.put(t, 0)
            elif carries_on and t - EC >= BC + notice: b.message(t, t - 2 * EC)                          # what C writes in its place, with the newest block of ours that C knows
            else: b.pass_time(t)
            if first is None and t > 0 and b.coins < 1: first = t
        return 100 * b.coins, first
    for name, EB, BC, EC in (("in a line, 24 light-years from step to step", 24, 24, 48), ("in a line, 12.8 light-years from step to step", 12.8, 12.8, 25.6), ("20 light-years, and C is 24.5 from Earth", 20, 20, 24.5), ("16 light-years, and C is 19 from Earth", 16, 16, 19)):
        a, first = after(EB, BC, EC, False); c, _ = after(EB, BC, EC, True); print("   %s: without help, B's box begins to run out %.0f years later, and in the end %.0f%% of the coins behind it can still come home. If C carries B's ledger on, it is %.0f%%" % (name[0].upper() + name[1:], first, a, c))
    print("   So the way home stays open for all of them if the way from Earth to B, on to C and back is no longer than %.1f light-years. With steps of up to %.1f, that is always so" % (2 * T, T / 2))

def worlds_in_between(part=8, radius=112, maps=2):
    print("\n5. How many worlds lie between us and a far one, and how long does the way home last? (Section 9, and Part 7, Farther out)")
    density = 268 / (4 / 3 * math.pi * 32.6156**3) / part; between = []      # 268 star systems with a star or a white dwarf within 32.6 light-years, and one in eight of them inhabited
    for seed in range(maps):
        r = random.Random(seed); n = int(density * 4 / 3 * math.pi * radius**3); P = [(0.0, 0.0, 0.0)]
        while len(P) <= n:
            p = tuple(r.uniform(-radius, radius) for _ in range(3))
            if math.hypot(*p) <= radius: P.append(p)
        cell = {}
        for i, p in enumerate(P): cell.setdefault(tuple(int(c // T) for c in p), []).append(i)
        steps = {0: 0}; front = [0]
        while front:                                     # the fewest steps of up to one period of light
            new = []
            for i in front:
                a, b, c = (int(x // T) for x in P[i])
                for da in (-1, 0, 1):
                    for db in (-1, 0, 1):
                        for dc in (-1, 0, 1):
                            for j in cell.get((a + da, b + db, c + dc), ()):
                                if j not in steps and math.dist(P[i], P[j]) <= T: steps[j] = steps[i] + 1; new.append(j)
            front = new
        between += [steps[i] - 1 for i, p in enumerate(P) if 90 <= math.hypot(*p) <= 110 and i in steps]
    k = sum(between) / len(between); print("   one star system in %d inhabited: %.1f on average, over %d worlds between 90 and 110 light-years away" % (part, k, len(between)))
    for lasts in (1000, 10000): print("   if a world lasts %d years on average, and nobody carries on the ledger of one that has died out, such a way home closes with a chance of %.2f%% a year" % (lasts, 100 * (1 - math.exp(-k / lasts))))
    k = 100000 / T; print("   from the far side of our galaxy, 100,000 light-years away, it leads through %.0f ledgers at least. If one ledger in 10,000, 1,000 or 100 has failed, it is open in %s cases out of 100" % (k, ", ".join("%.0f" % (100 * (1 - 1 / n)**k) for n in (10000, 1000, 100))))

def too_many(histories=60):
    print("\n6. Can there ever be too many coins? (Section 9, and Part 7)")
    # One step is a 60th of a period. Earth and four worlds give each other coins. Now and then, Earth's miners let in nothing from one of them, for up to three periods. What is counted: all that people hold, on all five ledgers together
    N = 60
    def play(pays):
        days = over = 0; most = 0.0
        for seed in range(histories):
            r = random.Random(seed); W = [dict(D=r.randint(1, 55), box=Box(0, 0), held=0.0, given=[0.0], booked=0.0, shut=0, coming={}) for _ in range(4)]; made = 1000.0; home = made
            for step in range(1, 15 * N):
                now = step * T / N
                for w in W:
                    b, D = w["box"], w["D"]; w["held"] += w["coming"].pop(step, 0.0)                         # what left here D steps ago gets there
                    if w["held"] > 1 and r.random() < .05: x = r.uniform(0, w["held"]); w["held"] -= x      # and somebody over there gives something back
                    else: x = 0.0
                    w["given"].append(w["given"][-1] + x)                                                    # each message says how much that world has ever given
                    if w["shut"]: w["shut"] -= 1
                    elif r.random() < .004: w["shut"] = r.randint(1, 3 * N)
                    lost = b.pass_time(now)
                    if step <= 2 * D: b.put(now, 0)
                    elif not w["shut"]: b.message(now, (step - 2 * D) * T / N); y = b.take(w["given"][step - D] - w["booked"]); w["booked"] = w["given"][step - D]; home += y      # what the box cannot pay for never comes home
                    if home > 20 and r.random() < .03: x = r.uniform(1, 20); home -= x; b.put(now, x); w["coming"][step + D] = w["coming"].get(step + D, 0.0) + x
                    if pays: home += lost                                                                    # the other rule: what runs out in a box pays the miners here
                extra = home + sum(w["held"] for w in W) - made; days += 1; over += extra > 1e-6; most = max(most, extra)
        return 100 * over / days, 100 * most / made
    a, b = play(False), play(True); say = "%d histories of 386 years with four worlds whose messages are kept out now and then" % histories
    print("   %s: %s" % (say, "never" if not a[0] else "SOMETIMES, by %.1f%% at most" % a[1]))
    print("   If what runs out in a box paid the miners here, people would hold more coins than were made in %.0f%% of the time, by %.0f%% at most" % b)

def star_systems(catalog):
    print("\n7. How many star systems lie within one step? (Part 7, Farther out)")
    try: rows = [x for x in csv.DictReader(open(catalog, encoding="utf-8", errors="replace")) if x["OBJ_CAT"] != "Planet"]
    except FileNotFoundError: print("   (%s is not here. The catalog is free at https://gruze.org/10pc/)" % catalog); return
    systems = {}
    for x in rows:
        try: parallax = float(x["PARALLAX"])
        except ValueError: continue
        error = float(x["PARALLAX_ERROR"] or 99); s = systems.setdefault(x["NB_SYS"], [1e9, 0.0, set()]); s[2].add(x["OBJ_CAT"])
        if error < s[0]: s[0], s[1] = error, 1000 / parallax * 3.261563777           # the best measurement in each system counts
    near = [s for s in systems.values() if s[1] <= T]; stars = [s for s in near if s[2] - {"BD", "BD?"}]; brown = [s for s in near if not s[2] - {"BD", "BD?"} and "BD" in s[2]]
    print("   within %.1f light-years: %d systems with a star or a white dwarf, and %d more that are only brown dwarfs" % (T, len(stars), len(brown)))

if __name__ == "__main__":
    print("One period is %.2f years" % T)
    how_long(); one_evening(); honest_worlds(); neighbors(); worlds_in_between(); too_many()
    if len(sys.argv) > 1: star_systems(sys.argv[1])
