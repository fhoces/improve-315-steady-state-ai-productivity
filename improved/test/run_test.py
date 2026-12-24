"""Made-up accounts with a known answer: value added with constant shares and constant growth, so every step can be done by hand."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "code"))
from run import Release, IDX, USD, P1, P2
from steady_state import effects, table4
R = Release.__new__(Release); R.ind, R.sec = {}, {}
Y = range(2012, 2025)
# value added is half of output; output TFP grows 1 then 3 (511), 2 then 2 (518-519), 0 then 4 (5415) percent a year; value added 100, 200, 100
for c, g1, g2, v in (("511", 1, 3, 100), ("518-519", 2, 2, 200), ("5415", 0, 4, 100)):
    R.ind[c, "Total factor productivity", IDX] = {y: 100 * math.exp((g1 * min(y - 2012, 5) + g2 * max(y - 2017, 0)) / 100) for y in Y}
    R.ind[c, "Capital costs", USD] = {y: v * .4 for y in Y}; R.ind[c, "Labor costs", USD] = {y: v * .6 for y in Y}
    R.ind[c, "Sectoral output", USD] = {y: v * 2 for y in Y}
R.sec["XG", "Value-added output", USD] = {y: 8000 for y in Y}
R.sec["XG", "Total factor productivity", IDX] = {y: 100 * math.exp((.5 * min(y - 2012, 5) + 1 * max(y - 2017, 0)) / 100) for y in Y}
near = lambda a, b: abs(a - b) < 1e-9
# weights 1/4, 1/2, 1/4: output basis 1.25 then 2.75; value-added basis twice that: 2.5 then 5.5
T = {"software TFP 2012-2017": (R.soft(P1), 2.5), "software TFP 2017-2024": (R.soft(P2), 5.5), "output basis": (R.soft(P2, basis="output"), 2.75),
     "plain mean": (R.soft(P2, plain=True), 6.0), "share": (R.share(P2), .05), "nonfarm": (R.nonfarm(P2), 1.0), "advantage gain": (R.advantage(), 2.5), "estimate": (effects(.15, R.advantage())[2], 1.0)}
bad = [k for k, (a, b) in T.items() if not near(a, b)] + [r for r in table4() if r[4] != r[5]]
print(f"{len(T)} made-up cases and {len(table4())} printed values; failed: {bad or 'none'}"); sys.exit(bool(bad))
