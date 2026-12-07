"""Tivon cancer SIR 2014-2023, Ministry of Health FOI reply (request 587924 / MoH 727411, 07.12.2026), Table 3.
Values hard-coded from the reply. Checks the published 95% CIs with exact Poisson limits, and adds sex-pooled SIRs
(pooled = sum O / sum E; computed here, not published by the Ministry)."""
import sys
from scipy.stats import chi2
sys.stdout.reconfigure(encoding='utf-8')
T = [('כלל הגידולים החודרניים', 'גברים', 360, 421.24, 0.85, 0.77, 0.95), ('כלל הגידולים החודרניים', 'נשים', 451, 459.97, 0.98, 0.89, 1.08),
     ('ריאה', 'גברים', 34, 49.48, 0.69, 0.48, 0.96), ('ריאה', 'נשים', 30, 35.57, 0.84, 0.57, 1.2),
     ('שלפוחית השתן', 'גברים', 44, 44.1, 1.00, 0.72, 1.34), ('שלפוחית השתן', 'נשים', 9, 10.37, 0.87, 0.40, 1.65),
     ('לימפומה שאינה הודג\'קין', 'גברים', 29, 24.55, 1.18, 0.79, 1.70), ('לימפומה שאינה הודג\'קין', 'נשים', 33, 24.01, 1.37, 0.95, 1.93),
     ('לוקמיה', 'גברים', 15, 12.93, 1.16, 0.65, 1.91), ('לוקמיה', 'נשים', 10, 10.23, 0.98, 0.47, 1.80)]


def ci(o, e):
    return chi2.ppf(.025, 2 * o) / 2 / e, chi2.ppf(.975, 2 * (o + 1)) / 2 / e


print('Check of published values (exact Poisson CI):')
bad = 0
for site, sex, o, e, s, lo, hi in T:
    l, h = ci(o, e)
    ok = abs(o / e - s) < 0.006 and abs(l - lo) < 0.006 and abs(h - hi) < 0.006
    bad += not ok
    print(f'{site} {sex}: O={o} E={e} SIR {o/e:.2f} ({l:.2f}-{h:.2f}) published {s} ({lo}-{hi}) {"OK" if ok else "MISMATCH"}')
print('mismatches:', bad)
print('\nSex-pooled (computed here):')
for site in dict.fromkeys(r[0] for r in T):
    o = sum(r[2] for r in T if r[0] == site); e = sum(r[3] for r in T if r[0] == site)
    l, h = ci(o, e)
    print(f'{site}: O={o} E={e:.2f} SIR {o/e:.2f} ({l:.2f}-{h:.2f})')
print('\nTests in table: 10 (5 sites x 2 sexes). Expected false positives at alpha 0.05 if no true effect: 0.5.')
