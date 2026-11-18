# Reproducing data in "Diagnostic value of albumin/fibrinogen ratio and C-reactive protein/albumin/globulin ratio for periprosthetic joint infection: a retrospective study" with a random number generator

## Summary

- **What is reproduced.** 1,710 cells of the supplementary spreadsheet `peerj-11-16662-s001.xlsx` ("Raw Data"), to every printed digit: nine numeric columns (Age, Body Mass Index, CRP, ESR, FIB, ALB, GLO, AFR, CAGR) for the 10 patients of the Infection group and the 180 of the Non-infection group.
- **The recipe.** One MATLAB program seeded with `rng(0)`: each column is `mean + SD*randn(n,1)`, drawn in order from one stream. The mean and SD are the "mean ± SD" the paper prints in its Tables 1 and 2.
- **What the paper says.** The values are "clinical data" from patients' medical records, and AFR and CAGR "were further calculated" from ALB, FIB, CRP and GLO. It does not say that any values were simulated.
- **Supporting observations.** The sheet's own mean and SD differ from the tables' for all 18 columns. Eight of the nine printed t values in Tables 1–2 follow from the tables' mean and SD, not from the sheet. The sheet's AFR and CAGR are not ALB/FIB and CRP/(ALB/GLO).
- **Not reproduced.** Gender and Side (both groups), and the first 821 draws of the stream.

## Paper

Wei Ji, Zemiao Liu, Tao Lin. "Diagnostic value of albumin/fibrinogen ratio and C-reactive protein/albumin/globulin ratio for periprosthetic joint infection: a retrospective study." *PeerJ* 11, e16662 (2023). [doi:10.7717/peerj.16662](https://doi.org/10.7717/peerj.16662) · [Europe PMC](https://europepmc.org/article/PMC/PMC10726739).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The paper compares 10 patients with periprosthetic joint infection (PJI) and 180 without, all from one hospital. The spreadsheet (Supplemental Information 1, "Raw Data") has two sheets, `Infection group` (10 rows) and `Non-infection group` (180 rows), with the columns Num, Age, Gender, Body Mass Index, Side, CRP, ESR, FIB, ALB, GLO, AFR and CAGR. `peerj-11-16662-s001.csv` transcribes both sheets; `paper_tables.csv` transcribes Tables 1–4.

What the paper says about the values:

> "A retrospective analysis was conducted on clinical data collected from 190 patients who had joint replacement surgery" (Abstract, Methods)

> "CRP, ESR, FIB, ALB, and GLO results data of patients who met the inclusion criteria were collected and recorded from the hospital’s electronic medical record system. Value of AFR (ALB/FIB) and CAGR (CRP/(ALB/GLO)) were further calculated." (Lab tests methods)

> "GLO levels were calculated from the ALB levels." (Lab tests methods)

Table 1 ("Comparison of basic information of patients in the two groups") prints mean ± SD for Age and Body mass index; Table 2 ("Comparison of laboratory indicators between the two groups") does so for the seven laboratory columns. Its Data Availability section says:

> "The raw data are available in the Supplemental File."

The paper says nothing about simulated, random or synthetic values.

## Finding

These lines reproduce the nine numeric columns of both sheets in MATLAB:

```matlab
rng(0)
randn(821,1);                                % 821 draws, not matched

% Table 1: Age and Body Mass Index
Age_inf = 63.98 + 12.26*randn(10,1);         % Infection group
BMI_inf = 24.38 +  2.76*randn(10,1);
BMI_non = 24.89 +  2.86*randn(180,1);        % Non-infection group
Age_non = 63.10 + 12.75*randn(180,1);

% Table 2, Infection group (10 patients)
CRP_inf  = 42.65 + 10.54*randn(10,1);
ESR_inf  = 54.98 + 15.09*randn(10,1);
FIB_inf  =  5.87 +  1.57*randn(10,1);
ALB_inf  = 37.08 +  7.43*randn(10,1);
GLO_inf  = 32.76 +  6.32*randn(10,1);
AFR_inf  =  7.94 +  3.13*randn(10,1);
CAGR_inf = 39.84 + 14.92*randn(10,1);

% Table 2, Non-infection group (180 patients)
CRP_non  =  8.95 +  2.65*randn(180,1);
ESR_non  = 22.45 +  5.61*randn(180,1);
FIB_non  =  3.42 +  0.87*randn(180,1);
ALB_non  = 40.79 +  4.16*randn(180,1);
GLO_non  = 26.05 +  4.52*randn(180,1);
AFR_non  = 12.96 +  3.36*randn(180,1);
CAGR_non =  6.68 +  1.63*randn(180,1);

% round each column to the digits the sheet prints (Age 0, BMI 2, the others 1)
Age_inf = round(Age_inf);            Age_non = round(Age_non);
BMI_inf = round(BMI_inf*100)/100;    BMI_non = round(BMI_non*100)/100;
CRP_inf  = round(CRP_inf*10)/10;     CRP_non  = round(CRP_non*10)/10;
ESR_inf  = round(ESR_inf*10)/10;     ESR_non  = round(ESR_non*10)/10;
FIB_inf  = round(FIB_inf*10)/10;     FIB_non  = round(FIB_non*10)/10;
ALB_inf  = round(ALB_inf*10)/10;     ALB_non  = round(ALB_non*10)/10;
GLO_inf  = round(GLO_inf*10)/10;     GLO_non  = round(GLO_non*10)/10;
AFR_inf  = round(AFR_inf*10)/10;     AFR_non  = round(AFR_non*10)/10;
CAGR_inf = round(CAGR_inf*10)/10;    CAGR_non = round(CAGR_non*10)/10;

% the generated columns of the Infection group
disp([Age_inf BMI_inf CRP_inf ESR_inf FIB_inf ALB_inf GLO_inf AFR_inf CAGR_inf])
```

- **Parameters.** Every mean and SD is the one printed in Table 1 or Table 2 for that column and group. With them, each of the 1,710 generated values rounds to the printed value (`replay.py` prints the largest miss per column, at most 1.000 of the rounding half-step). The match is sensitive to those two-decimal values: shifting every mean by 0.01 leaves only 1,387 or 1,380 of the 1,710 cells matching (check 9).
- **Stream positions.** After 821 unmatched draws the columns follow without gaps up to draw 2,531: Infection Age and BMI (10 each), Non-infection BMI and Age (180 each), the seven Infection laboratory columns (10 each, in the order CRP, ESR, FIB, ALB, GLO, AFR, CAGR), then the seven Non-infection ones (180 each, same order). That is the pattern of one program drawing them in turn.
- **Derived columns.** AFR and CAGR are drawn like the other columns, not computed from ALB, FIB, CRP and GLO (check 4).
- **Not described as simulated.** The paper presents the columns as measured patient data.

Run `python replay.py` (NumPy, plus MATLAB's exported `randn` values). It writes `compare.csv` and prints:

```
1710 of 1710 published cells (9 numeric columns of both sheets) reproduced at the printed precision.
```

`replay.m` (MATLAB or GNU Octave) prints the same count.

## Published vs generated values

Five of the nine columns are shown ("generated" is the recipe's output rounded to the printed digits; all pairs are identical); `compare.csv` has all nine, the exact generated values and the differences.

Infection group (all 10 rows):

<table>
  <thead>
    <tr><th rowspan="2">Num</th><th colspan="2">Age</th><th colspan="2">Body Mass Index(kg/m2)</th><th colspan="2">CRP (mg/L)</th><th colspan="2">ALB (g/L)</th><th colspan="2">CAGR</th></tr>
    <tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
  </thead>
  <tbody>
    <tr><td>1</td><td>55</td><td>55</td><td>23.95</td><td>23.95</td><td>32.2</td><td>32.2</td><td>47.7</td><td>47.7</td><td>43.1</td><td>43.1</td></tr>
    <tr><td>2</td><td>65</td><td>65</td><td>25.15</td><td>25.15</td><td>61.8</td><td>61.8</td><td>37.1</td><td>37.1</td><td>80.6</td><td>80.6</td></tr>
    <tr><td>3</td><td>41</td><td>41</td><td>26.15</td><td>26.15</td><td>38.7</td><td>38.7</td><td>42.2</td><td>42.2</td><td>35.4</td><td>35.4</td></tr>
    <tr><td>4</td><td>59</td><td>59</td><td>24.16</td><td>24.16</td><td>27.3</td><td>27.3</td><td>30.7</td><td>30.7</td><td>48.3</td><td>48.3</td></tr>
    <tr><td>5</td><td>57</td><td>57</td><td>25.87</td><td>25.87</td><td>36.1</td><td>36.1</td><td>29.1</td><td>29.1</td><td>63.5</td><td>63.5</td></tr>
    <tr><td>6</td><td>53</td><td>53</td><td>20.9</td><td>20.9</td><td>52.5</td><td>52.5</td><td>36.4</td><td>36.4</td><td>80.6</td><td>80.6</td></tr>
    <tr><td>7</td><td>72</td><td>72</td><td>27.44</td><td>27.44</td><td>53.8</td><td>53.8</td><td>35.2</td><td>35.2</td><td>44.4</td><td>44.4</td></tr>
    <tr><td>8</td><td>55</td><td>55</td><td>21.65</td><td>21.65</td><td>44.3</td><td>44.3</td><td>46</td><td>46</td><td>28</td><td>28</td></tr>
    <tr><td>9</td><td>71</td><td>71</td><td>19.33</td><td>19.33</td><td>45.7</td><td>45.7</td><td>41.6</td><td>41.6</td><td>51.8</td><td>51.8</td></tr>
    <tr><td>10</td><td>76</td><td>76</td><td>28.2</td><td>28.2</td><td>49.3</td><td>49.3</td><td>41.1</td><td>41.1</td><td>20.1</td><td>20.1</td></tr>
  </tbody>
</table>
Non-infection group (rows 1–5 and 180 of 180):

<table>
  <thead>
    <tr><th rowspan="2">Num</th><th colspan="2">Age</th><th colspan="2">Body Mass Index(kg/m2)</th><th colspan="2">CRP (mg/L)</th><th colspan="2">ALB (g/L)</th><th colspan="2">CAGR</th></tr>
    <tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
  </thead>
  <tbody>
    <tr><td>1</td><td>53</td><td>53</td><td>24.71</td><td>24.71</td><td>8.2</td><td>8.2</td><td>43.4</td><td>43.4</td><td>3.9</td><td>3.9</td></tr>
    <tr><td>2</td><td>59</td><td>59</td><td>26.17</td><td>26.17</td><td>9.7</td><td>9.7</td><td>44.4</td><td>44.4</td><td>8.3</td><td>8.3</td></tr>
    <tr><td>3</td><td>61</td><td>61</td><td>23.85</td><td>23.85</td><td>12.9</td><td>12.9</td><td>34.9</td><td>34.9</td><td>5.2</td><td>5.2</td></tr>
    <tr><td>4</td><td>57</td><td>57</td><td>21.97</td><td>21.97</td><td>12.8</td><td>12.8</td><td>41.6</td><td>41.6</td><td>8.7</td><td>8.7</td></tr>
    <tr><td>5</td><td>74</td><td>74</td><td>16.1</td><td>16.1</td><td>8.9</td><td>8.9</td><td>41.6</td><td>41.6</td><td>5.7</td><td>5.7</td></tr>
    <tr><td colspan="11">&hellip;</td></tr>
    <tr><td>180</td><td>80</td><td>80</td><td>25.17</td><td>25.17</td><td>7.4</td><td>7.4</td><td>40.3</td><td>40.3</td><td>8.5</td><td>8.5</td></tr>
  </tbody>
</table>
## Supporting observations (`python checks.py`)

1. **The sheet's mean and SD are not the tables'.** For all 18 columns the mean and SD of the sheet values differ from the printed mean ± SD at two decimals. Examples: Infection Age 60.40 (10.62) in the sheet against 63.98 ± 12.26 in Table 1; Infection ESR SD 22.58 against 15.09; Infection CAGR mean 49.58 against 39.84.
2. **The printed t values follow the tables, not the sheet.** The pooled-variance t from each table row's own mean and SD equals the printed t in 8 of 9 rows (for example CRP 29.938, ESR 15.662, CAGR 28.107). From the sheet values the same tests give 32.168, 13.316 and 28.215, and Age gives -0.811 against the printed 0.213. The exception is GLO: printed 5.652, from the table's mean and SD 4.468.
3. **Table 1 counts match the sheet.** Gender 8/2 and 98/82 and Side 7/3 and 86/94 equal the sheet's counts, and the printed chi-square values (2.508, 1.872) follow from them.
4. **AFR and CAGR are not the stated ratios.** AFR equals ALB/FIB at one decimal in 0 of 10 and 3 of 180 rows, and CAGR equals CRP/(ALB/GLO) in 0 of 10 and 2 of 180 rows. The median gaps are 3.40 and 16.93 (Infection) and 3.22 and 1.59 (Non-infection).
5. **The columns are almost uncorrelated.** In the Non-infection group the largest correlation between any two of the nine columns is 0.177 (CRP and GLO). ALB and GLO give -0.059, although "GLO levels were calculated from the ALB levels".
6. **Table 4 does not come from the sheet.** The sheet gives an AUC of 0.793 for AFR (printed 0.739) and 1.000 for CAGR (printed 0.780). None of the printed sensitivities (88.93, 91.43, 92.68) is a multiple of 1/10, and none of the printed specificities (62.54, 64.65, 81.25) is a multiple of 1/180, the sizes of the two groups.
7. **Table 3 is only partly consistent with itself.** From Beta and SE, the Wald value, OR and confidence limits match for CRP, ALB, GLO, AFR and CAGR but not for ESR and FIB (for FIB, exp(Beta) is 3.540 against the printed 3.142). The printed P differs from the Wald P in 4 rows, for example GLO 0.010 against 0.041.
8. **Gender and Side are not in the stream.** No 180-value window of the 2,531 `randn` values or of the first 20,000 `rand` values of `rng(0)` is separated by any threshold for either column.
9. **The match depends on the printed mean and SD.** Of the 1,710 cells, 1,710 round to the printed value with the table's mean and SD; with every mean shifted by +0.01 or -0.01, 1,387 or 1,380 do; shifted by +0.1, 179 do.

## Not explained

- **Gender and Side** (both sheets): not reproduced (check 8). Their counts equal Table 1 (check 3).
- **The first 821 draws** of the stream, and anything drawn after draw 2,531, match no column of the sheet. They may belong to columns not in the sheet.
- **GLO t value** (printed 5.652) and the Table 3 and Table 4 entries above (checks 2, 6, 7).
- **The study period** is "from January 2017 to December 2022" in the Abstract and "from January 2020 to December 2022" under Research data.

## Open checks

- The MATLAB branch of `replay.m` (`rng(0); randn`) was not run: only the Octave branch, which reads `matlab_randn_seed0.csv`, was. Running `replay.m` in MATLAB should print `MATLAB randn equals matlab_randn_seed0.csv values 1-2531: 1`.
- Whether an earlier version of the data exists (a thesis, preprint or conference paper by these authors) was not searched.
- How the tables' mean ± SD were obtained is not known. They were not computed from the sheet's values (check 1), yet the match needs exactly those two-decimal numbers (check 9).

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.

The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## Technical notes

- **Stream offsets** are 0-based counts of `randn` draws after `rng(0)`; a column at offset *k* takes draws *k*+1 to *k*+*n* (`replay.py` lists them). MATLAB's `randn` is a ziggurat transform of the Mersenne Twister stream with no NumPy equivalent, so `replay.py` reads `matlab_randn_seed0.csv` (the first 2,531 values of `rng(0); randn(2531,1)`, exported from MATLAB R2026b Update 1). `replay.m` calls `randn` itself in MATLAB and checks it against that file; Octave reads the file. The export came from MATLAB 26.2.0.3433840 (R2026b) Update 1 (its manifest); MATLAB is not installed on the machine that assembled this repository, so the MATLAB branch of `replay.m` was not run there (see Open checks).
- **Rounding.** Each generated value is rounded to the digits the sheet prints; trailing zeros are not shown in the sheet (33 for 33.0).
- **How parameters were fixed.** The detector's own fits of each column gave means and SDs within rounding of the tables' values; the replay uses the tables' values as printed.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | peerj-11-16662-s001.xlsx [Infection group], column 'ESR (mm/h)' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1211–1220 | — of 10 |
| F2B1 | peerj-11-16662-s001.xlsx [Non-infection group], column 'Age' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1021–1200 | — of 180 |
| F2B2 | peerj-11-16662-s001.xlsx [Non-infection group], column 'Body Mass Index(kg/m2)' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 841–1020 | — of 180 |
| F2B3 | peerj-11-16662-s001.xlsx [Non-infection group], column 'CRP (mg/L)' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1271–1450 | — of 180 |
| F2B4 | peerj-11-16662-s001.xlsx [Non-infection group], column 'ESR (mm/h)' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1451–1630 | — of 180 |
| F2B5 | peerj-11-16662-s001.xlsx [Non-infection group], column 'FIB (g/L)' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1631–1810 | — of 180 |
| F2B6 | peerj-11-16662-s001.xlsx [Non-infection group], column 'ALB (g/L)' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1811–1990 | — of 180 |
| F2B7 | peerj-11-16662-s001.xlsx [Non-infection group], column 'GLO (g/L)' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1991–2170 | — of 180 |
| F2B8 | peerj-11-16662-s001.xlsx [Non-infection group], column 'AFR' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2171–2350 | — of 180 |
| F2B9 | peerj-11-16662-s001.xlsx [Non-infection group], column 'CAGR' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2351–2530 | — of 180 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `peerj-11-16662-s001.csv` | both sheets of the supplementary spreadsheet (10 + 180 rows) |
| `paper_tables.csv` | Tables 1–4 as printed |
| `replay.py` | regenerates the nine numeric columns and writes `compare.csv`; exits non-zero on any mismatch |
| `replay.m` | the same recipe in MATLAB; also runs in GNU Octave |
| `matlab_randn_seed0.csv` | first 2,531 values of MATLAB `rng(0); randn(2531,1)` (R2026b) |
| `checks.py` | the supporting observations |
| `compare.csv` | published, generated and difference for every reproduced cell |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding statement). "The authors received no funding for this work."
