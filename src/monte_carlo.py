from collections import Counter

def run_monte_carlo(simulator,
                    item_type,
                    trials=100000):

    enchantment_counter = Counter()
    combination_counter = Counter()

    for _ in range(trials):

        result = simulator.enchant_item(item_type)

        names = sorted([
            e["name"]
            for e in result
        ])

        for name in names:
            enchantment_counter[name] += 1

        combination_counter[
            tuple(names)
        ] += 1

    return (
        enchantment_counter,
        combination_counter
    )