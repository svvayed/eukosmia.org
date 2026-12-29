"""How many star systems around the Sun hang together in one network, if any two can deal that are close enough? (Eukosmia, draft 0.1, section 6, Table 4)

Two stars can deal at a distance of half the term after which coins begin to decay, because an order has to get there and an answer back.
Run it with:   python3 star_network.py The10pcSample_v2.csv
The catalog is not ours. It is "The 10 parsec sample" by Reyle and others (2021), in the version of 2023, free at https://gruze.org/10pc/
We count the systems within 10 parsecs (32.6 light-years) that hold a star or a white dwarf, and the Sun.
Plain Python 3, no packages. Written by Claude, a model made by Anthropic (December 2026). No person has checked it yet."""
import csv, math, sys

LIGHT_YEARS = 3.261563777                     # in a parsec
T = 2**60 / 1420405751.768 / (365.25 * 86400) # one period of the paper, 25.72 years

catalog = sys.argv[1] if len(sys.argv) > 1 else "The10pcSample_v2.csv"
try: rows = list(csv.DictReader(open(catalog, encoding="utf-8", errors="replace")))
except FileNotFoundError: sys.exit(f"{catalog} is not here. It is the list of all known stars within 10 parsecs, free at https://gruze.org/10pc/. Save it in this folder.")
systems = {}
for r in rows:
    if r["OBJ_CAT"] == "Planet": continue
    try: parallax, ra, dec = float(r["PARALLAX"]), math.radians(float(r["RA"])), math.radians(float(r["DEC"]))
    except ValueError: continue
    error = float(r["PARALLAX_ERROR"] or 99); s = systems.setdefault(r["NB_SYS"], {"error": 1e9, "kinds": set()}); s["kinds"].add(r["OBJ_CAT"])
    if error < s["error"]: s.update(error=error, parallax=parallax, ra=ra, dec=dec)      # the best measurement in each system counts, as in our first paper
points = [(0.0, 0.0, 0.0)]                    # the Sun
for s in systems.values():
    d = 1000 / s["parallax"] * LIGHT_YEARS
    if d <= 10 * LIGHT_YEARS and s["kinds"] - {"BD", "BD?"}:      # not only brown dwarfs
        points.append((d * math.cos(s["dec"]) * math.cos(s["ra"]), d * math.cos(s["dec"]) * math.sin(s["ra"]), d * math.sin(s["dec"])))

def largest(reach):                           # the largest group of systems that are linked by steps of at most `reach` light-years
    boss = list(range(len(points)))
    def top(i):
        while boss[i] != i: boss[i] = boss[boss[i]]; i = boss[i]
        return i
    for i in range(len(points)):
        for j in range(i):
            if math.dist(points[i], points[j]) <= reach: boss[top(i)] = top(j)
    size = {}
    for i in range(len(points)): size[top(i)] = size.get(top(i), 0) + 1
    return max(size.values())

print("%d systems and the Sun" % (len(points) - 1))
for name, term in (("13 years", T / 2), ("26 years", T), ("51 years", 2 * T), ("103 years", 4 * T)):
    print("a term of %-9s: two stars can deal at %4.1f light-years, and %3.0f%% of the systems hang together" % (name, term / 2, 100 * largest(term / 2) / len(points)))
r = 6.0
while largest(r) < len(points) / 2: r += 0.05
print("half of them hang together once deals reach %.1f light-years" % r)
