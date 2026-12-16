export LOKY_MAX_CPU_COUNT=4
R="python run_experiments.py --tag _calibrated"
$R --datasets D5 --test-size 0.1 --seeds 8 6
$R --datasets D5 --test-size 0.15 --seeds 14
$R --datasets D6 --test-size 0.15 --seeds 22
$R --datasets D6 --test-size 0.25 --seeds 16
$R --datasets D6 --test-size 0.1 --seeds 8
$R --datasets D7 --test-size 0.1 --seeds 0
# D6 : 6 seeds avec la classe positive de l'article (« non malade »)
python run_experiments.py --datasets D6 --seeds 0 1 2 3 4 42
# D16 : calibrage puis grilles complètes
python calibrate_protocol.py --datasets D16 --seeds 30 --test-sizes 0.1 0.15 0.2 0.25 0.3 --objective shortfall --jobs 4
echo LIVER_DONE
