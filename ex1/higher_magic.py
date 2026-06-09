from collections.abc import Callable


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def combined(*args, **kwargs):
        return spell1(*args, **kwargs), spell2(*args, **kwargs)

    return combined


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def amplified_spell(target: str, power: int) -> str:
        return base_spell(target, power * multiplier)

    return amplified_spell


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def conditional_spell(*args, **kwargs):
        if condition(*args, **kwargs):
            return spell(*args, **kwargs)
        return "Spell fizzled"

    return conditional_spell


def spell_sequence(spells: list[Callable]) -> Callable:
    def sequence(*args, **kwargs):
        return [current_spell(*args, **kwargs) for current_spell in spells]

    return sequence


def main() -> None:
    def fireball(target: str, power: int) -> str:
        return f"Fireball hits {target}"

    def heal_target(target: str, power: int) -> str:
        return f"Heals {target}"

    print("Testing spell combiner...")
    combined_spell = spell_combiner(fireball, heal_target)
    first_result, second_result = combined_spell("Dragon", 10)
    print(f"Combined spell result: {first_result}, {second_result}")

    print("\nTesting power amplifier...")

    def power_spell(target: str, power: int) -> str:
        return f"Original: {power}"

    amplified_spell = power_amplifier(power_spell, 3)
    original_result = power_spell("Dragon", 10)
    amplified_result = amplified_spell("Dragon", 10)
    print(f"{original_result}, Amplified: {amplified_result.split(': ')[1]}")

    print("\nTesting conditional caster...")

    def enough_power(target: str, power: int) -> bool:
        return power >= 10

    conditional_spell = conditional_caster(enough_power, fireball)
    print(conditional_spell("Dragon", 10))
    print(conditional_spell("Dragon", 5))

    print("\nTesting spell sequence...")
    sequence_spell = spell_sequence([fireball, heal_target])
    print(sequence_spell("Dragon", 10))


if __name__ == "__main__":
    main()
