from dataclasses import dataclass, replace
from functools import partial

from common import dijkstra

BOSS_HP = 51
BOSS_DAMAGE = 9

# name: (cost, instant damage, instant heal, effect timer field, effect duration)
SPELLS = {
    'Magic Missile': (53, 4, 0, None, 0),
    'Drain': (73, 2, 2, None, 0),
    'Shield': (113, 0, 0, 'shield_timer', 6),
    'Poison': (173, 0, 0, 'poison_timer', 6),
    'Recharge': (229, 0, 0, 'recharge_timer', 5),
}


@dataclass(frozen=True)
class GameState:
    """Snapshot at the start of the player's turn, before effects apply."""
    player_hp: int
    player_mana: int
    boss_hp: int
    boss_damage: int
    shield_timer: int = 0
    poison_timer: int = 0
    recharge_timer: int = 0


def apply_effects(state: GameState) -> GameState:
    """Run active effects and tick their timers down."""
    boss_hp = state.boss_hp - (3 if state.poison_timer else 0)
    mana = state.player_mana + (101 if state.recharge_timer else 0)
    return replace(
        state,
        boss_hp=boss_hp,
        player_mana=mana,
        shield_timer=max(0, state.shield_timer - 1),
        poison_timer=max(0, state.poison_timer - 1),
        recharge_timer=max(0, state.recharge_timer - 1),
    )


def next_states(state: GameState, hard: bool = False) -> list[tuple[GameState, int]]:
    """Every (state, mana cost) reachable by casting one spell and then letting the boss take a turn."""
    if state.boss_hp <= 0:
        return []  # already won; nothing more to explore

    if hard:
        state = replace(state, player_hp=state.player_hp - 1)
        if state.player_hp <= 0:
            return []

    # Player turn
    state = apply_effects(state)
    if state.boss_hp <= 0:
        return [(state, 0)]  # effects killed the boss before we had to cast

    result = []
    for cost, damage, heal, timer, duration in SPELLS.values():
        if cost > state.player_mana:
            continue
        if timer and getattr(state, timer) > 0:
            continue
        cast = replace(
            state,
            player_mana=state.player_mana - cost,
            boss_hp=state.boss_hp - damage,
            player_hp=state.player_hp + heal,
        )
        if timer:
            cast = replace(cast, **{timer: duration})

        # Boss turn. Read armor before effects tick, so Shield still counts on its last turn.
        armor = 7 if cast.shield_timer else 0
        after = apply_effects(cast)
        if after.boss_hp <= 0:
            result.append((after, cost))
            continue
        after = replace(after, player_hp=after.player_hp - max(1, after.boss_damage - armor))
        if after.player_hp > 0:
            result.append((after, cost))
    return result


def least_mana_to_win(start: GameState, hard: bool = False) -> int:
    dist = dijkstra(start, partial(next_states, hard=hard))
    return min(cost for state, cost in dist.items() if state.boss_hp <= 0)


def part1() -> int:
    return least_mana_to_win(GameState(50, 500, BOSS_HP, BOSS_DAMAGE))


def part2() -> int:
    return least_mana_to_win(GameState(50, 500, BOSS_HP, BOSS_DAMAGE), hard=True)


def main():
    print(f'Part 1: {part1()}')
    print(f'Part 2: {part2()}')


if __name__ == '__main__':
    main()
