"""How many new coins may a block add to the list of unspent coins (rule 6.4 of the Eukosmia Specification)? Why a limit and a price of their own, and why 64 at first?
Part 1. Payments with the shapes of real ones, from five of Bitcoin's blocks. Four rules side by side: a payment counts for its size, or for 4,096 bytes for each coin that it adds, whichever is more (one number for both); a limit of 64 with a price of its own, and each payment counts by itself; the same, but the block counts as a whole, so that what one payment takes off the list makes room for another (this is rule 6.4); and no limit at all.
Part 2. Made-up payments, and limits from 16 to 128, each with the block counted as a whole. Payments to new owners need new coins. Wallets merge their coins when they pay, always or only when places on the list are dear.
In both parts, more or less is asked for than fits, both prices follow rule 6.1, and whoever finds a block takes what offers the most beyond the two prices. Served is whoever gets in within some 20 minutes. It counts only once both prices have settled (from block 1,500 on in part 1, and 3,800 in part 2). Before that, blocks are fuller than they aim at, because a price has to climb first.
usage: python3 coin_list.py [1 or 2]        (some ten minutes. Python 3.8 or later, nothing to install)
Assumes: the short signature (2,440 bytes for a payment, 68 more for each coin that it spends and 96 for each that it makes), and invented numbers for what a payment is worth to people. Leaves out: channels and second layers, which need fewer payments on the chain.
Written by Claude, a model made by Anthropic (30 December 2026). No person has checked it yet. Counting the block as a whole is how a proposal for Ethereum does it (EIP-8075, Elowsson, D'Amato and Silva 2025)."""
import math, random, sys, time
# How many coins each payment of a block spends, and how many it makes: "1-2:919" stands for 919 payments that spend one and make two. (Without the miner's own payment, and without outputs that nobody has to keep.)
REAL = {
    "block 413,567, 26 May 2016": "1-2:919 2-2:204 1-1:77 3-1:75 5-2:34 3-2:31 2-1:21 6-2:21 2-3:15 4-2:15 7-2:10 1-8:9 1-3:8 1-7:7 1-9:7 1-6:6 1-4:5 2-4:5 4-1:5 1-5:3 1-10:3 2-5:3 2-6:3 5-1:3 8-2:3 12-2:3 1-16:2 3-4:2 3-5:2 4-4:2 7-5:2 9-2:2 200-2:2 1-20:1 1-24:1 1-26:1 1-36:1 1-149:1 2-7:1 2-9:1 2-10:1 2-11:1 3-3:1 3-6:1 3-8:1 4-3:1 4-5:1 4-6:1 4-7:1 5-3:1 5-6:1 5-9:1 5-10:1 6-4:1 7-1:1 7-4:1 8-1:1 8-12:1 10-2:1 10-6:1 14-2:1 17-1:1 17-6:1 21-2:1 24-2:1 25-3:1 26-1:1 27-6:1 31-2:1 32-2:1 35-2:1 45-2:1 56-2:1 80-1:1 90-1:1 120-2:1 200-3:1 274-2:1 357-2:1 442-1:1",
    "block 702,861, 30 September 2021": "1-2:1545 2-2:272 1-1:262 2-1:77 3-2:74 1-3:33 4-2:26 3-1:23 5-2:21 4-1:17 1-4:10 6-2:9 1-5:7 5-1:7 5-5:7 8-2:7 2-3:4 7-1:4 9-2:4 1-29:3 1-31:3 8-1:3 21-2:3 1-6:2 1-14:2 1-18:2 1-22:2 1-25:2 1-27:2 3-4:2 4-7:2 6-1:2 7-2:2 10-2:2 12-1:2 13-2:2 16-1:2 42-2:2 1-7:1 1-8:1 1-9:1 1-10:1 1-13:1 1-16:1 1-17:1 1-24:1 1-26:1 1-30:1 1-32:1 1-33:1 1-34:1 1-37:1 1-42:1 1-45:1 1-83:1 1-272:1 2-32:1 3-3:1 6-17:1 7-25:1 7-33:1 11-2:1 14-1:1 14-2:1 15-1:1 17-1:1 17-2:1 18-2:1 19-2:1 20-2:1 24-4:1 25-2:1 27-1:1 37-1:1 38-1:1 47-2:1 52-1:1 55-1:1 65-2:1 75-1:1 85-1:1 100-122:1 210-1:1 385-1:1 386-1:1 1012-2:1",
    "block 815,000, 2 November 2023": "1-2:1453 1-1:929 2-2:270 2-1:113 1-3:78 3-2:66 3-1:50 4-1:26 1-4:25 4-2:23 5-2:18 1-5:17 4-6:17 5-1:13 2-3:11 6-1:11 1-6:10 10-2:9 1-11:8 1-25:8 1-7:6 1-8:6 1-20:6 4-5:6 5-7:6 7-2:6 2-4:5 5-6:5 7-1:5 9-1:5 1-9:4 6-2:4 1-10:3 1-12:3 1-14:3 1-15:3 1-31:3 1-101:3 10-1:3 11-1:3 1-13:2 1-21:2 1-26:2 1-34:2 1-37:2 1-39:2 1-40:2 1-51:2 2-5:2 3-3:2 4-3:2 4-7:2 6-10:2 8-1:2 8-13:2 9-2:2 10-4:2 10-5:2 17-2:2 19-1:2 26-1:2 1-18:1 1-23:1 1-24:1 1-27:1 1-29:1 1-30:1 1-32:1 1-38:1 1-45:1 1-50:1 1-59:1 1-86:1 1-200:1 1-201:1 1-202:1 1-203:1 1-225:1 1-227:1 2-6:1 2-8:1 2-11:1 2-83:1 2-224:1 2-233:1 2-242:1 3-5:1 4-16:1 4-104:1 5-4:1 5-10:1 6-4:1 6-6:1 6-7:1 6-32:1 7-3:1 7-12:1 8-2:1 8-4:1 8-5:1 8-6:1 8-8:1 8-10:1 9-14:1 10-6:1 10-13:1 12-1:1 13-1:1 13-2:1 14-2:1 15-2:1 16-1:1 18-1:1 18-2:1 18-6:1 18-11:1 20-2:1 20-13:1 20-31:1 21-1:1 21-2:1 21-31:1 22-1:1 24-1:1 25-1:1 25-3:1 28-1:1 34-2:1 37-1:1 38-1:1 38-2:1 39-17:1 50-1:1 54-1:1 57-1:1 61-25:1 62-2:1 66-3:1 69-1:1 78-2:1 81-1:1 84-1:1 96-5:1 100-1:1 105-1:1 180-6:1 392-1:1",
    "block 822,000, 19 December 2023": "1-1:3092 1-2:638 2-2:100 4-7:44 1-3:36 1-26:31 5-6:28 2-1:27 1-11:24 1-25:20 3-2:18 4-6:16 6-6:12 1-6:11 2-4:10 1-4:9 4-2:8 5-7:7 1-5:6 1-24:6 1-101:6 2-3:6 1-21:5 3-1:4 3-3:4 4-1:4 5-2:4 6-10:4 10-16:4 1-13:3 1-201:3 7-2:3 1-7:2 1-8:2 1-9:2 1-12:2 1-16:2 1-51:2 2-26:2 3-4:2 4-5:2 6-5:2 7-7:2 8-2:2 8-13:2 12-19:2 1-10:1 1-14:1 1-15:1 1-17:1 1-18:1 1-22:1 1-23:1 1-31:1 1-47:1 1-50:1 1-71:1 1-89:1 1-100:1 1-119:1 1-234:1 1-294:1 2-8:1 2-200:1 5-1:1 5-5:1 6-2:1 6-8:1 7-4:1 8-3:1 9-5:1 9-13:1 11-16:1 12-2:1 13-2:1 13-7:1 13-19:1 14-1:1 14-22:1 17-2:1 18-2:1 18-27:1 19-1:1 19-2:1 19-3:1 19-22:1 20-12:1 20-31:1 21-31:1 25-2:1 34-1:1 41-18:1 79-73:1 214-247:1 222-209:1",
    "block 929,000, 22 December 2025": "1-2:1314 1-1:544 2-2:238 2-1:102 1-3:70 3-2:69 1-4:37 3-1:36 1-6:24 4-2:22 1-5:19 4-1:17 5-2:14 1-11:11 1-7:10 2-3:10 200-1:10 5-1:9 6-2:9 1-9:7 1-10:7 1-28:7 3-3:7 10-2:7 1-16:6 1-12:5 1-15:5 1-19:5 1-32:5 6-1:5 7-2:5 1-23:4 1-25:4 2-4:4 2-5:4 7-1:4 9-2:4 12-1:4 1-13:3 1-26:3 1-36:3 8-1:3 8-2:3 13-1:3 1-8:2 1-14:2 1-18:2 1-20:2 1-21:2 1-22:2 1-24:2 1-29:2 1-31:2 1-33:2 1-34:2 1-38:2 1-39:2 1-41:2 1-42:2 2-7:2 2-59:2 2-125:2 3-5:2 5-8:2 7-4:2 9-1:2 10-1:2 11-2:2 12-2:2 13-2:2 14-2:2 17-1:2 20-2:2 23-2:2 24-2:2 81-1:2 1-17:1 1-27:1 1-30:1 1-35:1 1-37:1 1-40:1 1-47:1 2-6:1 2-10:1 2-11:1 2-18:1 2-47:1 2-82:1 2-113:1 2-118:1 2-121:1 2-122:1 2-126:1 3-12:1 3-17:1 3-27:1 3-126:1 3-141:1 4-3:1 4-5:1 4-6:1 4-18:1 5-4:1 6-5:1 8-11:1 10-5:1 11-1:1 11-7:1 11-12:1 12-5:1 12-9:1 15-1:1 15-9:1 17-2:1 18-2:1 19-2:1 22-2:1 25-1:1 26-2:1 35-2:1 40-2:1 41-1:1 47-1:1 53-1:1 70-1:1 98-1:1 125-2:1 133-2:1 136-1:1 151-2:1 200-2:1"}
AIM, FULL, PLACE, WAIT = 2**18, 8, 4096, 200                                        # the size that blocks aim at, how much fuller one may be, one number for both, and how many blocks people wait

def shapes(name): return [(i, o) for x in REAL[name].split() for pair, n in [x.split(":")] for i, o in [map(int, pair.split("-"))] for _ in range(int(n))]
def size(spent, made): return 2440 + 68 * spent + 96 * made
def fill(offers, rule, limit):
    """What goes into the next block: whoever offers the most beyond the prices comes first. An offer: (what is left of its worth, its size, the coins that it adds, whatever belongs to it)."""
    bytes_, coins, inside = 0, 0, []
    for left, b, e, x in sorted(offers, key=lambda z: -z[0]):
        n = e if rule == "block" else max(0, e)
        if bytes_ + b > FULL * AIM or n > 0 and coins + n > FULL * limit: continue
        bytes_ += b; coins += n; inside.append((e, x))
    return bytes_, coins, inside
def climb(s, used, dt): return max(0.0, s + used - dt)                              # rule 6.1, and once more for the list

def real(shape, rule, load, blocks=2600, warm=1500, seed=1):
    """rule: "one" number for both, a limit of 64 for each "payment", a limit of 64 for the whole "block", or "none". Returns the part of the payments that got in, how many did for each block, and how much longer each block made the list."""
    r = random.Random(seed); s = z = 0.0; pool = []; asked = served = longer = 0; limit = 64 if rule in ("payment", "block") else 1e18
    shape = [x for x in shape if size(*x) <= 2 * AIM]; rate = load * AIM * len(shape) / sum(size(*x) for x in shape)
    for h in range(blocks):
        dt = r.expovariate(1); a, b = 2**(s / 11), 2**(z / 11) if limit < 1e18 else 0
        for _ in range(max(0, round(r.gauss(rate * dt, math.sqrt(rate * dt))))):
            i, o = r.choice(shape); y = size(i, o); pool.append((1e9 * math.exp(1.2 * r.gauss(0, 1)) * y / 2700, h, y, o - i)); asked += h >= warm
        offers = []
        for x in pool:
            v, _, y, e = x; y = max(y, PLACE * e) if rule == "one" else y; fee = a * y + b * max(0, e)
            if v >= fee: offers.append(((v - fee) / y, y, e, x))                    # (blocks are full of bytes far more often than of coins, so by the byte)
        used, coins, inside = fill(offers, rule, limit); s = climb(s, used / AIM, dt); z = climb(z, coins / limit, dt)
        served += sum(x[1] >= warm for _, x in inside); longer += (h >= warm) * sum(e for e, _ in inside); gone = {id(x) for _, x in inside}
        pool = [x for x in pool if id(x) not in gone and h - x[1] < WAIT]
    return 100 * served / asked, served / (blocks - warm), longer / (blocks - warm)

def made_up(limit, load=.9, new=.1, never=0.0, many=0.0, base=2440, junk=0, blocks=5000, warm=3800, seed=1):
    """new: the part of the payments that go to somebody who has no coin yet. never: the part of the wallets that never merge anything. many: the part that pay fifty people at once. base: 2,440 bytes, or less if signatures get smaller. junk: how many useless coins somebody offers to make for each block, for a tenth of what a payment is worth, a hundred at a time."""
    r = random.Random(seed); s = z = 0.0; pool = []; purse = [1] * 4000; asked = served = longer = rubbish = 0; rate = load * AIM / (base + 68 * 2 + 96 * 2 + many * 96 * 48)
    for h in range(blocks):
        dt = r.expovariate(1); a, b = 2**(s / 11), 2**(z / 11) if limit < 1e18 else 0
        for _ in range(max(0, round(r.gauss(rate * dt, math.sqrt(rate * dt))))):
            k = 50 if r.random() < many else 1; pool.append((1e9 * math.exp(1.2 * r.gauss(0, 1)) * (20 if k > 1 else 1), h, r.randrange(len(purse)), k, r.random() < new, r.random())); asked += h >= warm
        q = junk / 100 * dt
        for _ in range(int(q) + (r.random() < q % 1)): pool.append((1e8, h, None, 100, False, 0))
        offers = []
        for x in pool:
            v, _, who, k, _, habit = x
            if who is None: y, e = base + 68 + 96 * 101, 100
            else:                                                                   # some merge up to 20 of their coins whenever they pay, others only if that is cheaper than a new place on the list, and some never
                more = 0 if habit < never or habit < never + (1 - never) / 2 and b <= 68 * a else min(purse[who], 20); y, e = base + 68 * (1 + more) + 96 * (k + 1), k - more
            fee = a * y + b * max(0, e)
            if v >= fee: offers.append((v - fee, y, e, x))
        used, coins, inside = fill(offers, "block", limit); s = climb(s, used / AIM, dt); z = climb(z, coins / limit, dt)
        for e, x in inside:
            longer += e * (h >= warm)
            if x[2] is None: rubbish += 100 * (h >= warm); continue
            purse[x[2]] = max(0, purse[x[2]] - (x[3] - e)); served += x[1] >= warm
            if x[4]: purse += [1] * x[3]
            else:
                for _ in range(x[3]): purse[r.randrange(len(purse))] += 1
        gone = {id(x) for _, x in inside}; pool = [x for x in pool if id(x) not in gone and h - x[1] < WAIT]
    return 100 * served / asked, longer / (blocks - warm), rubbish / (blocks - warm)

if __name__ == "__main__":
    part = sys.argv[1] if len(sys.argv) > 1 else "12"; t0 = time.time()
    if "1" in part:
        print("Part 1. Payments like Bitcoin's, half more than fits. In each box: payments in a block, and how many coins longer each block makes the list\n%-34s %-20s %-20s %-20s %s" % ("", "one number for both", "64, each by itself", "64, the whole block", "no limit")); more = []
        for name in REAL:
            x = [real(shapes(name), rule, 1.5) for rule in ("one", "payment", "block", "none")]; more.append(x[2][1] / x[0][1] - 1)
            print("%-34s " % name + " ".join("%-20s" % ("%.0f, %+.0f" % y[1:]) for y in x), flush=True)
        print("With two prices, and the block counted as a whole, full blocks carry %.0f%% to %.0f%% more payments than with one number for both, %.0f%% on average." % (100 * min(more), 100 * max(more), 100 * sum(more) / len(more)))
        print("With room to spare (nine tenths of what fits is asked for), part of the payments that get in: " + "; ".join("%s %s" % (n, ", ".join("%.0f%%" % real(shapes(name), rule, .9)[0] for name in REAL)) for n, rule in (("one number", "one"), ("64, each by itself", "payment"), ("64, the whole block", "block"))))
    if "2" in part:
        limits = (16, 32, 64, 128, 1e18); print("Part 2. Made-up payments. In each box: how many of a hundred get in, and how many coins longer each block makes the list (without a limit: how many people would want)\n%-66s " % "" + " ".join("%-10s" % ("no limit" if l > 1e6 else l) for l in limits))
        for name, k in (("one payment in ten goes to a new owner", {}), ("one in three", dict(new=.33)), ("two in three", dict(new=.67)), ("half more is asked for than fits, one in three", dict(new=.33, load=1.5)), ("signatures a quarter as large, one in three", dict(new=.33, base=700)), ("one payment in fifty pays fifty people at once", dict(many=.02)),
                        ("half of the wallets never merge anything", dict(never=.5)), ("no wallet ever merges anything", dict(never=1.0)), ("somebody offers junk without end", dict(junk=3000))):
            x = [made_up(l, **k) for l in limits]; print("%-66s " % name + " ".join("%-10s" % ("%.0f, %+.0f" % y[:2]) for y in x) + ("   (of these, junk: %s)" % ", ".join("%.0f" % y[2] for y in x) if k.get("junk") else ""), flush=True)
    print("(%.0f seconds)" % (time.time() - t0))
