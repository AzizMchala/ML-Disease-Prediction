export LOKY_MAX_CPU_COUNT=4
python run_experiments.py --models decision_tree dagging --datasets D1 --test-size 0.1 --seeds 27  --tag _calibrated
python run_experiments.py --models decision_tree dagging --datasets D1 --test-size 0.15 --seeds 14  --tag _calibrated
python run_experiments.py --models decision_tree dagging --datasets D1 --test-size 0.2 --seeds 14 18 23  --tag _calibrated
python run_experiments.py --models decision_tree dagging --datasets D1 --test-size 0.3 --seeds 25  --tag _calibrated
python run_experiments.py --models decision_tree dagging --datasets D2 --test-size 0.15 --seeds 0 14 23  --tag _calibrated
python run_experiments.py --models decision_tree dagging --datasets D2 --test-size 0.2 --seeds 27  --tag _calibrated
python run_experiments.py --models decision_tree dagging --datasets D2 --test-size 0.25 --seeds 4 18  --tag _calibrated
python run_experiments.py --models decision_tree dagging --datasets D2 --test-size 0.3 --seeds 14  --tag _calibrated
python run_experiments.py --models decision_tree dagging --datasets D3 --test-size 0.1 --seeds 14 17  --tag _calibrated
python run_experiments.py --models decision_tree dagging --datasets D3 --test-size 0.15 --seeds 29  --tag _calibrated
python run_experiments.py --models decision_tree dagging --datasets D3 --test-size 0.2 --seeds 10 17  --tag _calibrated
python run_experiments.py --models decision_tree dagging --datasets D3 --test-size 0.25 --seeds 14 17  --tag _calibrated
python run_experiments.py --models decision_tree dagging --datasets D4 --test-size 0.1 --seeds 17 --drop time --tag _calibrated
python run_experiments.py --models decision_tree dagging --datasets D4 --test-size 0.2 --seeds 17 --drop time --tag _calibrated
python run_experiments.py --models decision_tree dagging --datasets D4 --test-size 0.25 --seeds 3 17 27 --drop time --tag _calibrated
python run_experiments.py --models decision_tree dagging --datasets D1 --test-size 0.2 --seeds 0 1 2 3 4 42 
python run_experiments.py --models decision_tree dagging --datasets D2 --test-size 0.2 --seeds 0 1 2 3 4 42 
python run_experiments.py --models decision_tree dagging --datasets D3 --test-size 0.2 --seeds 0 1 2 3 4 42 
python run_experiments.py --models decision_tree dagging --datasets D4 --test-size 0.2 --seeds 0 1 2 3 4 42 
python run_experiments.py --models decision_tree dagging --datasets D4 --test-size 0.2 --seeds 0 1 2 3 4 42 --drop time
python run_experiments.py --models decision_tree dagging --datasets D1 --test-size 0.2 --seeds 42 --dedup
python run_experiments.py --models decision_tree dagging --datasets D3 --test-size 0.2 --seeds 42 --dedup
python run_experiments.py --models decision_tree dagging --datasets D12 --test-size 0.1 --seeds 3 14 17  --tag _calibrated
python run_experiments.py --models decision_tree dagging --datasets D13 --test-size 0.1 --seeds 3 20  --tag _calibrated
python run_experiments.py --models decision_tree dagging --datasets D13 --test-size 0.15 --seeds 17  --tag _calibrated
python run_experiments.py --models decision_tree dagging --datasets D14 --test-size 0.1 --seeds 0  --tag _calibrated
python run_experiments.py --models decision_tree dagging --datasets D14 --test-size 0.25 --seeds 21  --tag _calibrated
python run_experiments.py --models decision_tree dagging --datasets D14 --test-size 0.3 --seeds 11  --tag _calibrated
python run_experiments.py --models decision_tree dagging --datasets D14 --test-size 0.2 --seeds 0 1 2 3 4 42 --drop row_id
python run_experiments.py --models decision_tree dagging --datasets D10 --test-size 0.15 --seeds 19 24  --tag _calibrated
python run_experiments.py --models decision_tree dagging --datasets D10 --test-size 0.2 --seeds 28  --tag _calibrated
python run_experiments.py --models decision_tree dagging --datasets D10 --test-size 0.25 --seeds 5 27  --tag _calibrated
python run_experiments.py --models decision_tree dagging --datasets D10 --test-size 0.3 --seeds 11  --tag _calibrated
python run_experiments.py --models decision_tree dagging --datasets D11 --test-size 0.1 --seeds 6 20  --tag _calibrated
python run_experiments.py --models decision_tree dagging --datasets D11 --test-size 0.15 --seeds 2 13  --tag _calibrated
python run_experiments.py --models decision_tree dagging --datasets D11 --test-size 0.2 --seeds 13  --tag _calibrated
python run_experiments.py --models decision_tree dagging --datasets D8 --test-size 0.1 --seeds 26  --tag _calibrated
python run_experiments.py --models decision_tree dagging --datasets D8 --test-size 0.15 --seeds 16 25  --tag _calibrated
python run_experiments.py --models decision_tree dagging --datasets D8 --test-size 0.3 --seeds 1 7 22  --tag _calibrated
python run_experiments.py --models decision_tree dagging --datasets D9 --test-size 0.2 --seeds 26  --tag _calibrated
python run_experiments.py --models decision_tree dagging --datasets D9 --test-size 0.25 --seeds 6 17 24  --tag _calibrated
python run_experiments.py --models decision_tree dagging --datasets D9 --test-size 0.3 --seeds 19 20  --tag _calibrated
python run_experiments.py --models decision_tree dagging --datasets D10 --test-size 0.2 --seeds 0 1 2 3 4 42 
python run_experiments.py --models decision_tree dagging --datasets D11 --test-size 0.2 --seeds 0 1 2 3 4 42 
python run_experiments.py --models decision_tree dagging --datasets D8 --test-size 0.2 --seeds 0 1 2 3 4 42 
python run_experiments.py --models decision_tree dagging --datasets D9 --test-size 0.2 --seeds 0 1 2 3 4 42 
python run_experiments.py --models decision_tree dagging --datasets D10 --test-size 0.2 --seeds 42 --dedup
python run_experiments.py --models decision_tree dagging --datasets D8 --test-size 0.2 --seeds 42 --dedup
python run_experiments.py --models decision_tree dagging --datasets D15 --test-size 0.2 --seeds 42 
python run_experiments.py --models decision_tree dagging --datasets D16 --test-size 0.2 --seeds 0 1 2 3 4 42 
python run_experiments.py --models decision_tree dagging --datasets D15 --test-size 0.2 --seeds 42 --drop row_id lesion_id
python run_experiments.py --models decision_tree dagging --datasets D12 D13 --seeds 0 1 2 3 4 42
echo DT_DONE
