def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return sorted(artifacts, key=lambda artifact: artifact["power"],
                  reverse=True)


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(filter(lambda mage: mage["power"] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda spell: "* " + spell + " *", spells))


def mage_stats(mages: list[dict]) -> dict:
    max_power = max(mages, key=lambda mage: mage["power"])["power"]
    min_power = min(mages, key=lambda mage: mage["power"])["power"]
    avg_power = round(sum(mage["power"] for mage in mages) / len(mages), 2)

    return {
        "max_power": max_power,
        "min_power": min_power,
        "avg_power": avg_power,
    }


def main() -> None:
    print("Testing artifact sorter...")
    sorted_artifacts = artifact_sorter([
        {
            "name": "Staff",
            "power": 92,
            "type": "Fire"
        },
        {
            "name": "Orb",
            "power": 85,
            "type": "Crystal"
        }
    ])
    print(f"{sorted_artifacts[0]['type']} {sorted_artifacts[0]['name']} "
          f"({sorted_artifacts[0]['power']} power) comes before "
          f"{sorted_artifacts[1]['type']} {sorted_artifacts[1]['name']} "
          f"({sorted_artifacts[1]['power']} power)")

    print("\nTesting spell transformer...")
    transformed_spells = spell_transformer([
        "fireball",
        "heal",
        "shield"
    ])
    for spell in transformed_spells:
        print(spell, end=" ")
    print()

    print("\nTesting power filter...")
    strong_mages = power_filter([
        {"name": "Asha", "power": 50, "element": "fire"},
        {"name": "Borin", "power": 75, "element": "earth"},
        {"name": "Cira", "power": 60, "element": "ice"},
    ], 60)
    for mage in strong_mages:
        print(f"{mage['name']}: {mage['power']}")

    print("\nTesting mage stats...")
    stats = mage_stats([
        {"name": "Asha", "power": 50, "element": "fire"},
        {"name": "Borin", "power": 75, "element": "earth"},
        {"name": "Cira", "power": 60, "element": "ice"},
    ])
    print(stats)


if __name__ == "__main__":
    main()
