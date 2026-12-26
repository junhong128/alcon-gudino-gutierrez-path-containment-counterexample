"""Test the seven row patterns with no input from either figure or check.py."""
from itertools import permutations


def downsets(rows):
    # A clique is a chain. Each independent vertex has non-neighbors, which
    # must be one contiguous gap between its lower prefix and upper suffix.
    for chain in permutations(range(6)):
        less = {v: set(chain[:i]) for i, v in enumerate(chain)}
        for j, neighbors in enumerate(rows, 6):
            missing = [i for i, v in enumerate(chain) if v not in neighbors]
            if missing != list(range(min(missing), max(missing)+1)):
                break
            less[j] = set(chain[:min(missing)])
            for v in chain[max(missing)+1:]:
                less[v].add(j)
        else:
            if all(less[u] <= lower for lower in less.values() for u in lower):
                yield {v: less[v] for v in less[chain[-1]]}


def two_orders(below):
    # Choose the first linear order. The second must reverse every incomparable
    # pair. It exists precisely when the forced predecessors are acyclic.
    def extend(prefix, left):
        if not left:
            seen = set()
            before = {}
            for v in prefix:
                before[v] = below[v] | {u for u in below.keys()-seen-{v}
                                        if v not in below[u]}
                seen.add(v)
            done = set()
            while len(done) < len(before):
                available = {v for v in before.keys()-done if before[v] <= done}
                if not available:
                    return False
                done.update(available)
            return True
        return any(extend(prefix+[v], left-{v}) for v in left
                   if below[v].isdisjoint(left))
    return extend([], set(below))


assert two_orders({0: set(), 1: set(), 2: {0, 1}})
assert not two_orders({0: set(), 1: set(), 2: set(), 3: {1, 2}, 4: {0, 2}, 5: {0, 1}})
patterns = {'H': [(3, 0), (2, 1), (1, 2), (0, 3)]}
for i in range(1, 4):
    for j in range(i, 4):
        patterns[f'G{i}{j}'] = [(i, 0), (1, 3), (2, 2), (3, 1), (0, j)]
degrees = set()
for name, pairs in patterns.items():
    rows = [set(range(s)) | set(range(3, 3+t)) for s, t in pairs]
    deg = [5 + sum(v in row for row in rows) for v in range(6)] + list(map(len, rows))
    degrees.add(tuple(sorted(deg)))
    candidates = list(downsets(rows))
    assert candidates and all(not two_orders(d) for d in candidates)
    print(name, "orientations", len(candidates), "degree sequence", sorted(deg))
assert len(degrees) == 7
