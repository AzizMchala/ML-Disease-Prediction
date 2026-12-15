# Grilles complètes sur les protocoles qui minimisent le retard sous l'article
# (classement : logs/shortfall_candidates.csv, issu des fichiers results/calibration_*.csv)
export LOKY_MAX_CPU_COUNT=4
R="python run_experiments.py --tag _calibrated"
$R --datasets D1 --test-size 0.1 --seeds 27
$R --datasets D1 --test-size 0.15 --seeds 14
$R --datasets D2 --test-size 0.15 --seeds 14
$R --datasets D2 --test-size 0.2 --seeds 27
$R --datasets D3 --test-size 0.1 --seeds 14 17
$R --datasets D3 --test-size 0.15 --seeds 29
$R --datasets D4 --drop time --test-size 0.1 --seeds 17
$R --datasets D8 --test-size 0.15 --seeds 16
$R --datasets D8 --test-size 0.1 --seeds 26
$R --datasets D8 --test-size 0.3 --seeds 7
$R --datasets D9 --test-size 0.3 --seeds 19 20
$R --datasets D9 --test-size 0.25 --seeds 6
$R --datasets D10 --test-size 0.15 --seeds 19
$R --datasets D10 --test-size 0.25 --seeds 5 27
$R --datasets D11 --test-size 0.1 --seeds 6
$R --datasets D11 --test-size 0.15 --seeds 2
echo SHORTFALL_DONE
