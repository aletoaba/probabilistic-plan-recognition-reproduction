# Probabilistic Plan Recognition Reproduction

This project reproduces the paper:

> **Probabilistic Plan Recognition Using Off-the-Shelf Classical Planners**  
> Ramírez and Geffner (AAAI 2010)

The implementation uses:
- Python
- PDDL planning domains
- Fast Downward planner
- Bayesian goal recognition

The system performs probabilistic plan recognition by:
1. compiling observations into planning constraints,
2. generating compliant and non-compliant planning problems,
3. solving them using Fast Downward,
4. computing goal probabilities from planning costs.

---

# Project Structure

```text
probabilistic-plan-recognition-reproduction/
│
├── domains/
│   ├── gripper/
│   ├── blocksworld/
│   ├── ferry/
│   ├── logistics/
│   ├── satellite/
│   └── depots/
│
├── downward/
│   └── Fast Downward planner
│
├── outputs/
│   └── generated experiment results
│
├── reports/
│   └── final report
│
├── src/
│   ├── compiler.py
│   ├── planner.py
│   ├── scoring.py
│   └── run_experiments.py
│
├── requirements.txt
└── README.md

# Run All Experiments

To execute the complete probabilistic goal-recognition pipeline across all six planning domains, run:

```bash
python src/run_experiments.py
```

This automatically:
- compiles observations,
- generates modified PDDL files,
- runs Fast Downward,
- computes plan costs,
- computes probabilities,
- saves all experiment outputs.

The script evaluates the following domains automatically:

- gripper
- blocksworld
- ferry
- logistics
- satellite
- depots

Generated outputs are saved inside:

```text
outputs/
```

Including:

```text
gripper_results.txt
blocksworld_results.txt
ferry_results.txt
logistics_results.txt
satellite_results.txt
depots_results.txt
final_results_table.txt
```