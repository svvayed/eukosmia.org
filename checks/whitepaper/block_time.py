"""How long should a block take on Earth? (Eukosmia, draft 0.1: Table 1 and section 7 of the whitepaper, rules 7.1 and 7.2 of the Specification, and Part 7, *How long should a block take?*)

Python 3 with NumPy, and simulation_checks.py beside it. Run it with:   python3 block_time.py      (about two minutes)

Quick blocks bring a payment onto the chain sooner. But news needs time to get around, so more blocks lose their race against another one, and what they hold of work is lost to the chain.
So there is a best time in between. This program looks for it among seven block times, each twice as long as the one before, from 0.76 to 48 seconds (2^30 to 2^36 beats of hydrogen's radio wave).
 1. How many blocks go stale? An invented network of 300 miners (the one in simulation_checks.py) races, at three speeds. The typical miner hears of an empty block after a quarter of a second, half a second, or one second.
    Nine in ten payments of a block have made the rounds before it. For comparison, these come out of real networks if one asks at which speed this simulation loses as many blocks:
    a quarter of a second for Nervos (2.5% stale, at 14 seconds a block in December 2026, by explorer.nervos.org), and a second for Ethereum while it was mined (1,306,719 stale blocks beside 15,537,393 others
    in 2,604 days, by etherscan.io). And half of Bitcoin's public nodes had a new block after 0.5 to 0.8 seconds in 2026, as the Karlsruhe Institute of Technology measured it (dsn.kastel.kit.edu/bitcoin).
 2. How long until a payment is safe? As in part 3 of simulation_checks.py: until it hardly pays to undo it for somebody with 30%, 40% or 45% of the hash power. He hears of everything at once, and never loses a race against himself.
    All the others do, so his share of what counts is larger than his share of the hash power. The payment is a millionth of all the money in use, and the miners earn 0.13% of that money a year.
 3. How should the difficulty adjust on a world whose blocks take longer than ours? If it goes by a fixed time, or by a fixed number of blocks.
 4. What happens on the day when a vote changes the block time (rule 7.4)? If the difficulty goes by the time that the chain is ahead, or by the number of blocks. (Found by another of our chats, *Simulation*, with a program of its own.)
What it leaves out: miners who hold back blocks, networks that are cut in two, and what quick blocks cost a node (each brings some ten kilobytes of its own).
Written by Claude, a model made by Anthropic (December 2026). No person has checked it yet."""
import math
import random
import numpy as np
from simulation_checks import network, TICK, YEAR

TIMES = [2**k * TICK for k in range(30, 37)]     # seconds
DELAYS, ATTACKERS = (0.25, 0.5, 1.0), (0.30, 0.40, 0.45)
KNOWN = 0.05 / 10                                # what it takes the typical miner to fetch and check the rest of a block, as a share of the block time: a twentieth if it had seen none of the payments, and it has seen nine in ten

def stale(cases, networks=8, blocks=40000, window=40):
    """Of all blocks, what share goes stale? `cases`: pairs of (the typical delay, as a share of the block time; the part of the hash power that takes part). All of them race at once, each on eight networks."""
    nets = [network(random.Random(s)) for s in range(networks)]; size, far, slow = (np.array([n[k] for n in nets]) for k in range(3)); cum = np.cumsum(size, axis=1); cum /= cum[:, -1:]
    flat = (cum + np.arange(networks)[:, None]).ravel(); miners = size.shape[1]; delay = np.repeat([d for d, _ in cases], networks); pace = np.repeat([h for _, h in cases], networks); net = np.tile(np.arange(networks), len(cases)); runs = len(net)
    rnd = np.random.default_rng(1); t = np.zeros(runs); when = np.full((runs, window), -1e9); high = np.zeros((runs, window), dtype=np.int64); who = np.full((runs, window), -1); reach = np.zeros((runs, window)); rows = np.arange(runs)
    for b in range(blocks):
        t += rnd.exponential(size=runs) / pace; j = np.minimum(np.searchsorted(flat, rnd.random(runs) + net), (net + 1) * miners - 1) - net * miners; mine = far[net, j] / 0.25
        known = np.where(who == j[:, None], when, when + (reach + mine[:, None]) / 2 * delay[:, None] + KNOWN * slow[net, j][:, None])      # when each of the newest blocks got here
        rank = np.where(known <= t[:, None], high - known * 1e-9, -1.0); best = high[rows, rank.argmax(1)]                                            # the longest chain that it knows, and of two that are equally long the one that it knew first
        k = b % window; when[:, k], high[:, k], who[:, k], reach[:, k] = t, best + 1, j, mine
    return (1 - high.max(1) / blocks).reshape(len(cases), networks).mean(1)

def surplus(b, V, z, more=0.01, head=50, tail=160, below=45, above=70):
    """The same steps as `surplus` in simulation_checks.py, for many cases at once: what does one try to take back a payment earn beyond honest mining, if the recipient waits for z blocks?
    b: shares of what counts. V: what the payment is worth, in blocks' pay."""
    b, V = b[:, None], V[:, None]; a, cost = 1 - b, b * (1 + more); before = np.arange(head + 1)[None, :]; back = lambda n: np.minimum(np.maximum(n, 0), 1).astype(float); top = z + tail
    lead = range(-below, above + 2); shape = (len(b), head + 1); last = {m: np.where(before + top + m > before + top, V + before + top + m, back(before + top + m)) * np.ones(shape) for m in lead}
    for c in range(top - 1, -1, -1):
        now = {}; ahead = V + before + c + above + 1 if c >= z else last[above]
        for m in range(above, -below - 1, -1):
            n = before + c + m; stop = V + n if c >= z and m > 0 else back(n)
            now[m] = ahead = np.maximum(stop, b * ahead + a * (last[m - 1] if m > -below else back(n)) - cost)
        now[above + 1] = V + before + c + above + 1 if c >= z else now[above]; last = now
    after = lambda k, n: last[n - k][:, k:k + 1] if n - k >= -below else back(np.array(n)) * np.ones((len(b), 1))
    value = {}
    for k in range(head, -1, -1):
        for n in range(head, -1, -1):
            best = np.maximum(float(max(min(n, 1), n if n > k else 0)), after(k, n))
            if k < head and n < head: best = np.maximum(best, b * value[k, n + 1] + a * value[k + 1, n] - cost)
            value[k, n] = best
    return (b * value[0, 1] + a * value[1, 0] - cost)[:, 0]

def waits(b, V, most=1024):
    """After how many blocks is each payment safe? (None: not within 1,024.)"""
    low, high = np.zeros(len(b), dtype=int), np.full(len(b), most + 1); steps = [2**k for k in range(11)]
    for z in steps:                              # all cases at once for 1, 2, 4, 8 ... blocks
        safe = surplus(b, V, z) <= 1e-9; high = np.where(safe, np.minimum(high, z), high); low = np.where(safe, low, np.maximum(low, z))
    for i in range(len(b)):                      # and then each by itself
        while high[i] <= most and high[i] - low[i] > 1:
            mid = int(low[i] + high[i]) // 2
            if surplus(b[i:i + 1], V[i:i + 1], mid)[0] <= 1e-9: high[i] = mid
            else: low[i] = mid
    return [int(h) if h <= most else None for h in high]

def clockwork(half, blocks=200000, longest=1e9, seed=1):
    """The difficulty falls by half for every `half` blocks' time that the chain is behind, also while the next block is being looked for. How much does it swing, and how evenly do blocks come?
    Returns the usual swing of the difficulty, how the gaps between blocks spread next to their mean, and how long a block takes on average if a gap counts for at most `longest` (in blocks' time)."""
    rnd = random.Random(seed); k = math.log(2) / half; lead = 0.0; gaps, leads = [], []
    for _ in range(blocks): gap = math.log(1 + rnd.expovariate(1) * k * math.exp(k * lead)) / k; gaps.append(gap); lead += 1 - min(gap, longest); leads.append(lead / half)
    return 2 ** np.std(leads) - 1, np.std(gaps) / np.mean(gaps), np.mean(gaps)

def vote(by, factor, grown=2 ** 20, half=512, hours=10):
    """Mining has grown `grown` times since the first block, so the chain is half * log2(grown) blocks ahead of its timetable. Then a block is meant to take `factor` times as long as before.
    The difficulty doubles for every `half` blocks ahead. by == 'time': the lead in seconds is divided by today's block time. by == 'blocks': the lead is a running number of blocks.
    Every wait is its expected value, and everybody is honest. Returns the first wait in seconds, the blocks of the first minute, and how long a block takes after an hour and after `hours`, as a multiple of what is meant."""
    old = 2 ** 33 * TICK; new = old * factor; ahead = half * math.log2(grown); lead = ahead * old; now = n = minute = 0; first = hour = None
    while now < hours * 3600:
        a = lead / new if by == "time" else ahead                                   # how many blocks the chain is ahead just then
        rate = grown / 2 ** (a / half) / old; fall = math.log(2) / (half * new)     # blocks a second as the wait begins, and how fast the difficulty falls while everybody waits
        w = math.log(1 + fall / rate) / fall; now += w; n += 1; lead += new - w; ahead += 1 - w / new
        if first is None: first = w
        if now <= 60: minute = n
        if hour is None and now >= 3600: hour = w / new
    return first, minute, hour, w / new

if __name__ == "__main__":
    cases = sorted({(round(d / B, 9), h) for d in DELAYS for B in TIMES for h in [1.0] + [round(1 - x, 2) for x in ATTACKERS]}); share = dict(zip(cases, stale(cases))); gone = lambda d, B, h=1.0: share[round(d / B, 9), round(h, 2)]
    line = lambda name, cells: print("%-52s" % name + "".join("%9s" % c for c in cells)); times = ["%.2f" % B for B in TIMES]
    print("1. How many blocks go stale?"); line("seconds for a block", times)
    for d in DELAYS: line("the typical miner hears of a block after %.2f s" % d, ["%.1f%%" % (100 * gone(d, B)) for B in TIMES])
    grid = [(x, d, B) for x in ATTACKERS for d in DELAYS for B in TIMES]; b = np.array([x / (x + (1 - x) * (1 - gone(d, B, 1 - x))) for x, d, B in grid]); V = np.array([1e-6 / (0.0013 * B / YEAR) for _, _, B in grid]); ok = b < 0.499
    found = iter(waits(b[ok], V[ok])); wait = {g: next(found) if o else None for g, o in zip(grid, ok)}
    print("\n2. How long until a payment of a millionth of all the money in use is safe, in minutes? (In brackets: after how many blocks. \"no\": not within 1,024 blocks)"); print("%-40s" % "seconds for a block" + "".join("%14s" % t for t in times)); best = {}; worst = [[] for _ in TIMES]
    for x in ATTACKERS:
        for d in DELAYS:
            minutes = [None if wait[x, d, B] is None else wait[x, d, B] * B / (1 - gone(d, B)) / 60 for B in TIMES]; best = min(m for m in minutes if m)
            for w, m in zip(worst, minutes): w.append(m / best if m else math.inf)
            print("%-40s" % ("against %d%%, a delay of %.2f s" % (100 * x, d)) + "".join("%14s" % ("no" if m is None else "%.1f (%d)" % (m, wait[x, d, B])) for m, B in zip(minutes, TIMES)))
    print("%-40s" % "at worst, times the best of the seven" + "".join("%14s" % ("no" if max(w) == math.inf else "%.1f" % max(w)) for w in worst))
    print("So %.2f seconds is the shortest of them with which the payment gets safe in all nine cases." % next(B for B, w in zip(TIMES, worst) if max(w) < math.inf))
    print("\n3. The difficulty on a world whose blocks take longer than ours. If it falls by half for every 52 minutes that the chain is behind, as many blocks fit into that time as the first column says:")
    for n, text in ((512, "as on Earth, with blocks of 6 seconds"), (16, "with blocks of 3 minutes"), (4, "of 13 minutes"), (1, "of 52 minutes"), (1 / 8, "of 7 hours, a quarter of a day")):
        swing, spread, _ = clockwork(n); print("   %7.3f blocks, %-40s the difficulty swings by %3.0f%% as a rule, and the time between two blocks by %.0f%% of its mean" % (n, text + ":", 100 * swing, 100 * spread))
    print("   If it counts 512 blocks' time instead, every world is like the first line. And because the time between two blocks counts for at most two days (rule 7.2), the clock of a world runs slow by %.1f%% with blocks of a whole day, by %.1f%% with half a day, and by %.2f%% with a quarter." % tuple(100 * (clockwork(512, longest=n)[2] - 1) for n in (2, 4, 8)))
    print("\n4. A vote changes the block time (rule 7.4) after mining has grown a millionfold. If the difficulty goes by the time that the chain is ahead, divided by today's block time, it jumps. If the lead is counted in blocks (rule 7.2), it doesn't:")
    for factor, name in ((.5, "half as long"), (2, "twice as long")):
        for by, what in (("time", "by the time:"), ("blocks", "by the number of blocks:")):
            first, minute, hour, end = vote(by, factor); print("   a block takes %-14s %-25s the first one comes after %s, %5d in the first minute. After an hour, a block takes %s what it should, and after ten hours %.2f times" % (name + ",", what, "%.1f hours" % (first / 3600) if first > 600 else "%.1f seconds" % first, minute, "%.2f times" % hour if hour and hour < 100 else "thousands of times", end))
