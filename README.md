# Three Additional Obstructions for Containment Graphs of Tree Paths

**JunHong Ong** · Preliminary mathematical note · [GitHub](https://github.com/junhong128)

Three split comparability graphs on eleven vertices avoid all four proposed forbidden graphs yet admit no representation by proper containment of paths in a tree.

The target is [Conjecture 24 of Alcón, Gudiño and Gutierrez](https://doi.org/10.1016/j.dam.2018.04.009). We check seven minimal obstructions, including the four in the paper, and give a proposed structural criterion for orders with chordal comparability graphs.

[Read the argument](derivation.md) · [Verification program](check.py) · [Recorded output](check-output.txt)

## Reproduce the calculation

Run `python3 check.py` with assertions enabled from this directory. The program uses the Python standard library. It enumerates transitive orientations, checks induced subgraphs and verifies tree-path representations after all 76 vertex deletions. The general criterion is proved separately in the note.

## Review status

AI agents developed the constructions, arguments and verification code. Follow-up checks had access to prior work on these examples. These preliminary results await independent human review. Mathematical priority is open.
