# Application of Combinatorics and Probability Theory in Simulating Minecraft Enchantment Mechanics

## Description

This project was developed as part of a Discrete Mathematics course assignment. The objective of this study is to model and simulate Minecraft's enchantment system using concepts from combinatorics, probability theory, weighted random selection, and Monte Carlo simulation.

The simulation uses enchantment weights and compatibility rules obtained from the Minecraft Wiki. A Monte Carlo approach is used to generate a large number of enchantment outcomes and analyze their probability distributions.

## Project Structure

```text
project/
├── data/
│   └── minecraft_enchantments_dataset.json
├── results/
│   ├── bow_combination_frequency.csv
│   ├── bow_enchantment_frequency.csv
│   ├── fishing rod_combination_frequency.csv
│   ├── fishing rod_enchantment_frequency.csv
│   ├── sword_combination_frequency.csv
│   └── sword_enchantment_frequency.csv
├── src/
│   ├── simulator.py
│   ├── monte_carlo.py
│   └── main.py
├── README.md
└── requirements.txt
```

## Features

* Weighted random enchantment selection
* Conflict resolution for mutually exclusive enchantments
* Random enchantment level generation
* Monte Carlo simulation
* Probability distribution analysis
* CSV export for simulation results

## How to Run

1. Install Python 3.
2. Install required libraries:

```bash
pip install -r requirements.txt
```

3. Run the simulation:

```bash
python src/main.py
```

4. Simulation results will be generated in the `results` folder.

## Output Files

The simulation generates:

* `*_enchantment_frequency.csv`
* `*_combination_frequency.csv`

These files contain frequency and probability data obtained from Monte Carlo simulation.

## License

This project was created for educational purposes.
