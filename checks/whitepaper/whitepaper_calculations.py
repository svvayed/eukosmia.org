"""Every calculation of our own in "Eukosmia: An Interstellar Currency for Self-Sovereign Superintelligence" (draft 0.1, 1 January 2027), done again.

Plain Python 3, no packages. Run it with:   python3 whitepaper_calculations.py     (it takes a second or two)
Each line gives the section, what the paper says, and what comes out here. "S" stands for the Eukosmia Specification.
Figures that are other people's stand beside the line that uses them, with their source.
The paper has not decided yet which curve new coins will follow. Whatever hangs on that is worked out here with the curve behind its numbers (Appendix B).
Statements that rest on our bigger simulations, or on reading alone, are listed at the end.
Written by Claude, a model made by Anthropic (December 2026). No person has checked it yet."""
import math

rows = []
def show(section, says, value): rows.append((section, says, value))
def pct(x, digits=1): return "%.*f%%" % (digits, 100 * x)

# ---------------------------------------------------------------- the clock and the units (section 6, Table 2)
C     = 299792458.0                           # speed of light in m/s
YEAR  = 365.25 * 86400                        # seconds
BEATS = 1420405751.768                        # beats a second of the radio wave that hydrogen gives off (the 21-centimeter line)
T     = 2**60 / BEATS / YEAR                  # one period, in years
BLOCK = 2**33 / BEATS                         # seconds between two blocks

# ================================================================ the pace of new coins, by the curve behind the numbers in the paper. (To try another pace or another end, change these two.)
PACE  = 11                                    # the curve of new coins: each day brings so many times as much as if those still to come were spread evenly over the days that are left ...
END   = 2**64 / BEATS / YEAR                  # ... and in this year, 412, the last one comes out
# ================================================================

show("6",  "the dormancy period is 25.72 years", "%.3f years" % T)
show("S",  "a block comes every 6.05 seconds, and a period has 2^27 of them", "%.3f seconds, 2^%.0f" % (BLOCK, math.log2(2**60 / 2**33)))
show("6",  "the cap is 2^236 electrons, about 110 billion coins of 10^60 electrons", "%.1f billion" % (2**236 / 1e60 / 1e9))
ELECTRON, PROTON, SUN = 9.1093837e-28, 1.67262193e-24, 1.98841e33     # grams
show("6",  "a real electron weighs nine tenths of a rontogram, and a proton 1.7 yoctograms", "%.3f and %.2f" % (ELECTRON / 1e-27, PROTON / 1e-24))
show("6",  "a coin weighs more than an average star (0.41 to 0.43 Suns, Kirkpatrick and others 2024) and less than the Sun", "%.2f Suns" % (1e33 / SUN))
show("6",  "a cluster weighs about 500 Suns, a globular about half a million, a galaxy 55 billion", "%.0f, %.0f, %.1f billion" % (1e36 / SUN, 1e39 / SUN, 2**236 * 1e-27 / SUN / 1e9))
show("6",  "a yottaton weighs about half as much as Jupiter (1.898 x 10^30 grams)", "%.2f" % (1e30 / 1.898e30))
show("6",  "from the electron (10^-27 grams) to the cluster (10^36) there are 21 steps of a thousand", "%.0f" % ((36 + 27) / 3))
SUNLIGHT, KB = 3.828e26, 1.380649e-23         # watts; joules per kelvin
worth, erase = SUNLIGHT * 1000 * YEAR / 1e60, lambda kelvins: KB * kelvins * math.log(2)
show("6, S", "if one coin were worth what the Sun yields in a thousand years, one electron would be worth less than it takes to erase a bit in empty space", "%.2e and %.2e joules (Landauer 1961, at 2.7 kelvins)" % (worth, erase(2.7255)))

# ---------------------------------------------------------------- new coins (section 6, Table B2; sections 11, 13)
def out(t, pace=None):                        # share of all coins that are out after t years. What is still to come is the 11th power of the part of the time that is left
    return 0.0 if t <= 0 else 1.0 if t >= END else 1 - (1 - t / END)**(pace or PACE)
new = lambda t, pace=None: 1 - out(t - 1, pace) / out(t, pace)  # year t's new coins, as a share of all coins then out
def bitcoin_out(t):                           # Bitcoin by its schedule, halving every four years
    n = int(t // 4); return 1 - 0.5**n * (1 - 0.5 * (t / 4 - n))
AGES = (1, 2, 5, 10, 26, 51, 100)
W = dict(out="2.6, 5.2, 13, 24, 51, 77, 95%", new="100, 49, 19, 8.9, 2.8, 0.9, 0.2%", age="4.7%", hold="2.5%", ten="eleven", five="five", sixty="57th", part="about three fifths", mark=146, watts="five and a half", long="0.14%", y57="0.8%", ten_="9%")      # what the paper says
show("6, B", "coins out after 1, 2, 5, 10, 26, 51 and 100 years: " + W["out"], ", ".join(pct(out(t)) for t in AGES))
show("B",  "of those, new in that year: " + W["new"], ", ".join(pct(new(t)) for t in AGES))
show("6, B", "Bitcoin at that age, by its schedule: 12.5, 25, 56, 81, 99, nearly 100, nearly 100%", ", ".join(pct(bitcoin_out(t)) for t in AGES))
show("6, B", "by the curve behind our numbers, new coins end after 412 years, and the pay does not fall on that day", "%.1f years, when %s are out. New coins in the last ten years: %.1e of all" % (END, pct(out(END), 0), 1 - out(END - 10)))
show("6", "by that curve, half of all coins are out after 25 years (Figure 1)", "%.1f" % next(x / 100 for x in range(1, 9999) if out(x / 100) >= .5))
gives = lambda f: 1 - (f(10) / f(60)) ** (1 / 50)          # what a holder's share loses in a year, on average, from year 10 to year 60
show("B",  "whoever holds coins from the tenth year to the sixtieth gives up %s of their share a year, on average" % W["hold"], pct(gives(out), 2))
show("B",  "with 22, 11 or 5 in the formula: 1.7, 2.5 and 3%, and on Bitcoin's schedule 0.4%", ", ".join(pct(gives(lambda t, h=h: out(t, h)), 2) for h in (22, 11, 5)) + ", " + pct(gives(bitcoin_out), 2))
show("B",  "after ten years, with 22, 11 or 5: 42, 24 and 12% are out, and 81% on Bitcoin's schedule", ", ".join(pct(out(10, h)) for h in (22, 11, 5)) + ", " + pct(bitcoin_out(10)))
show("B",  "of all whole numbers, 11 is the one with which closest to half of all coins come out in the first 26 years", ", ".join("%d: %s" % (h, pct(out(T, h), 1)) for h in (10, 11, 12)))
show("B",  "each day brings eleven times as much as if the coins still to come were spread evenly over the days that are left", ", ".join("%.3f" % ((out(t + 1 / 365.25) - out(t)) / ((1 - out(t)) / ((END - t) * 365.25))) for t in (1, 100, 300)) + " times, in the years 1, 100 and 300")
show("B",  "after 270 years, only one coin in 126,000 is still to come", "one in %.0f" % (1 / (1 - out(270))))
MINED = (1646900, 17461305)                   # bitcoins that were out on 3 January 2010 and on 3 January 2019, by the chain itself (blockchair.com)
show("11", "at the age that Bitcoin has today, ours still grows by %s a year, and Bitcoin's by 0.8%%" % W["age"], "%s (year 18) and %s" % (pct(out(18) / out(17) - 1), pct(52582 * 3.125 / 20.05e6)))
below = lambda x: next(n for n in range(2, 400) if out(n) / out(n - 1) - 1 < x)   # the first year in which the number of coins grows by less than x
show("B",  "prices in the United States rose by 3.7% in the year to November 2026 (the price index of the BLS, 336.040 and 324.122)", pct(336.040 / 324.122 - 1))
show("B",  "the number of our coins grows by less than 3.7% a year from about year 22 on, and by less than 2% from about year 33 on", "years %d and %d" % (below(0.037), below(0.02)))
show("6",  "about half of all coins are out after the first 26 years, and by Bitcoin's schedule 99%", "%s and %s" % (pct(out(26)), pct(bitcoin_out(26))))
show("12", "five billion coins are 4.5% of all that there will ever be", pct(5e69 / 2**236))

# ---------------------------------------------------------------- decay (section 6, Figure 2, Table 4)
def left(late, term=T): return 1 - min(max(late, 0) / term, 1)**2      # what is left of a coin that is so many years late
show("6",  "ten years late, 15% is gone, twenty years late 60%", ", ".join(pct(1 - left(x)) for x in (10, 20)))
show("6",  "one year late, 0.15% is gone, after 2.6 years 1%, after 8.1 years 10%, and after 18.2 years half (Figure 2). 51 years after its last payment the coin is gone", "%s, %s, %s, %s, %.1f years" % (pct(1 - left(1), 2), pct(1 - left(2.6)), pct(1 - left(8.1)), pct(1 - left(18.2)), 2 * T))
show("6",  "until the last coin is lost: more than 100,000 years (if one in a thousand gets lost every year)", "%.0f years" % (math.log(2**236) / 0.001))
TERMS = (T / 2, T, 2 * T, 4 * T)
show("B",  "with 13 years, whoever forgets a wallet for twenty would lose almost a third of it", "%s (and %s with 26)" % (pct(1 - left(20 - T / 2, T / 2)), pct(1 - left(20 - T), 0)))
show("6",  "whoever is away for 51 years loses some 7% of their share to a tail that pays the miners the same (0.14% a year), and all of it to decay", "%s and %s" % (pct(1 - 1 / 1.00136**(2 * T)), pct(1 - left(T))))
show("6",  "one day late costs less than a fifty-millionth of the coin, and a year 0.15%", "one in %.0f million by the calendar, one in %.0f million by the chain's own days, %s" % (1e-6 / (1 - left(1 / 365.25)), 2**26 / 1e6, pct(1 - left(1), 2)))
show("6",  "Table 4, for 13, 26, 51 and 103 years: ten years late 40, 85, 96, 99% are left", ", ".join(pct(left(10, x)) for x in TERMS))
show("6",  "Table 4: dead entries for every hundred live ones: 3, 7, 13, 27", ", ".join("%.1f" % (0.13 * 2 * x) for x in TERMS))
show("6",  "Table 4: an old lock has to hold for 26, 51, 103, 206 years", ", ".join("%.1f" % (2 * x) for x in TERMS))
show("6",  "Table 4: two stars can deal at 6, 13, 26, 51 light-years", ", ".join("%.1f" % (x / 2) for x in TERMS))
show("6",  "Table 4: the next ledger can be 13, 26, 51, 103 light-years off", ", ".join("%.1f" % x for x in TERMS))
show("6",  "without decay, after a thousand years, the dead entries would outnumber the live", "%.1f for every live one" % (0.0013 * 1000))
show("6",  "a payment signed ahead for year 24: decay begins some 50 years from now", "%.1f" % (24 + T))
show("6",  "whatever nobody looks after is gone within two generations, or three if a payment was signed ahead", "%.0f and at most %.0f years" % (2 * T, 3 * T))
show("10", "after 77 years, every coin that was under an old rule has moved, or is gone", "%.0f years" % (3 * T))
pile = next(x / 1000 for x in range(1, 5000) if x / 1000 > 2 * (1 - math.exp(-x / 1000)))
show("B",  "tail emission, if one coin in a thousand gets lost each year: the lost outweigh the others after one or two thousand years", "%.0f (a pile that is level from the start) to %.0f (one that starts at nothing)" % (1000, 1000 * pile))

# ---------------------------------------------------------------- what miners earn (section 6, Figure 3)
MARK  = 1e-6 * 365                            # our low mark: a day of mining costs a millionth of all the money in use
FEES  = 0.000028                              # Litecoin's fees a year as a share of its coins (DefiLlama, 30 days to 21 December 2026)
MARKS = 5.57 / 4200                           # German banknotes: billions of marks that never came back, over billions of mark-years in use (Bundesbank)
show("6",  "the low mark is 0.037% a year", pct(MARK, 4))
show("6",  "German banknotes went missing at up to 0.13% a year, one in 750", "%s, 1 in %.0f" % (pct(MARKS, 3), 1 / MARKS))

class Decaying:
    """Coins that nobody moves. Each batch lies still for `still` steps and then decays over the next `over` steps: after a share x of that time,
    a share x squared of it has gone to the miners. step() gives what decays in one step."""
    def __init__(self, still, over): self.still, self.over, self.batch, self.sum, self.moment, self.i = still, over, [], 0.0, 0.0, 0
    def step(self):
        i = self.i; self.i += 1
        a, b = i - 1 - self.still, i - 1 - self.still - self.over
        if a >= 0: self.sum += self.batch[a]; self.moment += self.batch[a] * (a + 1 + self.still)
        if b >= 0: self.sum -= self.batch[b]; self.moment -= self.batch[b] * (b + 1 + self.still)
        return ((2 * i + 1) * self.sum - 2 * self.moment) / self.over**2
    def add(self, x): self.batch.append(x)

def miners(loss, years, steps=200, pace=None, prizes=0.0, fees=FEES, term=T, curve=None):
    """All the coins there will ever be = 1. Each year holders lose the share `loss` of what they hold (a number, or a function of the year). A lost coin
    lies still for one term, and then decays over the next one, straight to the miners. Base fees belong to nobody, so they count as lost, too.
    `prizes`: the share of decay that goes to the prizes, which pass on an eighth of what they hold in a period. Gives for every step: the time, the
    miners' pay a year as a share of the coins in use, the coins in use, and the part of the pay that comes from new coins."""
    dt = T / steps; rate = loss if callable(loss) else (lambda t: loss); n = round(term / dt)
    lost, held, purse, result = Decaying(n, n), 0.0, 0.0, []
    for i in range(int(years / dt)):
        t = i * dt; fresh, gone, fee = curve(t + dt) - curve(t) if curve else out(t + dt, pace) - out(t, pace), held * rate(t) * dt, held * fees * dt
        decayed = lost.step(); back = purse * dt / (8 * T); purse += decayed * prizes - back
        old = decayed * (1 - prizes) + back; held += fresh + old - gone - fee; lost.add(gone + fee)
        result.append((t + dt, (fresh + old) / dt / held, held, fresh / (fresh + old)))
    return result
low = lambda run: min((r for r in run if r[0] > 30), key=lambda r: r[1])
at  = lambda run, t: next(r for r in run if r[0] >= t)
full, half_, none = (miners(x, 5000) for x in (MARKS, MARKS / 2, 0.0))
show("6",  "Figure 3: pay in years 10, 57 and 200: %s, %s, %s" % (W["ten_"], W["y57"], W["long"]), ", ".join(pct(at(full, y)[1], 2) for y in (10, 57, 200)))
show("6",  "it levels off at 0.135%", pct(full[-1][1], 3))
show("6",  "after a hundred years, new coins still make up %s of the pay" % W["part"], pct(at(full, 100)[3]))
show("6",  "with half the losses it levels off at 0.07%, almost twice our low mark", "%s, %.1f times" % (pct(half_[-1][1], 3), half_[-1][1] / MARK))
show("6",  "if no coin is ever lost, it falls below the mark after about %d years, and ends near 0.003%%" % W["mark"], "year %.0f, then %s" % (next(r[0] for r in none if r[0] > 30 and r[1] < MARK), pct(none[-1][1], 4)))
halvings = lambda t: 1 - 0.5**(t / T)         # half of what is left in every 26 years, smoothed
show("B",  "the curve never differs by more than 2.3% of all coins from halvings every 26 years without the jumps", "%s at most, in year %.0f" % max((pct(abs(out(t / 4) - halvings(t / 4)), 2), t / 4) for t in range(1, 4000)))
show("B",  "with units as small as ours, halvings every 26 years would go on for some 6,000 years, until less than an electron is left", "%.0f years" % (236 * T))
show("B",  "2.5% a year is six times the best rate of one study, 0.4%", "%.1f times" % (gives(out) / 0.004))
show("B",  "Daedalus at half of its 12.3% of the speed of light: some 430 years to the first stars beyond 26 light-years, with two years for speeding up and braking", "%.0f years" % (26 / (0.123 / 2) + 2))
a, b = 0.0002, 0.0006
for _ in range(11):                           # the smallest loss that keeps pay at the mark for 20,000 years
    m = (a + b) / 2
    if low(miners(m, 20000, 60))[1] >= MARK: b = m
    else: a = m
show("6",  "to meet the mark, about one coin in 3,000 has to get lost every year", "1 in %.0f" % (1 / b))
bare = miners(MARKS, 5000, fees=0.0)
show("B",  "without any fees, the miners would earn 2% less in the long run", pct(1 - bare[-1][1] / full[-1][1]))
prized, plain = miners(MARKS, 3000, 100, prizes=1 / 16), miners(MARKS, 3000, 100)
worst = max((1 - x[1] / y[1], x[0]) for x, y in zip(prized, plain) if x[0] > 5)
show("S",  "a sixteenth for the prizes lowers the pay by about 3% at most, around year 170", "%s, in year %.0f" % (pct(worst[0]), worst[1]))

# ---------------------------------------------------------------- a young ledger (Appendix B, on section 9)
def young(growth, toll, loss=0.0013, years=200, dt=0.1):
    """A new ledger. Its coins grow by `growth` a year, and it loses the share `loss` of them a year. What decays goes to its miners, and so do its base
    fees, which decay like lost coins. What is missing to the low mark comes out of a purse, into which whoever brings coins pays the share `toll` of them, as long as the
    purse holds less than that share of the coins there. Gives the weakest pay in low marks, and all that the purse had to pay, as a share of the coins that came."""
    n = round(T / dt); lost, purse, there, weakest, spent = Decaying(n, n), 0.0, 0.0, 9.0, 0.0
    for i in range(int(years / dt)):
        use = (1 + growth)**(i * dt)
        if purse < toll * use: purse += toll * (use - there)
        there = use; income = lost.step(); want = MARK * use * dt
        help_ = min(max(want - income, 0.0), purse); purse -= help_; spent += help_
        weakest = min(weakest, (income + help_) / want); lost.add((loss + FEES) * use * dt)
    return weakest, spent / there
show("B",  "a young ledger lacks less than $16 for every $1,000 that comes, once. (If 0.13%, half of that, or one coin in 2,500 gets lost each year)",
     ", ".join("$%.2f" % (1000 * young(0, 1.0, x)[1]) for x in (0.0013, 0.00065, 0.0004)))

# ---------------------------------------------------------------- Bitcoin beside it (sections 6 and 11)
COINS, BLOCKS = 20.05e6, 52582                # Bitcoin's coins in December 2026, and its blocks in a year
BITCOIN = BLOCKS * 3.125 * 1.0062 / COINS     # fees are 0.62% of its miners' income
show("6",  "Bitcoin's miners get 0.8% of its coins a year, and our mark is about a twentieth of that", "%s, 1 in %.0f" % (pct(BITCOIN, 2), BITCOIN / MARK))
fine = miners(MARKS, 80, 4000)                # the same run in steps of two and a half days, because at first the pay falls fast
over = max(r[0] for r in fine if r[1] >= BITCOIN)
show("6",  "at the same worth, our miners earn %s times as much in the tenth year as Bitcoin's do now, %s times at Bitcoin's age, and more until about the %s year" % (W["ten"], W["five"], W["sixty"]),
     "%.1f times, %.1f times (year 18), until year %.0f" % (at(fine, 9.5)[1] / BITCOIN, at(fine, 17.99)[1] / BITCOIN, over))
def bitcoins_new(year):                       # new coins in a year, as a share of all that are out: 210,000 blocks to a halving
    paid = 50 / 2 ** ((year - 2008) // 4)     # the halvings fall in 2012, 2016, ... 2044, some time in spring or later
    return paid * 6 * 24 * 365.25 / (21e6 * (1 - 0.5 ** ((year - 2008) / 4)))
first = next(y for y in range(2028, 2100) if bitcoins_new(y) < 1e-6 * 365.25)
show("6",  "Bitcoin's new coins fall below our mark in about 2044", "%d (%s before, %s after)" % (first, pct(bitcoins_new(first - 1), 3), pct(bitcoins_new(first), 3)))

# ---------------------------------------------------------------- waiting, and out-mining everybody else (section 7; Appendix B, on section 11)
HOURS = 1024 * BLOCK / 3600
show("7",  "1,024 blocks are an hour and three quarters", "%.1f minutes" % (HOURS * 60))
show("B",  "to out-mine all of Bitcoin's miners for that long costs about $1.6 million, at some $49,000 a bitcoin", "$%.2f million" % (BITCOIN * COINS * 49000 / 365.25 / 24 * HOURS / 1e6))
show("B",  "at the same age and the same worth, it would be %s times as much on our chain" % W["five"], "%.1f times" % (at(fine, 17.99)[1] / BITCOIN))

# ---------------------------------------------------------------- electricity (Appendix B, on section 11)
show("B 9", "if every world took all of its coins along when it died, the units would get scarce after some 70 times as long as a world lasts", "%.0f times, until a hundred billion worlds have 10^30 electrons each (a kilogram of them)" % math.log(2**236 / (1e11 * 1e30)))
show("B 11", "at Bitcoin's age and worth, ours could use up to %s times as much electricity, if its miners spend as large a part of their pay on it" % W["watts"], "%.1f times" % (at(fine, 17.99)[1] / BITCOIN))
show("B 11", "in the long run it would be less than a fifth of what Bitcoin uses today", pct(full[-1][1] / BITCOIN, 0))

# ---------------------------------------------------------------- sizes (sections 2, 4, 8 and 11)
PAYMENTS = 1964e9 / YEAR                      # payments without cash a second on Earth in 2025 (Capgemini)
SLH, LMS = 7856, [4 + (4 + 32 * 68) + 4 + 32 * height for height in (10, 20)]    # bytes: SLH-DSA-SHAKE-128s (FIPS 205), and LMS with 32-byte hashes, w = 4 and trees of height 10 or 20 (RFC 8554)
show("2",  "all of Earth's cashless payments: some 62,000 a second", "%.0f" % PAYMENTS)
show("4, 8", "signatures are 40 to 120 times as large as Bitcoin's 64 bytes, and the second kind takes about a third of the first", "%.0f or %.0f, and %.0f times; %s or %s" % (LMS[0] / 64, LMS[1] / 64, SLH / 64, pct(LMS[0] / SLH, 0), pct(LMS[1] / SLH, 0)))

# ---------------------------------------------------------------- distances (section 9, Appendix B)
light = lambda km: km / (C / 1000) / 60       # minutes
MARS  = [54.6e6, 257e6, 401e6]                # kilometers: nearest, on average, farthest
PLUTO = 5.06 * 60                             # minutes of light, December 2026
SMALL = 140 * BLOCK / 60                      # minutes until a small payment is safe while the currency is small (Table B3)
show("9",  "between 60 and 440 blocks follow before Mars can answer", ", ".join("%.0f" % (2 * light(km) * 60 / BLOCK) for km in (MARS[0], MARS[2])))
show("9",  "a small sum gets to Mars in about 28 minutes on average, and to Pluto in five hours (Figure 4)", "%.0f minutes, %.1f hours" % (SMALL + light(MARS[1]), (SMALL + PLUTO) / 60))
show("9",  "from the nearest star beyond the Sun (4.25 light-years), an answer takes more than eight years", "%.1f years" % (2 * 4.2465))
show("9",  "deals reach no farther than 13 light-years, and heartbeats 26", "%.1f and %.1f" % (T / 2, T))
show("9",  "twice the reach covers eight times as many stars", "%d" % 2**3)
FAR = 100000 / T                              # steps of 26 light-years from the far side of our galaxy
show("9",  "from the far side of our galaxy, the way home leads through almost 4,000 ledgers. If one in a thousand has failed, it is closed in 98 cases out of 100", "%.0f; %s" % (FAR, pct(1 - 0.999 ** FAR, 0)))
show("B",  "with half of the miners of a shared chain on Pluto, a payment takes ten crossings of the light: about two days", "%.1f days" % (10 * PLUTO / 60 / 24))

print("%-5s | %-98s | %s" % ("sect.", "the paper says", "this program gets"))
print("-" * 165)
for section, says, value in rows: print("%-5s | %-98s | %s" % (section, says, value))
print("""
Not done again here:
 - from bigger simulations of ours (simulation_checks.py): how many blocks go stale, how many payments a second the chain could carry with the internet
   lines that homes have today, how long to wait until a payment is safe (7, Table B3), what a slow line costs a miner, that two worlds whose miners share a
   chain need about ten crossings of the light (B), and how far cheats could move the size of blocks (B)
 - from another simulation (block_time.py): why a block comes every six seconds (4, S)
 - from public data (silent_bitcoins.py): how long bitcoins stay silent before they move (6)
 - from a catalog of stars (star_network.py): how many star systems hang together at 6 and at 13 light-years (6, Table 4)
 - from programs of their own: what miners on other worlds earn from new coins (new_coins.py: 9, B), boxes and heartbeats (boxes.py: 9),
   the four numbers of the near misses (near_misses.py: S), and the money rules (money_ref.py, slow_model.py, test_money.py: S)
 - from reading alone: how many of nine proof systems had a flaw (7), and everything with a source beside it""")
