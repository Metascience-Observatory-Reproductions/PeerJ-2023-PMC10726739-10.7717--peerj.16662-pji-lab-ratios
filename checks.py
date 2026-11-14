"""Consistency checks on Ji, Liu & Lin (2023), PeerJ 11:e16662, that need no random-number generator.

Inputs: peerj-11-16662-s001.csv (the supplementary spreadsheet, both sheets), paper_tables.csv
(Tables 1-4 as printed), matlab_randn_seed0.csv and numpy's MT19937 (only for check 8).
Run: python checks.py
"""

import csv
import math
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "peerj-11-16662-s001.csv", encoding="utf-8")))
tab = list(csv.DictReader(open(HERE / "paper_tables.csv", encoding="utf-8")))
INF, NON = "Infection group", "Non-infection group"
COLS = ["Age", "Body Mass Index(kg/m2)", "CRP (mg/L)", "ESR (mm/h)", "FIB (g/L)", "ALB (g/L)", "GLO (g/L)", "AFR", "CAGR"]
SHORT = {"Body Mass Index(kg/m2)": "BMI"}
TABLE_ROW = {"Age": ("Table1", "Age (year)"), "Body Mass Index(kg/m2)": ("Table1", "Body mass index (kg/m2)"),
             "CRP (mg/L)": ("Table2", "CRP (mg/L)"), "ESR (mm/h)": ("Table2", "ESR (mm/h)"), "FIB (g/L)": ("Table2", "FIB (g/L)"),
             "ALB (g/L)": ("Table2", "ALB (g/L)"), "GLO (g/L)": ("Table2", "GLO (g/L)"), "AFR": ("Table2", "AFR"), "CAGR": ("Table2", "CAGR")}


def cell(table, row, col_prefix):
    for r in tab:
        if r["table"] == table and r["row"] == row and r["column"].startswith(col_prefix):
            return r["cell_text"]
    raise KeyError((table, row, col_prefix))


def pm(text):
    m, s = text.replace("±", "|").split("|")
    return float(m), float(s)


def vals(grp, col):
    return np.array([float(r[col]) for r in rows if r["Sheet"] == grp])


n_inf, n_non = sum(r["Sheet"] == INF for r in rows), sum(r["Sheet"] == NON for r in rows)
print(f"Sheets: Infection group {n_inf} rows, Non-infection group {n_non} rows")

# ---------------------------------------------------------------------------------------------
print("\n1. Mean (SD) printed in Tables 1-2 against the mean (SD) of the sheet values")
print(f"{'column':14s}{'group':>10s}{'table':>16s}{'sheet':>16s}")
n_equal = 0
for c in COLS:
    t, r = TABLE_ROW[c]
    for grp, pref in ((INF, "Infection"), (NON, "Non-infection")):
        tm, ts = pm(cell(t, r, pref))
        v = vals(grp, c)
        sm, ss = v.mean(), v.std(ddof=1)
        n_equal += (round(sm, 2) == tm) and (round(ss, 2) == ts)
        print(f"{SHORT.get(c, c.split(' ')[0]):14s}{("Infection" if grp == INF else "Non-inf."):>10s}{tm:>10.2f} ({ts:5.2f}){sm:>10.2f} ({ss:5.2f})")
print(f"Columns whose sheet mean and SD both equal the table's at two decimals: {n_equal} of 18")

# ---------------------------------------------------------------------------------------------
print("\n2. Test statistics in Tables 1-2: from the table's own mean and SD, and from the sheet values")
print(f"{'column':8s}{'printed t':>11s}{'t from table mean/SD':>22s}{'t from sheet':>14s}{'printed P':>11s}{'P from table':>14s}")
n_t = 0
for c in COLS:
    t, r = TABLE_ROW[c]
    (m1, s1), (m2, s2) = pm(cell(t, r, "Infection")), pm(cell(t, r, "Non-infection"))
    pt = float(cell(t, r, "t").replace("−", "-"))
    pp = cell(t, r, "P")
    tt = stats.ttest_ind_from_stats(m1, s1, n_inf, m2, s2, n_non, equal_var=True)
    ts_ = stats.ttest_ind(vals(INF, c), vals(NON, c), equal_var=True)
    same = abs(abs(tt.statistic) - abs(pt)) < 0.0015
    n_t += same
    print(f"{SHORT.get(c, c.split(' ')[0]):8s}{pt:>11.3f}{tt.statistic:>22.3f}{ts_.statistic:>14.3f}{pp:>11s}{tt.pvalue:>14.4f}" + ("" if same else "   <- differs"))
print(f"Printed t equals the pooled-variance t from the table's own mean and SD for {n_t} of 9 rows")

# ---------------------------------------------------------------------------------------------
print("\n3. Table 1 counts (Gender, Side) and chi-square against the sheet")
for h, a, b, t, r1, r2 in (("Gender", "Male", "Female", "Table1", "Male", "Female"), ("Side", "Left", "Right", "Table1", "Left", "Right")):
    tb = np.array([[sum(x["Sheet"] == g and x[h] == k for x in rows) for k in (a, b)] for g in (INF, NON)])
    printed = [[int(cell(t, r1, p)), int(cell(t, r2, p))] for p in ("Infection", "Non-infection")]
    c0 = stats.chi2_contingency(tb, correction=False)
    pc = (float(cell(t, r1, "t")), float(cell(t, r1, "P")))
    print(f"{h}: sheet counts {tb.tolist()} (rows: infection, non-infection; columns: {a}, {b}); printed {printed}; "
          f"chi2 {c0[0]:.3f}, P {c0[1]:.3f} (printed {pc[0]}, {pc[1]})")

# ---------------------------------------------------------------------------------------------
print("\n4. AFR = ALB/FIB and CAGR = CRP/(ALB/GLO), as the Methods say they were calculated")
for grp in (INF, NON):
    alb, fib, crp, glo = (vals(grp, c) for c in ("ALB (g/L)", "FIB (g/L)", "CRP (mg/L)", "GLO (g/L)"))
    afr, cagr = vals(grp, "AFR"), vals(grp, "CAGR")
    ca, cc = alb / fib, crp / (alb / glo)
    print(f"{grp}: AFR equals ALB/FIB (rounded to 1 decimal) in {int(np.sum(np.round(ca, 1) == afr))} of {len(afr)} rows "
          f"(correlation {np.corrcoef(ca, afr)[0, 1]:.2f}); CAGR equals CRP/(ALB/GLO) in {int(np.sum(np.round(cc, 1) == cagr))} of {len(cagr)} rows "
          f"(correlation {np.corrcoef(cc, cagr)[0, 1]:.2f})")
    print(f"   median |AFR - ALB/FIB| = {np.median(np.abs(afr - ca)):.2f}, median |CAGR - CRP/(ALB/GLO)| = {np.median(np.abs(cagr - cc)):.2f}")

# ---------------------------------------------------------------------------------------------
print("\n5. Correlations between the nine numeric columns, row by row (Non-infection group, n = 180)")
M = np.array([vals(NON, c) for c in COLS])
C = np.corrcoef(M)
off = np.abs(C - np.eye(len(COLS)))
i, j = np.unravel_index(off.argmax(), off.shape)
print(f"largest |r| between any two columns: {off.max():.3f} ({SHORT.get(COLS[i], COLS[i].split(' ')[0])} vs {SHORT.get(COLS[j], COLS[j].split(' ')[0])}); "
      f"ALB vs GLO r = {C[COLS.index('ALB (g/L)'), COLS.index('GLO (g/L)')]:.3f}, ALB vs FIB r = {C[COLS.index('ALB (g/L)'), COLS.index('FIB (g/L)')]:.3f}, "
      f"CRP vs ESR r = {C[COLS.index('CRP (mg/L)'), COLS.index('ESR (mm/h)')]:.3f}")
print("(The Methods say 'GLO levels were calculated from the ALB levels'; the sheet's GLO is not a function of its ALB.)")

# ---------------------------------------------------------------------------------------------
print("\n6. Table 4 (AUC, sensitivity, specificity) against the sheet")
y = np.r_[np.ones(n_inf), np.zeros(n_non)]
for c in ("AFR", "CAGR"):
    x = np.r_[vals(INF, c), vals(NON, c)]
    u = stats.mannwhitneyu(x[y == 1], x[y == 0]).statistic / (n_inf * n_non)
    printed = float(cell("Table4", c, "AUC"))
    print(f"{c}: AUC from the sheet (area for the direction the paper uses) = {max(u, 1 - u):.3f}; printed {printed}")
poss_sens = {f"{100 * k / n_inf:.2f}" for k in range(n_inf + 1)}
poss_spec = {f"{100 * k / n_non:.2f}" for k in range(n_non + 1)}
for r in ("AFR", "CAGR", "Joint detection"):
    se, sp = cell("Table4", r, "Sensitivity"), cell("Table4", r, "Specificity")
    print(f"{r}: sensitivity {se} {'is' if se in poss_sens else 'is not'} k/{n_inf}; specificity {sp} {'is' if sp in poss_spec else 'is not'} k/{n_non}")

# ---------------------------------------------------------------------------------------------
print("\n7. Table 3: Wald, OR, 95% CI and P from Beta and SE (tolerances: Wald 2%, OR 0.5%, CI limits 1%, P rounded to 3 decimals)")
bad = 0
for r in ("CRP", "ESR", "FIB", "ALB", "GLO", "AFR", "CAGR"):
    B, S = float(cell("Table3", r, "Beta").replace("−", "-")), float(cell("Table3", r, "SE"))
    W, OR = float(cell("Table3", r, "Ward")), float(cell("Table3", r, "OR"))
    ci = cell("Table3", r, "95%").strip("[]").replace("–", "|").split("|")
    P = cell("Table3", r, "P")
    w, orr = (B / S) ** 2, math.exp(B)
    lo, hi = math.exp(B - 1.96 * S), math.exp(B + 1.96 * S)
    pw = stats.chi2.sf(W, 1)
    flags = []
    flags += [] if abs(w - W) / W < 0.02 else ["Wald"]
    flags += [] if abs(orr - OR) / OR < 0.005 else ["OR"]
    flags += [] if abs(lo - float(ci[0])) / float(ci[0]) < 0.01 and abs(hi - float(ci[1])) / float(ci[1]) < 0.01 else ["CI"]
    flags += [] if round(pw, 3) == float(P) else ["P"]
    bad += bool(flags)
    print(f"{r}: Wald (B/SE)^2 {w:.3f} (printed {W}); exp(B) {orr:.3f} (printed {OR}); CI {lo:.3f}-{hi:.3f} (printed {ci[0]}-{ci[1]}); "
          f"P from Wald {pw:.4f} (printed {P})" + (f"   <- differs: {', '.join(flags)}" if flags else ""))
print(f"rows with a differing entry: {bad} of 7")

# ---------------------------------------------------------------------------------------------
print("\n8. Gender and Side in the Non-infection group: threshold windows of the random streams")
z = np.array([float(r["randn"]) for r in csv.DictReader(open(HERE / "matlab_randn_seed0.csv", encoding="utf-8"))])
u = np.random.RandomState(5489).random_sample(20000)    # MATLAB rand after rng(0)
for h, k in (("Gender", "Male"), ("Side", "Left")):
    yv = np.array([x[h] == k for x in rows if x["Sheet"] == NON])
    n = len(yv)
    found = {}
    for name, s in (("the 2,531 randn values in matlab_randn_seed0.csv", z), ("the first 20,000 rand values (rng(0))", u)):
        hits = 0
        for o in range(0, len(s) - n + 1):
            w = s[o:o + n]
            a, b = w[yv], w[~yv]
            hits += bool(a.max() < b.min() or b.max() < a.min())
        found[name] = hits
    print(f"{h} ({n} rows, {int(yv.sum())} {k}): " + "; ".join(f"{v} of the 180-value windows of {k_} are separated by a threshold" for k_, v in found.items()))

# ---------------------------------------------------------------------------------------------
print("\n9. How sensitive is the match to the printed mean and SD? (compare.csv, exact generated values)")
gen_rows = list(csv.DictReader(open(HERE / "compare.csv", encoding="utf-8")))
DIG = {"Age": 0, "Body Mass Index(kg/m2)": 2}
tot = {"exact": 0, 0.01: 0, -0.01: 0, 0.1: 0}
n_cells = 0
for c in COLS:
    d = DIG.get(c, 1)
    for r in gen_rows:
        g, p = float(r[f"{c}_generated"]), float(r[f"{c}_published"])
        n_cells += 1
        tot["exact"] += round(g, d) == p
        for shift in (0.01, -0.01, 0.1):
            tot[shift] += round(g + shift, d) == p
print(f"cells that round to the printed value: {tot['exact']} of {n_cells} with the printed mean and SD;")
print(f"after shifting every mean by +0.01 / -0.01 / +0.1 (0.01 is one unit of BMI's last digit, a tenth of one in the 1-decimal columns): "
      f"{tot[0.01]} / {tot[-0.01]} / {tot[0.1]} of {n_cells}")
