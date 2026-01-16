# ARI 5001 – Hidden Markov Models Project

This project contains the full experimental pipeline for the **ARI 5001 Principles of AI** Hidden Markov Model (HMM) assignment. It simulates a simple weather-umbrella domain using filtering, smoothing, and Viterbi decoding, runs multiple experiments, and generates a PDF report plus supporting figures/tables.

## Project Structure
- `main.py` – orchestrates all experiments, visualizations, and report generation.
- `experiments.py` – experiment definitions (filter vs smoothing, emission noise, transition dynamics, sequence length, and diagnostic analyses).
- `hmm.py` – core HMM implementation (forward/backward/smoothing/Viterbi/sample generation).
- `generate_report.py` – produces `HMM_Project_Report.pdf` summarizing outcomes.
- `.gitignore` – keeps build artifacts, virtual env, and caches out of git.

## Environment Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install numpy matplotlib reportlab
```

## Running Everything
```bash
./.venv/bin/python main.py
```

The run executes all experiments sequentially, prints key statistics, and writes:
- `HMM_Project_Report.pdf` – concise summary report.
- `belief_evolution.png` – visualization of filtering/smoothing trajectories.
- `experiment_results.png` – figure with all comparative plots.
- `results_table.txt` – formatted text table of numerical results.

## Notes
- `matplotlib` uses the non-interactive `Agg` backend so all plots render headlessly.
- The weather HMM parameters can be modified inside `hmm.py`/`experiments.py` if you wish to explore new regimes.
- Rerun `pip install -r requirements.txt` if you later add one; for now, the manual install steps above cover everything needed.
