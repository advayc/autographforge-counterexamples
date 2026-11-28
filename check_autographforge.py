"""Find a tree violating AutoGraphForge conjecture 991e8e84 using exact search.

Run with Python 3: python3 check_autographforge.py

Source: https://github.com/JanPastorek/AutoGraphForge/blob/4d1a8afc99447cacd2328cca20e47b6493e8dbc5/results/survivors_by_touch_normalised.txt#L66
"""

from itertools import combinations, count


def tree(arms):
    """Vertex 0 is the center. Each arm has a support and two private leaves."""
    neighbors = [set() for _ in range(1 + 3 * arms)]
    for i in range(arms):
        support = 3 * i + 1
        for other in (0, support + 1, support + 2):
            neighbors[support].add(other)
            neighbors[other].add(support)
    return neighbors


def spread(neighbors, vertices):
    return vertices.union(*(neighbors[v] for v in vertices))


def burning_number(neighbors):
    """Breadth-first search over all possible burned sets, one round per layer."""
    vertices = frozenset(range(len(neighbors)))
    states = {frozenset()}
    for rounds in count(1):
        next_states = set()
        for burned in states:
            expanded = spread(neighbors, burned)
            for ignition in vertices - burned:
                result = expanded | {ignition}
                if result == vertices:
                    return rounds
                next_states.add(result)
        states = next_states


def power_dominates(neighbors, seeds):
    observed = spread(neighbors, set(seeds))
    while True:
        forced = set()
        for vertex in observed:
            missing = neighbors[vertex] - observed
            if len(missing) == 1:
                forced.update(missing)
        if not forced:
            return len(observed) == len(neighbors)
        observed.update(forced)


def power_domination_number(neighbors):
    """Check every smaller subset before accepting the first successful one."""
    vertices = range(len(neighbors))
    for size in range(1, len(neighbors) + 1):
        if any(power_dominates(neighbors, seeds) for seeds in combinations(vertices, size)):
            return size


if __name__ == "__main__":
    for arms in count(1):
        graph = tree(arms)
        burning = burning_number(graph)
        power = power_domination_number(graph)
        bound = 3 * burning - 5
        if power > bound:
            print(f"{arms} arms, {len(graph)} vertices: b = {burning}, "
                  f"gamma_P = {power} > 3({burning}) - 5 = {bound}. "
                  "AutoGraphForge 991e8e84 is false.")
            break
