"""From the BLS productivity accounts to the paper's central estimate for the United States.
usage: python3 code/run.py            (reads inputs/<release>/, writes out/)"""
import csv, math, os, sys
import openpyxl
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from steady_state import effects, table4
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IND, SEC = "major-industry-total-factor-productivity-klems.xlsx", "total-factor-productivity-major-sectors.xlsx"
SOFT = ["511", "518-519", "5415"]
P1, P2 = (2012, 2017), (2017, 2024)
MAIN, LABEL = "r2025b", {"r2025mar": "21 March 2025", "r2025b": "19 December 2025", "r2026nov": "20 November 2026"}

def read(path, codes):
    """{(code, measure, unit): {year: value}} from the sheet MachineReadable; and the release line"""
    wb = openpyxl.load_workbook(path, read_only=True); d = {}
    for r in wb["MachineReadable"].iter_rows(min_row=2, values_only=True):
        if r[0] is None or str(r[0]) not in codes: continue
        try: v = float(r[6])
        except (TypeError, ValueError): continue
        d.setdefault((str(r[0]), r[3], r[4]), {})[int(r[5])] = v
    rel = next(wb["Annual"].iter_rows(min_row=2, max_row=2, values_only=True))[0]
    return d, rel

IDX, USD = "Index (2017=100)", "Billions of current dollars"
rate = lambda s, p: 100 * math.log(s[p[1]] / s[p[0]]) / (p[1] - p[0])

class Release:
    def __init__(self, folder):
        for n in (IND, SEC):
            if not os.path.exists(f"{H}/inputs/{folder}/{n}"): raise SystemExit(f"missing: inputs/{folder}/{n}. README.md says where to get it.")
        self.ind, self.rel = read(f"{H}/inputs/{folder}/{IND}", SOFT + ["51"])
        self.sec, rel2 = read(f"{H}/inputs/{folder}/{SEC}", ["XG"])
        assert self.rel == rel2, (self.rel, rel2)
        self.last = max(self.ind["511", "Total factor productivity", IDX])
    def va(self, c, y):
        return self.ind[c, "Capital costs", USD][y] + self.ind[c, "Labor costs", USD][y]
    def dtfp(self, c, y, basis="va"):
        """log change of TFP from y-1 to y, in percent"""
        t = self.ind[c, "Total factor productivity", IDX]; g = 100 * math.log(t[y] / t[y - 1])
        if basis == "output": return g
        out = self.ind[c, "Sectoral output", USD]
        return g / ((self.va(c, y) / out[y] + self.va(c, y - 1) / out[y - 1]) / 2)
    def soft(self, p, codes=SOFT, basis="va", plain=False):
        """mean yearly growth of the group, value-added weights (mean of the two years)"""
        tot = 0
        for y in range(p[0] + 1, p[1] + 1):
            w = {c: (self.va(c, y) / sum(self.va(k, y) for k in codes) + self.va(c, y - 1) / sum(self.va(k, y - 1) for k in codes)) / 2 for c in codes}
            if plain: w = {c: 1 / len(codes) for c in codes}
            tot += sum(w[c] * self.dtfp(c, y, basis) for c in codes)
        return tot / (p[1] - p[0])
    def share(self, p):
        """software industries' share of nonfarm value added: mean over the years of the two-year mean shares"""
        n = self.sec["XG", "Value-added output", USD]; s = lambda y: sum(self.va(c, y) for c in SOFT) / n[y]
        return sum((s(y) + s(y - 1)) / 2 for y in range(p[0] + 1, p[1] + 1)) / (p[1] - p[0])
    def nonfarm(self, p, m="Total factor productivity"): return rate(self.sec["XG", m, IDX], p)
    def advantage(self, p2=P2, **k):
        return (self.soft(p2, **k) - self.nonfarm(p2)) - (self.soft(P1, **k) - self.nonfarm(P1))

def main():
    T = []; say = lambda *a: T.append(" ".join(str(x) for x in a))
    t4 = table4(); bad = [r for r in t4 if r[4] != r[5]]
    with open(f"{H}/out/table4.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["production_share", "labor_share", "effect", "advantage", "ours", "printed"]); w.writerows(t4)
    say(f"Formula: {len(t4) - len(bad)} of {len(t4)} printed values (Table 4 and footnote 17) reproduced", bad or "")
    rows = []
    for k in ("r2025b", "r2026nov", "r2025mar"):
        R = Release(k); p2 = (2017, min(2024, R.last)); say(f"\n== Release of {LABEL[k]}: {R.rel.split(';')[0]}; industries to {R.last}")
        assert LABEL[k].split()[1] in R.rel and LABEL[k].split()[2] in R.rel
        gap = max(abs(R.va(c, y) + R.ind[c, "Intermediate inputs costs", USD][y] - R.ind[c, "Sectoral output", USD][y]) for c in SOFT for y in range(2012, p2[1] + 1))
        say(f"capital + labor + intermediate costs less sectoral output, largest gap: {gap:.3f} billion dollars")
        g1, g2, n1, n2 = R.soft(P1), R.soft(p2), R.nonfarm(P1), R.nonfarm(p2); a = (g2 - n2) - (g1 - n1)
        s1, s2 = R.share(P1), R.share(p2)
        gate = "passed" if abs(s1 - .052) <= .01 and abs(s2 - .063) <= .01 else "MISSED"
        say(f"software share of nonfarm value added {s1:.4f} and {s2:.4f} (printed .052 and .063): gate {gate}")
        say(f"software TFP growth, value-added basis {g1:.3f} and {g2:.3f} (printed 2.5 and 5.6)")
        for c in SOFT: say(f"   {c}: {R.soft(P1, [c]):.3f} and {R.soft(p2, [c]):.3f}")
        say(f"nonfarm TFP growth {n1:.3f} and {n2:.3f} (printed .4 and .9); labor productivity {R.nonfarm(P1, 'Labor productivity'):.3f} and {R.nonfarm(p2, 'Labor productivity'):.3f} (printed .8 and 2.0)")
        say(f"software contribution {s1 * g1:.3f} and {s2 * g2:.3f} (printed .13 and .35)")
        say(f"advantage {g1 - n1:.3f} and {g2 - n2:.3f}, difference {a:.3f} (printed 2.1, 4.7 and 2.6)")
        pr, us, tot = effects(.15, a); say(f"estimate {tot:.4f} = production {pr:.4f} + use {us:.4f} (printed 1.00)")
        rows.append((LABEL[k], f"2017-{p2[1]}", s1, s2, g1, g2, n1, n2, a, tot))
        if k == MAIN:
            assert p2 == P2
            W = {"W1 sectoral-output TFP, not converted": R.advantage(basis="output"), "W2 nonfarm business not subtracted": g2 - g1, "W3 advantage of 2017-2024 alone": g2 - n2,
                 "W4 plain mean of the industries": R.advantage(plain=True), "W5 without 5415": R.advantage(codes=["511", "518-519"]), "W6 whole information sector": R.advantage(codes=["51"])}
            passed = []
            for n, x in W.items():
                t = effects(.15, x)[2]; ok = .96 <= t <= 1.04; passed += [n] if ok else []; say(f"   {n}: advantage {x:.3f}, estimate {t:.3f}{' INSIDE THE BAND' if ok else ''}")
            band = .96 <= tot <= 1.04; need = bool(passed); rounds = round(tot, 2) == 1
            say(f"VERDICT: estimate {tot:.4f}; within 4 percent {band}; wrong versions inside the band {len(passed)}, so rounding to 1.00 is {'needed' if need else 'not needed'} ({rounds}); match {gate == 'passed' and band and (rounds or not need)}")
            say(f"other calculations: the printed rates {effects(.15, 2.6)[2]:.3f}; the printed software rates with our nonfarm rates {effects(.15, (5.6 - n2) - (2.5 - n1))[2]:.3f}")
    R = Release("r2025mar"); p3 = (2017, 2023)
    a = (R.soft(p3) - R.nonfarm(P2)) - (R.soft(P1) - R.nonfarm(P1))
    say(f"\n== Added after the result was known: release of 21 March 2025, software industries to 2023 and nonfarm business to 2024")
    say(f"nonfarm TFP growth 2017-2024 {R.nonfarm(P2):.3f} (printed .9), labor productivity {R.nonfarm(P2, 'Labor productivity'):.3f} (printed 2.0); advantage {a:.3f}, estimate {effects(.15, a)[2]:.3f}")
    with open(f"{H}/out/results.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow("release,second_period,share_2012_17,share_second,software_tfp_2012_17,software_tfp_second,nonfarm_tfp_2012_17,nonfarm_tfp_second,advantage_gain,estimate".split(","))
        w.writerows([[x if isinstance(x, str) else f"{x:.6f}" for x in r] for r in rows])
    open(f"{H}/out/checks.txt", "w").write("\n".join(T) + "\n"); print("\n".join(T))
if __name__ == "__main__": main()
