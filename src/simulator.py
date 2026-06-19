import json
import random

class EnchantmentSimulator:

    def __init__(self, dataset_path):
        with open(dataset_path, "r") as f:
            self.data = json.load(f)

    def get_item_enchantments(self, item_type):
        return [
            e for e in self.data
            if e["item_type"].lower() == item_type.lower()
        ]

    def weighted_pick(self, candidates):
        weights = [e["weight"] for e in candidates]
        return random.choices(candidates, weights=weights, k=1)[0]

    def remove_conflicts(self, candidates, selected_name):

        filtered = []

        for enchant in candidates:

            if enchant["enchantment"] == selected_name:
                continue

            conflicts = [
                x.strip()
                for x in enchant["mutual_exclusivity"].split(",")
                if x.strip()
            ]

            if selected_name in conflicts:
                continue

            filtered.append(enchant)

        return filtered

    def random_level(self, enchantment):
        return random.randint(
            1,
            enchantment["max_level"]
        )

    def enchant_item(self, item_type):

        candidates = self.get_item_enchantments(item_type)

        if not candidates:
            return []

        result = []

        probability = 0.5

        selected = self.weighted_pick(candidates)

        result.append({
            "name": selected["enchantment"],
            "level": self.random_level(selected)
        })

        candidates = self.remove_conflicts(
            candidates,
            selected["enchantment"]
        )

        while candidates and random.random() < probability:

            selected = self.weighted_pick(candidates)

            result.append({
                "name": selected["enchantment"],
                "level": self.random_level(selected)
            })

            candidates = self.remove_conflicts(
                candidates,
                selected["enchantment"]
            )

            probability /= 2

        return result