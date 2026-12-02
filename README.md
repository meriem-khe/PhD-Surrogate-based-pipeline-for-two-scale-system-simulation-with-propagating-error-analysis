# Surrogate-Based Pipeline for Two-Scale System Simulation

This repository contains the source code for the paper **“Surrogate-based pipeline for two-scale system simulation with propagating error analysis.”** It implements a two-scale simulation pipeline that combines high-fidelity numerical simulation with surrogate models.

## Repository Structure

The repository has two main parts:

1. **Numerical simulation** — Uses the Finite Element Method (FEM) and FEniCS to generate two-scale simulations of a predefined model.
2. **Surrogate-based pipeline** — Uses surrogate models trained on the numerical simulation data to continue the two-scale simulation at lower computational cost.

## Workflow

1. Configure and run the FEniCS/FEM numerical simulations.
2. Generate datasets from the predefined two-scale model.
3. Train surrogate models on the generated simulations.
4. Run the surrogate-based pipeline to continue the simulation more efficiently.
5. Analyze error propagation across scales and pipeline stages.

## Requirements

Specific dependencies depend on the software and scripts in each folder. Typical requirements include:

- FEniCS or FEniCSx for numerical FEM simulations
- Python
- Scientific computing and machine-learning libraries

Install the dependencies described in each folder before running the corresponding code.

## Usage

Clone the repository:

```bash
git clone https://github.com/meriem-khe/PhD-Surrogate-based-pipeline-for-two-scale-system-simulation-with-propagating-error-analysis.git
cd PhD-Surrogate-based-pipeline-for-two-scale-system-simulation-with-propagating-error-analysis
```

Consult the scripts and documentation inside each main folder for its setup and execution instructions.

## Citation

If you use this repository, please cite the associated paper:

> “Surrogate-based pipeline for two-scale system simulation with propagating error analysis.”

## License

No license is currently specified. Please contact the repository owner before using or redistributing the code.
