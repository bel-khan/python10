from collections.abc import Callable


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def combined(target: str, power: int) -> tuple:
        return (spell1(target, power), spell2(target, power))
    return combined


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def amplified(target: str, power: int) -> str:
        return base_spell(target, power * multiplier)
    return amplified


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def cast(target: str, power: int) -> str:
        if condition(target, power):
            return spell(target, power)
        return "Spell fizzled"
    return cast


def spell_sequence(spells: list[Callable]) -> Callable:
    def sequence(target: str, power: int) -> list:
        return [spell(target, power) for spell in spells]
    return sequence


def fireball(target: str, power: int) -> str:
    return f"Fireball hits {target} for {power} damage"


def heal(target: str, power: int) -> str:
    return f"Heal restores {target} for {power} HP"


def lightning(target: str, power: int) -> str:
    return f"Lightning strikes {target} for {power} damage"


if __name__ == "__main__":
    print("Testing spell combiner...")
    combined = spell_combiner(fireball, heal)
    result = combined("Dragon", 10)
    r1 = result[0].split(" for ")[0]
    r2 = "Heals " + result[1].split("Heal restores ")[1].split(" for ")[0]
    print(f"Combined spell result: {r1}, {r2}")

    print("Testing power amplifier...")
    base_power = 10
    multiplier = 3
    mega_fireball = power_amplifier(fireball, multiplier)
    amplified_result = mega_fireball("Dragon", base_power)
    amplified_power = base_power * multiplier
    print(f"Original: {base_power}, Amplified: {amplified_power}")

    conditional_caster(lambda t, p: p >= 50, fireball)
    spell_sequence([fireball, heal, lightning])
