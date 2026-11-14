"""Regenerate the nine numeric clinical columns of the supplementary spreadsheet
peerj-11-16662-s001.xlsx (Ji, Liu & Lin 2023, PeerJ 11:e16662) and compare every cell with the
published value.

The recipe is one MATLAB program, seeded once. Each column is `mean + SD*randn(n,1)`, where
mean and SD are the values the paper prints in its Table 1 (age, BMI) and Table 2 (laboratory
indicators), group by group:

    rng(0)
    randn(821,1);                                   % 821 draws, not used by any column
    Age_inf  = 63.98 + 12.26*randn(10,1);           % Infection group
    BMI_inf  = 24.38 +  2.76*randn(10,1);
    BMI_non  = 24.89 +  2.86*randn(180,1);          % Non-infection group
    Age_non  = 63.10 + 12.75*randn(180,1);
    CRP_inf, ESR_inf, FIB_inf, ALB_inf, GLO_inf, AFR_inf, CAGR_inf   (10 draws each, in this order)
    CRP_non, ESR_non, FIB_non, ALB_non, GLO_non, AFR_non, CAGR_non   (180 draws each, same order)
    % each column is then rounded to the digits the sheet prints

(Gender and Side are not reproduced; see README.md.)

MATLAB's `randn` is a ziggurat transform of the Mersenne Twister stream and has no NumPy
equivalent, so its values are read from `matlab_randn_seed0.csv`: the first 2,531 values of
`rng(0); randn(2531,1)`, exported from MATLAB R2026b. `replay.m` calls `randn` itself in MATLAB.

Writes compare.csv (published, exact generated value, diff = published - generated) and exits
non-zero unless every cell equals the generated value rounded to the printed digits.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# column, digits printed in the sheet
COLS = [
    ("Age", 0), ("Body Mass Index(kg/m2)", 2), ("CRP (mg/L)", 1), ("ESR (mm/h)", 1), ("FIB (g/L)", 1),
    ("ALB (g/L)", 1), ("GLO (g/L)", 1), ("AFR", 1), ("CAGR", 1),
]
DIGITS = dict(COLS)

# (group, column, 0-based position of the first draw in the randn stream, n, mean, SD)
# mean and SD are the "mean +- SD" printed in Table 1 (Age, BMI) and Table 2 of the paper
BLOCKS = [
    ("Infection group", "Age", 821, 10, 63.98, 12.26),
    ("Infection group", "Body Mass Index(kg/m2)", 831, 10, 24.38, 2.76),
    ("Non-infection group", "Body Mass Index(kg/m2)", 841, 180, 24.89, 2.86),
    ("Non-infection group", "Age", 1021, 180, 63.10, 12.75),
    ("Infection group", "CRP (mg/L)", 1201, 10, 42.65, 10.54),
    ("Infection group", "ESR (mm/h)", 1211, 10, 54.98, 15.09),
    ("Infection group", "FIB (g/L)", 1221, 10, 5.87, 1.57),
    ("Infection group", "ALB (g/L)", 1231, 10, 37.08, 7.43),
    ("Infection group", "GLO (g/L)", 1241, 10, 32.76, 6.32),
    ("Infection group", "AFR", 1251, 10, 7.94, 3.13),
    ("Infection group", "CAGR", 1261, 10, 39.84, 14.92),
    ("Non-infection group", "CRP (mg/L)", 1271, 180, 8.95, 2.65),
    ("Non-infection group", "ESR (mm/h)", 1451, 180, 22.45, 5.61),
    ("Non-infection group", "FIB (g/L)", 1631, 180, 3.42, 0.87),
    ("Non-infection group", "ALB (g/L)", 1811, 180, 40.79, 4.16),
    ("Non-infection group", "GLO (g/L)", 1991, 180, 26.05, 4.52),
    ("Non-infection group", "AFR", 2171, 180, 12.96, 3.36),
    ("Non-infection group", "CAGR", 2351, 180, 6.68, 1.63),
]

z = np.array([float(r["randn"]) for r in csv.DictReader(open(HERE / "matlab_randn_seed0.csv", encoding="utf-8"))])
rows = list(csv.DictReader(open(HERE / "peerj-11-16662-s001.csv", encoding="utf-8")))

gen = {(g, c): mu + sd * z[s:s + n] for g, c, s, n, mu, sd in BLOCKS}

out, ok, count, worst = [], {}, {}, {}
seen = {}
for r in rows:
    grp = r["Sheet"]
    i = seen[grp] = seen.get(grp, -1) + 1
    rec = {"Sheet": grp, "Num": r["Num"]}
    for col, dig in COLS:
        text, val = r[col], float(gen[(grp, col)][i])
        pub = float(text)
        half = 0.5 * 10.0 ** (-dig)
        good = abs(pub - val) <= half * (1 + 1e-9) and round(val, dig) == pub
        d = pub - val
        rec.update({f"{col}_published": text, f"{col}_generated": repr(val), f"{col}_diff": "0" if d == 0 else f"{d:.2e}"})
        ok[(grp, col)] = ok.get((grp, col), 0) + good
        count[(grp, col)] = count.get((grp, col), 0) + 1
        worst[(grp, col)] = max(worst.get((grp, col), 0.0), abs(d) / half)
    out.append(rec)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

total = n_all = 0
for g, c, s, n, mu, sd in BLOCKS:
    k = (g, c)
    assert count[k] == n, (k, count[k], n)
    print(f"{g} / {c}: {ok[k]} of {n} cells reproduced (randn values {s + 1}-{s + n}, {mu:.2f} + {sd:.2f}*randn; "
          f"largest miss {worst[k]:.3f} of the rounding half-step)")
    total += ok[k]
    n_all += n
print(f"\n{total} of {n_all} published cells (9 numeric columns of both sheets) reproduced at the printed precision.")
sys.exit(0 if total == n_all else 1)
