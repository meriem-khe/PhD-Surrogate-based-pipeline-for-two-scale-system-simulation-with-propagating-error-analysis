# Surrogate-Based Pipeline for Two-Scale System Simulation

This repository contains the source code, the data and results accompanying the paper:

***Surrogate-based pipeline for two-scale system simulation with propagating error analysis.*** 
Khedir Meriem, Hamdad Leila, Frénod Emmanuel, Haddadou Hamid

This repository contains everything needed to inspect and reproduce the work: the finite-element (FEM) simulation that generates the two-scale data, the trained surrogate models of each stage, the full surrogate chain used for continuation, and the figures and tables of the paper.

---
 
## 1. What this work does
 
A short portion of a two-scale simulation is run with the full-order FEM model. Several surrogates are then trained on it at each stage separately, and the chosen ones are chained into one single pipeline to **continue both scales recursively**. This table outlines the characteristics of the pipeline: 
 
| Stage | Surrogate | Predicts |
|---|---|---|
| Macro | [Linear regression, one-step recursive map] | macro variable `A_max` |
| Bridge | Power law `a = c * A^p`, fitted by linear regression in log-log space | coupling amplitude `amp` from `A_max` |
| Micro | Persistence / Linear Regression / linear SVR (with re-anchoring at each episode) | micro response `phi_rms` |
 
The chain is evaluated for three simulated fractions (30, 50 and 70 % of the run) on 30 noisy test realizations, using the scatter index (SI) and the *useful horizon* H\* at error tolerances of 2, 5 and 10 %.
 
Three configurations of the coupling variable are compared:
 
- **Mode 1**: learned bridge model applied to the predicted `A_max` (fully-connected chain)
- **Mode 2**: known law `amp = sqrt(A)` applied to the predicted `A_max`
- **Mode 3**: measured coupling variable taken from the test data (isolates the micro surrogate)
> The test problem is **linear**, and the 30 test realizations differ only by noise. The results establish feasibility and the mechanism of error propagation, not generalization to nonlinear systems.
 
---
 
## 2. Repository structure
 
```
.
├── Numerical_simulation/
│   ├── micro_macro.py              # FEniCS simulation of the two-scale problem
│   ├── macro_data.csv              # CSV outputs of the macroscopic FEM simulation
│   ├── micro_sliding.csv           # CSV outputs of the microscopic FEM simulation
│   ├── plots/                      # generated figures with the simulation results
│   ├── documentation/              # description of the used two-scale model and its equations                     
│   └── ...                         # other results (gif files, ..)
|
│
├── Surrogate_models_based_pipeline/
│   ├── original_db/                 # original simulated microscopic and macroscopic data 
│   ├── Macro_execution/             # for each training fraction: ipynb file, saved models, noisy realizations, metrics ..
│   ├── Bridge/                      # for each fraction: ipynb file, trained models, metrics..
│   ├── micro_execution/             # for each training fraction: ipynb file, saved models, noisy realizations, metrics ..
│   ├── pipeline/                    # full chain: code (.ipynb) and its results
│   ├── plots.ipynb                  # code for generating plots and tables for the paper from the results we obtained
│   ├── noise_no_noise.ipynb         # code for generating plots for the two figures in the 'figures_noise' folder
│   ├── figures_noise/               # generated figures with the corresponding noise variations
│   └── other figures               
│
|
└── README.md
```
 
---
 
## 3. Requirements
 
- Python [3.x]
- Packages: `numpy`, `pandas`, `scikit-learn`, `joblib`, `matplotlib`, `jupyter`
- **FEM part only:** [FEniCS / FEniCSx (dolfinx) version], which is easiest to install with conda or Docker.
---
 
## 4. Reproducing the results

Clone the repository:

```bash
git clone https://github.com/meriem-khe/PhD-Surrogate-based-pipeline-for-two-scale-system-simulation-with-propagating-error-analysis.git
cd PhD-Surrogate-based-pipeline-for-two-scale-system-simulation-with-propagating-error-analysis
```

### Option A: reproduce the paper results from the provided data (recommended)
 
No FEM installation is needed, since the simulation outputs and noise realizations are included.
 
1. Open `Surrogate_models_based_pipeline/pipeline/coupled_chain.ipynb`.
2. Check the paths in the configuration cell (`OUTPUT_DIR`, model files, data files).
3. Run **Kernel -> Restart & Run All**.
This regenerates `coupled_metrics_by_lead.csv`, `coupled_timings.csv`, the figures and the horizon tables of the paper.
 
### Option B: rerun everything from the FEM simulation
 
1. **Simulate**: run `Numerical_simulation/micro_macro.py`. It writes the CSV results to `macro_data.csv` and `micro_sliding.csv`. Details of the model are in `documentation/Macro_Micro models.pdf`.
3. **Generate the noise realizations and train the surrogates**, one stage at a time, for each training fraction (30, 50, 70 %): macro -> bridge -> micro. Notebooks/scripts: `[Macro_execution/...]`, `[Bridge/...]`, `[Micro_execution/...]`. The noise generation protocol is done inside the training notebooks for each training and testing fraction just after the split.
4. **Run the full chain** and evaluate it with the notebook in the `pipeline/` folder.
   
### Main settings
 
| Setting | Value |
|---|---|
| Simulated (training) fractions | 30, 50, 70 % (chronological split) |
| Episode length | 12 micro steps = 1 min |
| Noise realizations | 30 (3 noise levels x 10 replicates) |
| Micro models | Persistence, Linear Regression, linear SVR |
| Re-anchoring | on (every episode restarts from a first-row model of `amp`) |
| Tolerances | 2, 5, 10 % |
| Origin of the continuation | hand-off (episode 0); 10, 20 and 30|
 
---
 
## 5. Metrics
 
At each lead (episode after hand-off) the error is computed against the **noisy test set** and the **noise-free** reference, pooled over the 30 realizations and the 12 micro steps of the episode:
 
- **RMSE** and **Bias**
- **SI** (scatter index) = RMSE / mean(|reference|)
- **H\*(tol)** = first lead where SI exceeds the tolerance; a value marked `>=` is *censored* (the SI never exceeded the tolerance before the end of the run, so H\* is only a lower bound)
The full definitions are in the evaluation protocol of the paper (Section 4.2).
 
---

## 6. Contact
 
Meriem Khedir, m_khedir@esi.dz / meriem.khedir@univ-ubs.fr

Questions and issues are welcome through the GitHub issue tracker.
 



