"""Find a counterexample to the AutoGraphForge burning-number/Slater bound.

Source: https://github.com/JanPastorek/AutoGraphForge/blob/4d1a8afc99447cacd2328cca20e47b6493e8dbc5/results/survivors_by_touch_normalised.txt#L33
Run with Python 3. No dependencies.
"""

from itertools import combinations


def lollipop(m, tail_length):
    """Clique on 0,...,m-1 with a tail 0--m--...--(m+tail_length-1)."""
    graph = [set() for _ in range(m + tail_length)]
    edges = list(combinations(range(m), 2))
    tail = [0, *range(m, m + tail_length)]
    edges.extend(zip(tail, tail[1:]))
    for u, v in edges:
        graph[u].add(v)
        graph[v].add(u)
    return graph


def slater_number(graph):
    total = 0
    for k, degree in enumerate(sorted(map(len, graph), reverse=True), 1):
        total += degree
        if k + total >= len(graph):
            return k
    raise ValueError("expected a nonempty graph")


def shortest_burning_sequence(graph):
    """Breadth-first search over burned sets. One layer is one round."""
    vertices = frozenset(range(len(graph)))
    states = {frozenset(): ()}
    while states:
        next_states = {}
        for burned, sequence in states.items():
            spread = burned.union(*(graph[v] for v in burned))
            for source in sorted(vertices - burned):
                after = spread | {source}
                if after == vertices:
                    return (*sequence, source)
                if after not in next_states:
                    next_states[after] = (*sequence, source)
        states = next_states
    raise ValueError("expected a nonempty graph")


def main():
    for m in range(2, 9):
        tail_length = 8
        graph = lollipop(m, tail_length)
        slater = slater_number(graph)
        sequence = shortest_burning_sequence(graph)
        if len(sequence) > slater + 1:
            print(f"K{m} + {tail_length}-vertex tail: b(G) = {len(sequence)} > "
                  f"{slater + 1} = Slater(G) + 1")
            print(f"Shortest ignition sequence (labels as in lollipop): {sequence}")
            return
    raise RuntimeError("no counterexample found in the search range")


if __name__ == "__main__":
    main()
