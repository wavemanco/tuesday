# Round 1b cost, from the records (sessions: each stream's result event total_cost_usd; graders: each grade file's model_usage)

| Step | Sessions | Graders | Total | Meter (seven-day) | Points | Approved high |
|---|---:|---:|---:|---|---:|---:|
| Smoke (1b0, 18 scenarios) | (per-scenario totals in l1b/smoke/reprice-1b0.txt) | | $69.57 | 40% to 42% | ~2 | 2.87 |
| Haiku quality (tuesday) | $15.15 | $16.68 | $31.83 | 42% to 43% | ~1 | 2.26 |
| Sonnet quality (both installs) | $243.05 | $37.84 | $280.88 | 44% to 54% | ~10 | 18.00 |
| Opus quality (both installs) | $406.50 | $39.55 | $446.03 | 55% to 67% | ~12 | 20.59 |

Per part (sessions / graders): Haiku tuesday part-2 $6.72/$7.06, part-5 $1.41/$3.28, part-6 $0.68/$1.43, part-7
$6.34/$4.91. Sonnet alone part-2 $43.76/$7.68, part-5 $16.55/$3.58, part-6 $7.97/$1.47, part-7 $52.69/$6.33; Sonnet
tuesday part-2 $42.83/$7.43, part-5 $16.52/$3.40, part-6 $8.17/$1.44, part-7 $54.56/$6.51. Opus alone part-2
$65.09/$7.25, part-5 $26.04/$3.66, part-6 $12.82/$1.73, part-7 $91.75/$7.21; Opus tuesday part-2 $68.72/$7.26, part-5
$27.29/$3.62, part-6 $13.30/$1.67, part-7 $101.49/$7.15. Uncounted: 6 single-turn streams and 2 Haiku turn streams with
no result event (the runtime restart's killed sessions among them). CLI 2.1.332 throughout. Meter readings are whole
percent, so the points are to about 1 point.

Corrected 30 November: each step's meter is its own before and after reading (the first version gave the reading before the next step as Haiku's and Sonnet's end), and the smoke's total is the run records' $69.57.
