export LOKY_MAX_CPU_COUNT=4
R="python run_experiments.py --tag _calibrated"
$R --datasets D12 --test-size 0.1 --seeds 17 14 3
$R --datasets D13 --test-size 0.1 --seeds 3 20
$R --datasets D13 --test-size 0.15 --seeds 17
$R --datasets D14 --test-size 0.3 --seeds 11
$R --datasets D14 --test-size 0.1 --seeds 0
$R --datasets D14 --test-size 0.25 --seeds 21
python run_experiments.py --datasets D14 --drop row_id --seeds 0 1 2 3 4 42
echo KIDNEY_DONE
