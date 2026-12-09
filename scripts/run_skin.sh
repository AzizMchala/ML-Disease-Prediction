export LOKY_MAX_CPU_COUNT=4
python run_experiments.py --datasets D16 --seeds 0 1 2 3 4 42
python run_experiments.py --datasets D15 --seeds 42
python run_experiments.py --datasets D15 --drop row_id lesion_id --seeds 42
echo SKIN_DONE
# AdaBoost avec profondeur de l'arbre de base dans la grille
python run_experiments.py --models adaboost --datasets D16 --seeds 0 1 2 3 4 42
python run_experiments.py --models adaboost --datasets D15 --seeds 42
python run_experiments.py --models adaboost --datasets D15 --drop row_id lesion_id --seeds 42
