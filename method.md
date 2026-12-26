# How to check the result

**Three Additional Obstructions for Containment Graphs of Tree Paths** · v0.1.0 · 26 December 2026

## Reproduction

From the repository root, use Python 3 with assertions enabled. The recorded outputs used Python 3.12.16 and the standard library.

```sh
python3 check.py
python3 orders.py
```

1. [First program](check.py) · [Recorded output](check-output.txt)

   Enumerate transitive orientations. Test the transcribed figures for isomorphism and induced containment. Construct and verify path representations for all 76 one-vertex deletions. The three files check.py, graphs.py and cpt_lib.py adapt code from an earlier AI review.
2. [Additional program](orders.py) · [Recorded output](additional-output.txt)

   Start only from the seven row patterns, with no diagram or shared code. Test clique permutations, degree sequences and two-order realizability in the top lower sets.

## Limits

The second program checks distinctness and non-representability. Minimality uses the first program’s deletion models. The general chordal criterion is a separate argument. See the [derivation](derivation.md) for the definitions, proof and references.

## Provenance

The initial search record identifies GPT-6. Later work used Codex and Claude, including a Claude Opus review. AI agents developed the constructions, arguments and verification code. The later checks were performed with the proposed result visible. Independent human review is pending. Mathematical priority remains open. The two programs test different aspects of the result. Neither is a blind replication.
