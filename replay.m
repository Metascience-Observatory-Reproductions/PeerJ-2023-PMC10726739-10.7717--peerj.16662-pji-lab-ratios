% Regenerate the nine numeric clinical columns of the supplementary spreadsheet
% peerj-11-16662-s001.xlsx (Ji, Liu & Lin 2023, PeerJ 11:e16662) and compare every cell with the
% published value. Runs in MATLAB and in GNU Octave.
%
% In MATLAB this is the whole recipe (one program, seeded once). mean and SD are the
% "mean +- SD" printed in Table 1 (Age, BMI) and Table 2 (laboratory indicators) of the paper:
%   rng(0); randn(821,1);
%   Age_inf = 63.98 + 12.26*randn(10,1);   BMI_inf = 24.38 + 2.76*randn(10,1);
%   BMI_non = 24.89 + 2.86*randn(180,1);   Age_non = 63.10 + 12.75*randn(180,1);
%   then CRP, ESR, FIB, ALB, GLO, AFR, CAGR: 10 draws each for the Infection group, then
%   180 draws each for the Non-infection group, in that order (see BLOCKS below).
% It also checks that MATLAB's randn gives the values stored in matlab_randn_seed0.csv.
% Octave's randn uses a different transform from MATLAB's, so under Octave the randn values are
% read from matlab_randn_seed0.csv (exported from MATLAB R2026b).

e = dlmread('matlab_randn_seed0.csv', ',', 1, 0);
if exist('OCTAVE_VERSION', 'builtin')
  z = e(1:2531, 2);
  src = 'Octave: randn values read from matlab_randn_seed0.csv';
else
  rng(0);
  z = randn(2531, 1);
  fprintf('MATLAB randn equals matlab_randn_seed0.csv values 1-2531: %d\n', isequal(z, e(1:2531, 2)));
  src = 'MATLAB: rng(0); randn';
end

% published values: group, then columns Age, BMI, CRP, ESR, FIB, ALB, GLO, AFR, CAGR
fid = fopen('peerj-11-16662-s001.csv', 'r');
fgetl(fid);                                    % header
grp = {}; P = [];
while true
  ln = fgetl(fid);
  if ~ischar(ln), break; end
  f = strsplit(ln, ',');
  grp{end+1, 1} = f{1};
  P(end+1, :) = str2double(f([3 5 7 8 9 10 11 12 13]));
end
fclose(fid);
inf = strcmp(grp, 'Infection group');

names = {'Age', 'Body Mass Index(kg/m2)', 'CRP (mg/L)', 'ESR (mm/h)', 'FIB (g/L)', 'ALB (g/L)', 'GLO (g/L)', 'AFR', 'CAGR'};
digs  = [0 2 1 1 1 1 1 1 1];
% BLOCKS: group (1 = infection), column index in names, 0-based start in the stream, n, mean, SD
B = [1 1  821  10 63.98 12.26;  1 2  831  10 24.38  2.76;
     0 2  841 180 24.89  2.86;  0 1 1021 180 63.10 12.75;
     1 3 1201  10 42.65 10.54;  1 4 1211  10 54.98 15.09;  1 5 1221 10  5.87  1.57;
     1 6 1231  10 37.08  7.43;  1 7 1241  10 32.76  6.32;  1 8 1251 10  7.94  3.13;
     1 9 1261  10 39.84 14.92;
     0 3 1271 180  8.95  2.65;  0 4 1451 180 22.45  5.61;  0 5 1631 180  3.42  0.87;
     0 6 1811 180 40.79  4.16;  0 7 1991 180 26.05  4.52;  0 8 2171 180 12.96  3.36;
     0 9 2351 180  6.68  1.63];
gname = {'Non-infection group', 'Infection group'};
total = 0; n_all = 0;
for k = 1:size(B, 1)
  g = B(k, 1); c = B(k, 2); s = B(k, 3); n = B(k, 4);
  gen = B(k, 5) + B(k, 6) * z(s+1 : s+n);
  if g, pub = P(inf, c); else, pub = P(~inf, c); end
  d = digs(c);
  good = (abs(round(gen * 10^d) / 10^d - pub) < 1e-9);
  fprintf('%s / %s: %d of %d cells reproduced\n', gname{g + 1}, names{c}, nnz(good), n);
  total = total + nnz(good); n_all = n_all + n;
end
fprintf('(%s)\n', src);
fprintf('\n%d of %d published cells (9 numeric columns of both sheets) reproduced in MATLAB/Octave.\n', total, n_all);
if total ~= n_all
  exit(1);
end
