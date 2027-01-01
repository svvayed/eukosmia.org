"""The simulations behind "Eukosmia: An Interstellar Currency for Self-Sovereign Superintelligence" (draft 0.1, 1 January 2027): the statements
that the paper takes from them, and a second look at what it says of the miners' pay. (What a pot does for a small world is in new_coins.py.)

Plain Python 3, no packages.
    python3 simulation_checks.py             runs all six parts, one after the other, in some two minutes
    python3 simulation_checks.py rivals      runs one of them: pay, rivals, wait, worlds, sizes or lines
Each part says what it shows, what it assumes and what it leaves out. The paper's other figures are worked out in
whitepaper_calculations.py. Free for anyone to use, copy and change.
Written by Claude, a model made by Anthropic (December 2026). No person has checked it yet."""
import heapq, math, random, sys, time
from collections import Counter, deque

rows = []
def show(section, says, value): rows.append((section, says, value))
def pct(x, digits=1): return "%.*f%%" % (digits, 100 * x)
YEAR  = 365.25 * 86400                       # seconds
TICK  = 1 / 1420405751.768                   # one beat of hydrogen's radio wave, in seconds
T     = 2**60 * TICK / YEAR                  # one period, 25.72 years: how long a coin may lie still, and how long it then takes to decay
PACE  = 11                                   # THE CURVE behind the paper's numbers (it is not decided yet): each day brings so many times as much as if the coins still to come were spread evenly over the days that are left ...
END   = 2**64 * TICK / YEAR                  # ... and after 412 years, the last one is out
out   = lambda t: 1 - (1 - min(t, END) / END)**PACE      # the part of all the coins that is out after t years
BLOCK = 2**33 * TICK                         # 6.05 seconds between blocks on Earth


# ======================================================================================================== 1. pay
def miners_pay(loss=0.001326, quiet=0, start=1000, pot=False, fees=0.000028, years=10000, steps=128, day=0.0, spread=0.0):
    """WHAT DO THE MINERS EARN WHEN LOST COINS PAY THEM?
    It shows what all miners together earn in a year, as a share of the coins in use, in steps of a fifth of a year.
    All the coins there will ever be = 1. After t years, out(t) of them are out. Each year owners lose the share `loss` of what they hold. A lost coin
    lies still for T years, then decays over T more (by the square of the time), and what decays goes to the miners at once. Fees belong to nobody, so
    they count as lost, too. quiet: for so many years, from year `start` on, nobody loses a coin. pot: what decays goes into a pot that pays out an
    eighth of what it holds in T years. day: on one day in year `start`, this share of the coins in use gets lost at once. They had all last moved on that very day or,
    if `spread` is given, at some time in so many years before it.
    Assumes: every coin was used just before it got lost, so its clock starts on that day. (That makes gaps as deep as they can be.)
    Leaves out: prices, and the prizes on the hash function."""
    dt = T / steps; lost, use, full = [], 0.0, 0.0; pays = []
    a = b = 0.0                              # over the lost coins that are decaying now: their sum, and the sum of coins times the step in which they got lost
    for i in range(int(years / dt)):
        t = i * dt
        if i >= steps:     a += lost[i - steps];     b += lost[i - steps] * (i - steps)
        if i >= 2 * steps: a -= lost[i - 2 * steps]; b -= lost[i - 2 * steps] * (i - 2 * steps)
        decayed = ((2 * (i - steps) + 1) * a - 2 * b) / steps**2
        if pot: full += decayed; decayed = full / (8 * steps); full -= decayed
        new = out(t + dt) - out(t); use += new + decayed
        gone = 0.0 if start <= t < start + quiet else use * loss * dt; f = use * fees * dt
        use -= gone + f; lost.append(gone + f); pays.append((t + dt, (new + decayed) / dt / use))
        if day and t < start <= t + dt:
            back = max(1, round(spread / dt)); use *= 1 - day
            for j in range(back): lost[i - j] += use / (1 - day) * day / back
    return pays

def part_pay():
    p, q = miners_pay(), miners_pay(pot=True); at = lambda x, year: next(v for t, v in x if t >= year); low = lambda x: min(v for t, v in x if t > 30)
    show("Section 6", "in the long run the miners earn what gets lost (0.13% of the coins in use a year, and the fees), and on the way there their pay never falls below that", "%s in year 10, %s in year 50, %s in year 200, %s in year 10,000, and never less" % (pct(at(p, 10)), pct(at(p, 50), 2), pct(at(p, 200), 3), pct(low(p), 3)))
    show("Specification, Part 7", "a pot is one rule more, and the miners would earn less in the first thousand years", "without one, %.2f times as much in year 100, %.2f in year 200, %.2f in year 1000" % tuple(at(p, y) / at(q, y) for y in (100, 200, 1000)))
    dip = lambda x, g, **k: min(v / w for (t, v), (_, w) in zip(miners_pay(quiet=g, years=1100, **k), x) if t > 1000)
    show("Specification, Part 7", "if nobody lost a coin for ten years, the pay would sink to two fifths of the usual for a while, and a pot would hold it almost steady",
         "to %.2f of the usual, %.2f with a pot. After 25 such years, to %.2f and %.2f" % (dip(p, 10), dip(q, 10, pot=True), dip(p, 25), dip(q, 25, pot=True)))
    fine = dict(years=1060, steps=1024); usual = at(miners_pay(**fine), 1050)
    def fall(**k): x = [v / usual for t, v in miners_pay(day=0.1, **fine, **k) if t > 1000]; return [max(x)] + [min(b / a for a, b in zip(x, x[n:])) for n in (3, 40)]      # its highest, and the steepest fall within a month and within a year
    a, b = fall(), fall(spread=T / 2)
    show("Specification, Part 7", "if a tenth of all the coins got lost on one day, and all of them had last moved on one day, the pay would climb for a generation, and then fall to about a seventh overnight. But our wallet renews coins on random days, which spreads that fall over 13 years",
         "it climbs to %.1f times the usual, and then falls to %.0f%% of that within a month. If the wallet had renewed them, it climbs to %.1f times, and comes down over 13 years, in no month to less than %.0f%% of what it was" % (a[0], 100 * a[1], b[0], 100 * b[1]))


# ======================================================================================================== 2. rivals
def network(rnd, miners=300):
    """An invented network: 300 miners of very different size, none much above 5%, each at a random distance from the middle. News from one to another
    takes the average of their two distances. The typical miner hears of a block after a quarter of a second."""
    size = [rnd.paretovariate(1.3) - 0.8 for _ in range(miners)]; s = sum(size)
    size = [min(x / s, 0.05) for x in size]; s = sum(size); size = [x / s for x in size]
    far = [math.exp(0.6 * rnd.gauss(0, 1)) for _ in range(miners)]; mean = sum(a * b for a, b in zip(size, far))
    typical = middle([(mean + f) / 2 for f in far], size); far = [f * 0.25 / typical for f in far]
    slow = [math.exp(0.8 * rnd.gauss(0, 1)) for _ in range(miners)]; m = middle(slow, size)      # how long each takes to fetch and check a block, next to the typical miner
    return size, far, [x / m for x in slow]

def middle(values, weights):                 # the weighted median
    total = sum(weights); run = 0.0
    for v, w in sorted(zip(values, weights)):
        run += w
        if run >= total / 2: return v

def race(seed, contents, blocks=60000, power=1.0):
    """HOW OFTEN DO TWO BLOCKS MEET?
    It shows how many blocks have another one beside them for a moment, and how many end up dropped, because only one of the two can stay.
    Blocks are found at random moments, six seconds apart on average. Everybody is honest and works on the longest chain that it knows, and on the one it
    knew first if two are equally long. `contents`: how long the typical miner takes to fetch and check a block, as a share of the time between blocks. (Our
    rule aims at a twentieth, for a block whose payments nobody has seen before. Most payments make the rounds before the block does, and then it's less.) `power`: the part
    of the hash power that takes part.
    Assumes: the network above, which is invented. Leaves out: blocks of different size."""
    rnd = random.Random(seed); size, far, slow = network(rnd); n = len(size); cum = []; run = 0.0
    for s in size: run += s; cum.append(run)
    when, who, parent, height = [0.0], [0], [-1], [0]; t = 0.0; met = [False]
    for b in range(1, blocks):
        t += rnd.expovariate(power / BLOCK); j = rnd.choices(range(n), cum_weights=cum)[0]; best = 0; since = -1.0
        for q in range(max(0, b - 25), b):   # which of the newest blocks does this miner know, and which is the one to build on?
            known = when[q] if who[q] == j else when[q] + (far[who[q]] + far[j]) / 2 + contents * BLOCK * slow[j]
            if known <= t and (since < 0 or height[q] > height[best] or (height[q] == height[best] and known < since)): best, since = q, known
        when.append(t); who.append(j); parent.append(best); height.append(height[best] + 1); met.append(False)
        for q in range(max(0, b - 25), b):
            if height[q] == height[b]: met[q] = met[b] = True
    b = max(range(blocks), key=lambda q: height[q]); stays = 0
    while b >= 0: stays += 1; b = parent[b]
    return sum(met) / blocks, 1 - stays / blocks

def part_rivals(networks=8):
    def mean(contents): r = [race(seed, contents) for seed in range(networks)]; met, stale = (sum(x[k] for x in r) / networks for k in (0, 1)); return pct(stale), 1 / stale, pct(met)
    show("Section 7", "about one block in twenty-five goes stale while blocks are nearly empty", "%s, or one in %.0f. (%s have another beside them for a moment)" % mean(0.0))
    show("Section 7", "at most one in six goes stale once blocks are as full as the rules aim at", "%s, or one in %.0f, if nobody has seen their payments before (%s have another beside them for a moment)" % mean(0.05)
         + ", and %s, or one in %.0f, if nine in ten have made the rounds already" % mean(0.005)[:2])


# ======================================================================================================== 3. wait
def surplus(b, V, z, paid=1, more=0.01, head=50, tail=160, below=45, above=70):
    """HOW LONG IS IT WORTH WAITING FOR A SMALL PAYMENT?
    It shows after how many blocks it no longer pays to try and take back a payment, for somebody who has less than half of the hash power.
    Somebody with the share `b` pays, and mines a second record without the payment. The recipient hands over the goods once `z` blocks are on top. The sum
    is worth `V` blocks' pay. The payer plays as well as anybody could: it gives up whenever that's best, and may try again as often as it likes. Every
    block that it looks for costs what honest mining would have earned. If it wins, its blocks are paid like any others, and if it loses, only the
    first `paid` of them. (One, because near misses that it found while it was still working on the public chain count as usual.) Returns what one try earns beyond honest mining and `more` (1%) on top. The payment is safe once that's not above nothing.
    (The last four numbers say how far the program looks ahead. Larger ones change nothing.)
    Assumes: a stale block counts when the difficulty is set, so every block that anybody finds moves the schedule on by one step. (The others lose some of their blocks in races against
    each other, and he loses none against himself. So `b` is his share of the blocks that count, which is a little more than his share of the hash power.)
    Leaves out: somebody who rents more than half of the hash power. Against that no wait of minutes helps, as the paper says."""
    cost = b * (1 + more); a = 1 - b; no = -1e300
    back = [min(n, paid) for n in range(2 * (z + head + tail + above) + 10)]
    after = []                               # the value of having n blocks when the payment gets in, k others before it
    for before in range(head + 1):
        top = z + tail; k = before + top; low = max(0, k - below)
        nxt = {n: (V + n if n > k else back[n]) for n in range(low, k + above + 2)}
        for c in range(top - 1, -1, -1):
            k = before + c; low = max(0, k - below); high = k + above; cur = {}
            ahead = V + high + 1 if c >= z else nxt.get(high + 1, V + high + 1)
            for n in range(high, low - 1, -1):
                best = V + n if (c >= z and n > k) else back[n]
                go = b * ahead + a * nxt.get(n, back[n]) - cost
                if go > best: best = go
                cur[n] = ahead = best
            cur[high + 1] = V + high + 1 if c >= z else cur[high]
            nxt = cur
        after.append([nxt.get(n, back[n]) for n in range(head + 1)])
    val = [[0.0] * (head + 2) for _ in range(head + 2)]
    for k in range(head, -1, -1):
        for n in range(head, -1, -1):
            best = max(back[n], n if n > k else no, after[k][n])
            if k < head and n < head: best = max(best, b * val[k][n + 1] + a * val[k + 1][n] - cost)
            val[k][n] = best
    return b * val[0][1] + a * val[1][0] - cost

def part_wait(share=0.40):
    lost = sum(race(seed, 0.005, power=1 - share)[1] for seed in range(8)) / 8; counts = share / (share + (1 - share) * (1 - lost))      # nine in ten payments have made the rounds before their block does
    def blocks(sum_of_money):                # its worth in blocks' pay, if miners earn 0.13% of the money in use a year
        V = sum_of_money / (0.0013 * BLOCK / YEAR); lo, hi = 0, 240
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if surplus(counts, V, mid) > 1e-9: lo = mid
            else: hi = mid
        return hi
    a, b = blocks(1e-6), blocks(1e-5)
    show("Specification, Part 7", "after some 140 blocks it hardly pays to reverse a payment of a millionth of the money in use, for somebody with 40% of the hash power, and ten times as much takes some 60 more",
         "after %d blocks, or %.0f minutes at the usual pace, and %d more" % (a, a * BLOCK / 60, b - a))
    show("Specification, Part 7", "a tenth of that takes 60 blocks fewer, and a thousandth of it only 14 in all",
         "%d fewer, and %d in all" % (a - blocks(1e-7), blocks(1e-9)))
    COINS, DOLLARS, PAID = 20.05e6, 49000, 3.14              # Bitcoin at the end of December 2026: its coins, the price of one, and what a block brings its finder, in coins (mempool.space)
    def bitcoin(dollars):                    # the same question for Bitcoin, where a block that loses its race brings nothing
        lo, hi = 0, 240
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if surplus(share, dollars / (PAID * DOLLARS), mid, 0) > 1e-9: lo = mid
            else: hi = mid
        return hi
    show("Appendix B, Table B3", "a cent, $10, $1,000, $100,000 and $1 million are safe after 1, 2, 14, 79 and 137 blocks with ours, if all our coins are worth as much as Bitcoin's, and after 1, 1, 1, 2 and 7 with Bitcoin",
         ", ".join("%d" % blocks(x / (COINS * DOLLARS)) for x in (0.01, 10, 1e3, 1e5, 1e6)) + "; " + ", ".join("%d" % bitcoin(x) for x in (0.01, 10, 1e3, 1e5, 1e6)))


# ======================================================================================================== 4. worlds
def two_worlds(interval, share, blocks=100000, seed=1):
    """WHAT IF TWO WORLDS KEEP ONE LEDGER TOGETHER?
    It shows how long ago a payment has to have been sent until fewer than one in a thousand still gets dropped by accident. Nobody cheats.
    Miners on two worlds, one crossing of the light apart, find blocks at random moments, `interval` crossings apart on average. The second world has the
    share `share` of the hash power. Each hears of the other's blocks one crossing late, works on the longest chain that it knows, and stays with its own
    if two are equally long. When a longer chain arrives, a world gives up its newest blocks, and the payments that had come in with them have to wait
    again. Time counts in crossings. Returns the wait on each world, and what the second one's miners win for each block that their work deserves."""
    rnd = random.Random(seed); parent, height, finder = [-1], [0], [0]; t = 0.0
    chain = ([(0, 0.0)], [(0, 0.0)])         # for each world: the blocks on its chain, and when it took them up
    given_up, on_the_way = ([], []), deque()
    def take(world, block, now):
        own = chain[world]; new = []
        while height[block] >= len(own) or own[height[block]][0] != block: new.append(block); block = parent[block]
        for h in range(height[block] + 1, len(own)): given_up[world].append((own[h - 1][1], own[h][1], now))      # payments sent between the first two moments were in it, and are dropped now
        del own[height[block] + 1:]; own.extend((b, now) for b in reversed(new))
    for b in range(1, blocks + 1):
        t += rnd.expovariate(1 / interval)
        while on_the_way and on_the_way[0][0] <= t:
            now, block, world = on_the_way.popleft()
            if height[block] > len(chain[world]) - 1: take(world, block, now)
        w = int(rnd.random() < share); tip = chain[w][-1][0]
        parent.append(tip); height.append(height[tip] + 1); finder.append(w); chain[w].append((b, t)); on_the_way.append((t + 1.0, b, 1 - w))
    waits = []
    for world in (0, 1):
        low, high = 0.0, 500.0
        for _ in range(40):                  # look for the wait after which one payment in a thousand is still dropped
            wait = (low + high) / 2; late = sum(max(min(b, c - wait) - a, 0.0) for a, b, c in given_up[world])
            low, high = (wait, high) if late > t / 1000 else (low, wait)
        waits.append(high)
    return waits[0], waits[1], sum(finder[b] for b, _ in chain[0]) / len(chain[0]) / share

def part_worlds():
    def mean(*x): r = [two_worlds(*x, seed=s) for s in (1, 2, 3)]; return [sum(y[k] for y in r) / 3 for k in range(3)]
    a = [(i, mean(i, 0.5)) for i in (0.5, 1, 2)]; b = mean(1, 0.1)
    show("Appendix B, on section 9", "if two worlds that mine equally share a chain, a payment takes about ten crossings of the light",
         ", ".join("%.0f with a block every %g crossings" % ((x[0] + x[1]) / 2, i) for i, x in a) + ". If one world has nine tenths of the hash power: %.0f there and %.0f on the other, whose miners win %.2f of what their work deserves" % tuple(b))


# ======================================================================================================== 5. sizes
def sizes(seed, cheats=0.0, say="late"):
    """HOW FAR CAN CHEATS PUSH THE SIZE OF BLOCKS?
    Every near miss names the largest block that its finder could have fetched, checked and passed on in a twentieth of the time between blocks, without having seen any of its
    payments before, and nobody can check that. Once a day, the size grows a little if three quarters of the answers name more, and shrinks a little if more than half name less.
    So growing blocks stop where a quarter of the mining cannot keep up, and too large ones shrink until half of it can.
    It returns both sizes, next to the first one without cheats. Cheats always say "early" (any size would have come in time) or always "late" (none would).
    Assumes: the network of part 2, which is invented, and that all cheats do the same. Leaves out: how full blocks are, good and bad days, and that lines get faster."""
    rnd = random.Random(seed); size, far, slow = network(rnd); order = list(range(len(size))); rnd.shuffle(order); cheat = [False] * len(size); got = 0.0
    for j in order:                          # cheats are picked at random, and then made to hold exactly their share
        if got + size[j] <= cheats: cheat[j] = True; got += size[j]
    whole = sorted((1 / s, x) for s, x in zip(slow, size))
    if got: size = [x * cheats / got if c else x * (1 - cheats) / (1 - got) for x, c in zip(size, cheat)]
    says = sorted(((1e9 if say == "early" else 1e-9) if c else 1 / s, x) for s, x, c in zip(slow, size, cheat))
    def reach(answers, part):                # the largest size for which less than `part` of the mining names less
        run = 0.0
        for a, x in answers:
            run += x
            if run > part + 1e-12: return a
        return answers[-1][0]
    honest = reach(whole, 0.25); return reach(says, 0.25) / honest, reach(says, 0.5) / honest

def part_sizes(networks=101):
    def typical(k, *x): r = sorted(sizes(s, *x)[k] for s in range(networks)); return r[networks // 2], r[networks // 20], r[-1 - networks // 20]
    words = lambda x: "%.2f (%.2f to %.2f on nine networks in ten)" % x
    show("Appendix B, on section 7", "miners with a tenth of the hash power could make blocks about a fifth smaller by lying, or 5% larger",
         "growing blocks stop at %s of the honest size if they always say late, and at %s if early" % (words(typical(0, 0.10, "late")), words(typical(0, 0.10, "early"))))
    show("Rule 7.5 of the Specification", "with more than a quarter of the hash power, cheats could keep blocks from growing, and with more than half push them down to their first size",
         "with 26%% that always say late, blocks do not grow: %s. Blocks of the honest size then stay as they are, with 40%% they shrink to %s of it, and with 51%% there is no end to it: %s"
         % (typical(0, 0.26, "late")[2] < 1e-6, words(tuple(min(1, x) for x in typical(1, 0.40, "late"))), typical(1, 0.51, "late")[2] < 1e-6))
    show("Rule 7.5 of the Specification", "blocks stay about 60% as large as if a simple majority decided", "they stop growing at %s of the size to which half of the miners could still follow" % "%.2f (%.2f to %.2f on nine networks in ten)" % tuple(1 / typical(1)[k] for k in (0, 2, 1)))


# ======================================================================================================== 6. lines
PAYMENT, CHECK, LOAD = 8200, 0.130, 0.65     # bytes in a payment, its signature included; seconds in which one core checks a megabyte of payments (about a thousandth of a second for each); the part of a line that programs really use

def names(up, down, cores=1, passes=2.6):
    """HOW LARGE A BLOCK DOES A MINER NAME?
    The largest that it could fetch, check and pass on in a twentieth of the time between blocks, in bytes. up, down: its line, in megabits a second. passes: how often it sends each
    block on. (2.6 times in our larger simulations, and nearly the same in the ones below.)"""
    return 1e6 * BLOCK / 20 / (1 / (down * LOAD / 8) + CHECK / cores + passes / (up * LOAD / 8))

LAG = ((12, 32, 42, 95, 100), (32, 12, 70, 62, 72), (42, 70, 10, 110, 135), (95, 62, 110, 25, 60), (100, 72, 135, 60, 12))      # one way, in thousandths of a second, between North America's east and west, Europe, East Asia and Australia

class Homes:
    """An invented network of homes. The line of the one in the middle carries `up` and `down` megabits a second, the others' are 2.3 times as fast or as slow, as a rule. Each home has some sixteen neighbors."""
    def __init__(self, up, down, homes=120, seed=1):
        r = self.rnd = random.Random(seed); place = r.choices(range(5), (28, 14, 36, 16, 6), k=homes); own = [3 + 6 * r.random() for _ in range(homes)]
        speed = [math.exp(0.85 * r.gauss(0, 1)) * LOAD * 125 for _ in range(homes)]; self.up, self.down = [x * up for x in speed], [x * down for x in speed]      # bytes in a thousandth of a second
        self.near = [[] for _ in range(homes)]
        for i in range(homes):
            for j in r.sample([j for j in range(homes) if j != i and j not in self.near[i]], 8): self.near[i].append(j); self.near[j].append(i)
        self.slot = [{j: k for k, j in enumerate(x)} for x in self.near]; self.lag = [[LAG[place[i]][place[j]] + own[i] + own[j] for j in range(homes)] for i in range(homes)]

def spread(net, maker, size):
    """HOW LONG DOES A BLOCK TAKE FROM HOME TO HOME?
    It returns after how many thousandths of a second each home has the whole block and has checked it, and how often it was sent for each home.
    A block travels in pieces of up to 16 kilobytes. Whoever gets a piece sends it on to two neighbors at once, and only tells the others, who then ask one of those
    from whom they have heard of it. A line carries one piece after the other, for all neighbors in turn.
    Assumes: that programs get 65% out of a line. That is the one number which we had to fit. With it, a larger version of this program gave eight results that Csaba Kiraly published
    for another network (ethresear.ch, September 2026) to within 14%.   Leaves out: lines that fail, and homes that look for quick neighbors."""
    n, pieces = len(net.up), max(8, math.ceil(size / 16384)); each = size / pieces; near, lag = net.near, net.lag; events, k, sent = [], 0, 0
    have, asked = [bytearray(pieces) for _ in range(n)], [bytearray(pieces) for _ in range(n)]; free, left, done, turn, busy = [0.0] * n, [pieces] * n, [0.0] * n, [0] * n, [False] * n
    knows = [[bytearray(pieces) for _ in x] for x in near]; line = [[deque() for _ in x] for x in near]      # knows: 1 if that neighbor said that it has the piece, 2 if it was here that the piece came from
    def add(t, what, a, b, p):
        nonlocal k; k += 1; heapq.heappush(events, (t, k, what, a, b, p))
    def send(t, a, j, p):
        line[a][j].append(p)
        if not busy[a]: busy[a] = True; add(t, "line", a, 0, 0)
    def ask(t, b, p):
        j = net.rnd.choice([j for j in range(len(near[b])) if knows[b][j][p] == 1] or [-1])
        if j >= 0: a = near[b][j]; knows[b][j][p] = 2; asked[b][p] = 1; add(t + lag[a][b], "asked", a, b, p); add(t + 2 * lag[a][b] + 400, "look", a, b, p)
    def got(t, a, p, source=-1):
        have[a][p] = 1; left[a] -= 1; others = [j for j in range(len(near[a])) if near[a][j] != source and not knows[a][j][p]]; net.rnd.shuffle(others)
        if not left[a]: done[a] = t
        for i, j in enumerate(others):
            if i < 2: send(t, a, j, p)
            else: add(t + lag[a][near[a][j]], "heard", a, near[a][j], p)
    for p in range(pieces): got(0.0, maker, p)
    while events:
        t, _, what, a, b, p = heapq.heappop(events)
        if what == "line":                   # the line of `a` is free again. Whose turn is it?
            m = len(near[a]); found = None
            for i in range(m):
                j = (turn[a] + i) % m; q = line[a][j]
                while q and knows[a][j][q[0]]: q.popleft()      # that neighbor has it by now
                if q: found = j; break
            if found is None: busy[a] = False; continue
            p = line[a][found].popleft(); b = near[a][found]; turn[a] = found + 1; sent += 1; t += each / net.up[a]; add(t + lag[a][b], "comes", a, b, p); add(t, "line", a, 0, 0)
        elif what == "comes": free[b] = max(t, free[b]) + each / net.down[b]; add(free[b], "in", a, b, p)
        elif what == "in":
            knows[b][net.slot[b][a]][p] = 2
            if not have[b][p]: got(t, b, p, a)
        elif what == "asked": send(t, a, net.slot[a][b], p)
        elif what == "heard":
            j = net.slot[b][a]; knows[b][j][p] = knows[b][j][p] or 1
            if not have[b][p] and not asked[b][p]: ask(t, b, p)
        elif not have[b][p]: ask(t, b, p)    # "look": what was asked for hasn't come in time
    return [0.0 if a == maker else x + 1000 * CHECK * size / 1e6 for a, x in enumerate(done)], sent / (n - 1) / pieces

def goes_stale(net, size, miners=40, blocks=200000):
    """HOW MANY BLOCKS OF THAT SIZE GO STALE? Forty of the homes mine, one with a great deal, another with little. They find blocks at random moments, and each works on the longest chain that it knows, and on the one it knew first if two are equally long."""
    r = net.rnd; runs = [spread(net, a, size) for a in range(miners)]; late = [x[0][:miners] for x in runs]; cum, total = [], 0.0
    for _ in range(miners): total += math.exp(1.2 * r.gauss(0, 1)); cum.append(total)
    who, when, height, parent, t = [0], [0.0], [0], [-1], 0.0
    for b, j in enumerate(r.choices(range(miners), cum_weights=cum, k=blocks), 1):
        t += r.expovariate(1 / BLOCK) * 1000; best, since = 0, -1.0
        for q in range(max(0, b - 25), b):
            known = when[q] + late[who[q]][j]
            if known <= t and (since < 0 or height[q] > height[best] or height[q] == height[best] and known < since): best, since = q, known
        who.append(j); when.append(t); height.append(height[best] + 1); parent.append(best)
    b, stays, found = max(range(blocks + 1), key=lambda q: height[q]), Counter(), Counter(who[1:])
    while b > 0: stays[who[b]] += 1; b = parent[b]
    slow = sorted(range(miners), key=lambda j: sum(late[i][j] + late[j][i] for i in range(miners)))[-(miners // 4):]      # the quarter of the miners with the slowest lines
    part = sum(stays.values()) / blocks; theirs = sum(stays[j] for j in slow) / sum(found[j] for j in slow)
    return 1 - part, sum(x[1] for x in runs) / miners, 1 - theirs / part, max(map(max, late)) / 1000                     # the third: how many blocks fewer they get into the chain than the average, for the same work

def part_lines(networks=3):
    kinds = ((14, 56, 1), (71, 142, 1), (71, 142, 8)); size = [max(256 * 1024, names(*x)) for x in kinds]; rate = lambda s: s / PAYMENT / BLOCK
    def mean(x, s, new): r = [goes_stale(Homes(*x[:2], seed=k), s * new) for k in range(networks)]; return [sum(a) / networks for a in zip(*r)]
    a, b = mean(kinds[0], size[0], 1), mean(kinds[1], size[1], 1); c, d = mean(kinds[0], size[0], 0.1), mean(kinds[1], size[1], 0.1)
    show("Section 7 and Appendix B", "with the internet lines that homes have today, the chain could carry between 5 and 11 payments a second, and with two gigabits a second some 180",
         "blocks never aim at less than %.0f kilobytes, or %.1f payments a second. The miner in the middle names %.0f if his line sends 14 megabits a second (like Bitcoin's public nodes, Lopp 2023), and %.0f to %.0f, or %.1f to %.1f payments, if it sends 71 (like the world's homes, Ookla 2026), with one core and with eight, and %.0f payments a second with two gigabits and eight cores. By rule 7.5, blocks grow until a quarter of all mining cannot follow. So the line in the middle of the homes sets the pace if half of all mining is done at home. If all of it is, the slowest quarter does, and it's %.1f to %.1f payments a second"
         % (size[0] / 1024, rate(size[0]), names(*kinds[0]) / 1024, size[1] / 1024, size[2] / 1024, rate(size[1]), rate(size[2]), rate(names(2000, 8000, 8)), rate(256 * 1024), rate(names(71 * math.exp(-.6745 * .85), 142 * math.exp(-.6745 * .85), 8))))
    show("Section 7", "at most one block in six goes stale once blocks are as full as the rules aim at", "in this network, %s and %s on these two kinds of line if nobody has seen their payments before, and %s and %s if nine in ten have made the rounds (a home sent each block on %.1f times)"
         % (pct(a[0]), pct(b[0]), pct(c[0]), pct(d[0]), (a[1] + b[1]) / 2))
    show("Appendix B, on section 7", "races cost the quarter of the miners with the slowest lines at most 1% of their pay, and if only the finder of a block were paid, it would be twenty times as much",
         "for the same work, they get %s and %s fewer blocks into the chain than the average on these two kinds of line. Only the finder's twentieth hangs on that, so it costs them %s and %s of their pay. (The rest is for near misses. They may come in 16 blocks late, which is 97 seconds, and no home here waited longer than %.0f for a block)"
         % (pct(a[2]), pct(b[2]), pct(a[2] / 20), pct(b[2] / 20), math.ceil(max(a[3], b[3]))))


# ======================================================================================================== run it
PARTS = {"pay": part_pay, "rivals": part_rivals, "wait": part_wait, "worlds": part_worlds, "sizes": part_sizes, "lines": part_lines}
if __name__ == "__main__":
    for name in sys.argv[1:] or PARTS:
        start = time.time(); PARTS[name](); print("%s: done in %.0f seconds" % (name, time.time() - start), flush=True)
    print()
    for section, says, value in rows: print("%s says: %s.\n    Here: %s.\n" % (section, says, value))
