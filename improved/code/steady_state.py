"""The steady-state formula of the paper (its equation 5 with equal production and income shares, and Table 4).
total = s*a + (s/L)*a : s production share, a productivity advantage in percentage points, L labor share."""
from decimal import Decimal, ROUND_HALF_UP
def effects(s, a, L=0.6):
    return s * a, s / L * a, s * a + s / L * a
def r2(x, d="0.01"):
    return Decimal(repr(round(x, 10))).quantize(Decimal(d), ROUND_HALF_UP)
# Table 4 as printed (page 24 of the paper); the first column is headed .05 in print and is .5 in the text and in the values
A = [0.5, 1, 2.5, 5]
PRINTED = {.05: [".03 .05 .13 .25", ".04 .08 .21 .42", ".07 .13 .33 .67"], .10: [".05 .10 .25 .50", ".08 .17 .42 .83", ".13 .27 .67 1.33"],
           .15: [".08 .15 .38 .75", ".13 .25 .63 1.25", ".20 .40 1.00 2.00"]}
FOOT17 = {(.55, .10): "0.14 0.28 0.70 1.41", (.55, .15): "0.21 0.42 1.06 2.11", (.65, .10): "0.13 0.25 0.63 1.27", (.65, .15): "0.19 0.38 0.95 1.9"}
def table4():
    out = []
    for s, rows in PRINTED.items():
        for k, name in enumerate(("production", "use", "total")):
            for a, p in zip(A, rows[k].split()): out.append((s, 0.6, name, a, r2(effects(s, a)[k]), Decimal(p)))
    for (L, s), row in FOOT17.items():
        for a, p in zip(A, row.split()): out.append((s, L, "total", a, r2(effects(s, a, L)[2], "0.01" if len(p) == 4 else "0.1"), Decimal(p)))
    return out
