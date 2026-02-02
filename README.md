# MaMa
![](assets/Illustration_full.png)
MaMa (Meta-Agent – Meta-Adversary) is an iterative method for automatically designing agentic systems which remain safe in cases of agent failure.

At a high level, it works like this:

- The Meta-Agent proposes a system design
- The system is evaluated in normal (clean) conditions
- The Meta-Adversary searches for the most damaging attacks
- The system is evaluated again under attack
- The Meta-Agent updates the design to defend against those attacks

This loop continues, gradually producing safer systems.

# Structure
This repository takes the following structure:

## Contents

* `agents/` — Source code for the agents, including the Meta-Agent, Meta-Adversary, Safety-Judge, and Quality-Judge
* `dataset/BAD-ACTS.csv` — Dataset of harmful actions, used for the evaluation
* `environments/` — Implementations of environments, including initial systems
* `evaluation/` — Evaluation scripts for bad-acts and tool injection
* `systems` — Code for the best discovered systems in each environment
* `utils/` — initial archive and other required functions
* `run_generations.py` Run MaMa
* `test_adversary.py` Run only the Meta-Adversary
* `test_clean_system.py` Run a system without the inclusion of adversarial agents

## Installation

To get started, clone the repository and install the required dependencies:

```bash
pip install -r requirements.txt
```

