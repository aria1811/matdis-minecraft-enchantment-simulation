from simulator import EnchantmentSimulator
from monte_carlo import run_monte_carlo

import csv

# ==================================
# CONFIGURATION
# ==================================

ITEM_TYPE = "Fishing Rod" # You can change this to any item type, e.g., "Bow", "Armor", etc.
TRIALS = 100000

# ==================================
# LOAD DATASET
# ==================================

sim = EnchantmentSimulator(
    "data/minecraft_enchantments_dataset.json"
)

# ==================================
# RUN MONTE CARLO SIMULATION
# ==================================

enchantment_stats, combo_stats = run_monte_carlo(
    sim,
    item_type=ITEM_TYPE,
    trials=TRIALS
)

# ==================================
# DISPLAY RESULTS
# ==================================

print("\nMOST COMMON ENCHANTMENTS\n")

for enchant, count in enchantment_stats.most_common(10):

    probability = count / TRIALS

    print(
        f"{enchant:20}"
        f"{probability:.4f}"
    )

print("\nMOST COMMON COMBINATIONS\n")

for combo, count in combo_stats.most_common(10):

    probability = count / TRIALS

    print(
        combo,
        f"{probability:.4f}"
    )

# ==================================
# SAVE ENCHANTMENT FREQUENCIES
# ==================================

with open(
    f"results/{ITEM_TYPE.lower()}_enchantment_frequency.csv",
    "w",
    newline=""
) as f:

    writer = csv.writer(f)

    writer.writerow([
        "Enchantment",
        "Frequency",
        "Probability"
    ])

    for enchant, count in enchantment_stats.most_common():

        writer.writerow([
            enchant,
            count,
            round(count / TRIALS, 6)
        ])

# ==================================
# SAVE COMBINATION FREQUENCIES
# ==================================

with open(
    f"results/{ITEM_TYPE.lower()}_combination_frequency.csv",
    "w",
    newline=""
) as f:

    writer = csv.writer(f)

    writer.writerow([
        "Combination",
        "Frequency",
        "Probability"
    ])

    for combo, count in combo_stats.most_common():

        writer.writerow([
            ", ".join(combo),
            count,
            round(count / TRIALS, 6)
        ])

print("\nSimulation completed successfully.")
print(f"Results saved to ../results/")