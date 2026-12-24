"""Second check, written by another agent from the paper and the workbooks before it opened code/run.py. It imports nothing from code/.
Value added by double deflation less share-weighted capital and labor input, in place of TFP growth over the value-added share;
then other ways to take the shares, and other ways to measure nonfarm growth.
usage: python3 -I test/second_check.py   (reads inputs/, writes out/second_check.txt)"""
import math, os, openpyxl
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S, IX, BN, PC = ["511", "518-519", "5415"], "Index (2017=100)", "Billions of current dollars", "% Change from previous year"
def load(folder, name, codes):
    d = {}
    for r in openpyxl.load_workbook(f"{H}/inputs/{folder}/{name}.xlsx", read_only=True)["MachineReadable"].iter_rows(min_row=2, values_only=True):
        if str(r[0]) in codes and isinstance(r[6], (int, float)):
            k = (str(r[0]), r[3], r[4], int(r[5])); assert k not in d and r[2] == "All workers"; d[k] = float(r[6])
    return d
out = []; say = lambda s: (out.append(s), print(s))
for folder, label in (("r2025b", "19 December 2025"), ("r2025mar", "21 March 2025"), ("r2026nov", "20 November 2026")):
    k = load(folder, "major-industry-total-factor-productivity-klems", S); m = load(folder, "total-factor-productivity-major-sectors", ["XG", "PG"])
    end = min(2024, max(y for *_, y in k)); q = lambda n, c, y: k[n, c, BN, y]; g = lambda n, c, y: math.log(k[n, c, IX, y] / k[n, c, IX, y - 1])
    va = lambda n, y: q(n, "Capital costs", y) + q(n, "Labor costs", y); sh = lambda n, y: va(n, y) / q(n, "Sectoral output", y)
    w = lambda n, y: va(n, y) / sum(va(i, y) for i in S); av = lambda f, y: (f(y) + f(y - 1)) / 2
    def dd(n, y):   # growth of real value added less the weighted growth of capital and labor input
        v = (g(n, "Real sectoral output", y) - (1 - av(lambda t: sh(n, t), y)) * g(n, "Intermediate inputs", y)) / av(lambda t: sh(n, t), y)
        a = av(lambda t: q(n, "Capital costs", t) / va(n, t), y); return v - a * g(n, "Capital input", y) - (1 - a) * g(n, "Labor input", y)
    mean = lambda f, a, b: 100 * sum(f(y) for y in range(a + 1, b + 1)) / (b - a)
    nf = lambda a, b, c="XG", s="Total factor productivity": 100 * math.log(m[c, s, IX, b] / m[c, s, IX, a]) / (b - a)
    tfp = lambda n, y: g(n, "Total factor productivity", y)
    def whole(f): return lambda a, b: mean(lambda y: sum(f(n, y) for n in S), a, b)
    def fixed(share): return lambda a, b: sum(mean(lambda y: tfp(n, y), a, b) / share(sh, n, a, b) * share(w, n, a, b) for n in S)
    ways = {"double deflation, two-year mean shares": whole(lambda n, y: dd(n, y) * av(lambda t: w(n, t), y)),
            "shares of the year before": whole(lambda n, y: tfp(n, y) / sh(n, y - 1) * w(n, y - 1)),
            "mean shares of the period": fixed(lambda f, n, a, b: sum(f(n, y) for y in range(a, b + 1)) / (b - a + 1)),
            "mean shares of the first and last year": fixed(lambda f, n, a, b: (f(n, a) + f(n, b)) / 2)}
    if folder == "r2025b":   # the two wrong versions that pass the 4 percent band
        ways["wrong version, plain mean of the three industries"] = whole(lambda n, y: dd(n, y) / 3)
        ways["wrong version, without 5415"] = whole(lambda n, y: 0 if n == "5415" else dd(n, y) * av(lambda t: va(n, t) / (va("511", t) + va("518-519", t)), y))
    say(f"== Release of {label}, industries to {end}")
    for name, f in ways.items():
        s1, s2 = f(2012, 2017), f(2017, end); a = (s2 - nf(2017, end)) - (s1 - nf(2012, 2017))
        say(f"{name}: software TFP {s1:.3f} and {s2:.3f}; gain in the advantage {a:.3f}; estimate {.15 * a + .15 / .6 * a:.4f}")
    for c, nm in (("XG", "private nonfarm business"), ("PG", "private business")):
        for s in ("Total factor productivity", "Labor productivity"):
            cp = 100 * ((m[c, s, IX, 2017] / m[c, s, IX, 2012]) ** .2 - 1); pc = sum(m[c, s, PC, y] for y in range(2013, 2018)) / 5
            say(f"{nm}, {s.lower()}, 2012-2017: log {nf(2012, 2017, c, s):.3f}, compound {cp:.3f}, mean of the yearly changes {pc:.3f}")
open(f"{H}/out/second_check.txt", "w").write("\n".join(out) + "\n")
