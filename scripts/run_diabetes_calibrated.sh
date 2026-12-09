export LOKY_MAX_CPU_COUNT=4
R="python run_experiments.py --tag _calibrated"
$R --datasets D8 --test-size 0.3 --seeds 22 1
$R --datasets D8 --test-size 0.15 --seeds 25
$R --datasets D9 --test-size 0.25 --seeds 24 17
$R --datasets D9 --test-size 0.2 --seeds 26
$R --datasets D10 --test-size 0.15 --seeds 24
$R --datasets D10 --test-size 0.3 --seeds 11
$R --datasets D10 --test-size 0.2 --seeds 28
$R --datasets D11 --test-size 0.1 --seeds 20
$R --datasets D11 --test-size 0.15 --seeds 13
$R --datasets D11 --test-size 0.2 --seeds 13
$R --datasets D2 --test-size 0.15 --seeds 23 0
echo DIAB_DONE
