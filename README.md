# Three Additional Obstructions for Containment Graphs of Tree Paths

**JunHong Ong** · [GitHub](https://github.com/junhong128)

**v0.1.0 · Preliminary mathematical note · 26 December 2026**

Three split comparability graphs on eleven vertices avoid all four proposed forbidden graphs yet admit no representation by proper containment of paths in a tree.

[Conjecture 24 of Alcón, Gudiño and Gutierrez](https://doi.org/10.1016/j.dam.2018.04.009) lists four forbidden graphs. Seven pairwise non-isomorphic minimal obstructions rule out any list of four, even without identifying the drawings. The note separately proposes a criterion for orders with chordal comparability graphs, generalizing the [known k-tree case](https://doi.org/10.1007/s11083-020-09536-1).

[Read the argument](derivation.md) · [Methods and scope](method.md)

## Reproduce the checks

Run both programs from this directory with assertions enabled. Both use only the Python standard library and were tested with Python 3.12.16.

| Command | What it checks | Saved output |
|---|---|---|
| `python3 check.py` | Enumerate transitive orientations | [First check](check-output.txt) |
| `python3 orders.py` | Start only from the seven row patterns, with no diagram or shared code | [Additional check](additional-output.txt) |

## Review status

AI agents developed the constructions, arguments and verification code. The later checks were performed with the proposed result visible. Independent human review is pending. Mathematical priority remains open.
