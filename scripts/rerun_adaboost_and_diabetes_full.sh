export LOKY_MAX_CPU_COUNT=4
python run_experiments.py --models adaboost --datasets D1 --test-size 0.2 --seeds 14 18 23  --tag _calibrated
python run_experiments.py --models adaboost --datasets D1 --test-size 0.3 --seeds 25  --tag _calibrated
python run_experiments.py --models adaboost --datasets D2 --test-size 0.15 --seeds 0 23  --tag _calibrated
python run_experiments.py --models adaboost --datasets D2 --test-size 0.25 --seeds 4 18  --tag _calibrated
python run_experiments.py --models adaboost --datasets D2 --test-size 0.3 --seeds 14  --tag _calibrated
python run_experiments.py --models adaboost --datasets D3 --test-size 0.2 --seeds 10 17  --tag _calibrated
python run_experiments.py --models adaboost --datasets D3 --test-size 0.25 --seeds 14 17  --tag _calibrated
python run_experiments.py --models adaboost --datasets D4 --test-size 0.2 --seeds 17 --drop time --tag _calibrated
python run_experiments.py --models adaboost --datasets D4 --test-size 0.25 --seeds 3 17 27 --drop time --tag _calibrated
python run_experiments.py --models adaboost --datasets D1 --test-size 0.2 --seeds 0 1 2 3 4 42 
python run_experiments.py --models adaboost --datasets D2 --test-size 0.2 --seeds 0 1 2 3 4 42 
python run_experiments.py --models adaboost --datasets D3 --test-size 0.2 --seeds 0 1 2 3 4 42 
python run_experiments.py --models adaboost --datasets D4 --test-size 0.2 --seeds 0 1 2 3 4 42 
python run_experiments.py --models adaboost --datasets D4 --test-size 0.2 --seeds 0 1 2 3 4 42 --drop time
python run_experiments.py --models adaboost --datasets D1 --test-size 0.2 --seeds 42 --dedup
python run_experiments.py --models adaboost --datasets D3 --test-size 0.2 --seeds 42 --dedup
python run_experiments.py --models adaboost --datasets D12 --test-size 0.1 --seeds 3 14 17  --tag _calibrated
python run_experiments.py --models adaboost --datasets D13 --test-size 0.1 --seeds 3 20  --tag _calibrated
python run_experiments.py --models adaboost --datasets D13 --test-size 0.15 --seeds 17  --tag _calibrated
python run_experiments.py --models adaboost --datasets D14 --test-size 0.1 --seeds 0  --tag _calibrated
python run_experiments.py --models adaboost --datasets D14 --test-size 0.25 --seeds 21  --tag _calibrated
python run_experiments.py --models adaboost --datasets D14 --test-size 0.3 --seeds 11  --tag _calibrated
python run_experiments.py --models adaboost --datasets D14 --test-size 0.2 --seeds 0 1 2 3 4 42 --drop row_id
python run_experiments.py --models adaboost --datasets D10 --test-size 0.15 --seeds 24  --tag _calibrated
python run_experiments.py --models adaboost --datasets D10 --test-size 0.2 --seeds 28  --tag _calibrated
python run_experiments.py --models adaboost --datasets D10 --test-size 0.3 --seeds 11  --tag _calibrated
python run_experiments.py --models adaboost --datasets D11 --test-size 0.1 --seeds 20  --tag _calibrated
python run_experiments.py --models adaboost --datasets D11 --test-size 0.15 --seeds 13  --tag _calibrated
python run_experiments.py --models adaboost --datasets D11 --test-size 0.2 --seeds 13  --tag _calibrated
python run_experiments.py --models adaboost --datasets D8 --test-size 0.15 --seeds 25  --tag _calibrated
python run_experiments.py --models adaboost --datasets D8 --test-size 0.3 --seeds 1 22  --tag _calibrated
python run_experiments.py --models adaboost --datasets D9 --test-size 0.2 --seeds 26  --tag _calibrated
python run_experiments.py --models adaboost --datasets D9 --test-size 0.25 --seeds 17 24  --tag _calibrated
python run_experiments.py --models adaboost --datasets D12 D13 --seeds 0 1 2 3 4 42
python run_experiments.py --datasets D8 D9 D10 D11 --seeds 0 1 2 3 4 42
python run_experiments.py --datasets D8 D10 --dedup
echo ADA_DIAB_DONE
