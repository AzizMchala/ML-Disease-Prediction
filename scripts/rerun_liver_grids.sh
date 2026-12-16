# Foie : mêmes grilles que les autres maladies (profondeur AdaBoost, DT et dagging élargis)
export LOKY_MAX_CPU_COUNT=4
M="--models adaboost decision_tree dagging"
python run_experiments.py $M --datasets D5 D7 --seeds 0 1 2 3 4 42
python run_experiments.py $M --datasets D6 --seeds 0 1 2 3 4 42
python run_experiments.py $M --datasets D6 --dedup --seeds 0 1 2 3 4 42
python run_experiments.py $M --tag _calibrated --datasets D5 --test-size 0.1 --seeds 8 6
python run_experiments.py $M --tag _calibrated --datasets D5 --test-size 0.15 --seeds 14
python run_experiments.py $M --tag _calibrated --datasets D6 --test-size 0.15 --seeds 22
python run_experiments.py $M --tag _calibrated --datasets D6 --test-size 0.25 --seeds 16
python run_experiments.py $M --tag _calibrated --datasets D6 --test-size 0.1 --seeds 8
python run_experiments.py $M --tag _calibrated --datasets D7 --test-size 0.1 --seeds 0
echo LIVER_GRIDS_DONE
