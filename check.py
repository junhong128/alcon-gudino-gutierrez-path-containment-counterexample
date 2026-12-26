"""the four graphs of Conjecture 24 (read from Fig. 7 / Fig. 8 of the
DAM paper), the seven graphs, non-CPT proofs by exhaustion over all
transitive orientations, verified path models for every one-vertex deletion,
and induced-subgraph checks.
Run: python3 check.py
"""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from cpt_lib import (rows_graph, poset_graph, delete_vertex, induced, transitive_orientations,
                     find_cpt_model, orientation_obstructions, isomorphic, contains_induced,
                     is_split, realizer_via_complement, realizer_bruteforce, verify_model)

ok = True


def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and cond


from graphs import fig, seven, Gij, H

print("vertex/edge counts:", {k: (v[0], sum(map(len, v[1])) // 2) for k, v in seven.items()})
print("Fig.8 graphs      :", {k: (len(a), sum(map(len, a)) // 2) for k, a in fig.items()})

# identification of the conjecture's four graphs among the seven
check("G_R (Fig. 8) is isomorphic to the H", isomorphic(fig["R"], H[1]))
check("G_T is isomorphic to G33", isomorphic(fig["T"], seven["G33"][1]))
check("G_U is isomorphic to G22", isomorphic(fig["U"], seven["G22"][1]))
check("G_V is isomorphic to G23 (and V^d has the same comparability graph)",
      isomorphic(fig["V"], seven["G23"][1]) and isomorphic(fig["Vd"], fig["V"]))
names = list(seven)
check("the seven graphs are pairwise non-isomorphic",
      all(not isomorphic(seven[a][1], seven[b][1]) for a in names for b in names if a < b))
new3 = ["G11", "G12", "G13"]
check("G11, G12, G13 are not isomorphic to any of G_R, G_T, G_U, G_V",
      all(not isomorphic(seven[a][1], fig[b]) for a in new3 for b in "RTUV"))

# ---- controls from the paper ---------------------------------------------------------
# S4 is not CI (not 2-dimensional) but is CPT; G_S is CPT; Theorem 23 situation
for nm in ("S4", "S"):
    n = len(fig[nm])
    res = find_cpt_model(n, fig[nm])
    check("control: G_%s is CPT (verified model found)" % nm, res is not None)
n4 = len(fig["S4"])
tos = list(transitive_orientations(n4, fig["S4"]))
noCI = all(realizer_via_complement(list(range(n4)), L) is None and
           realizer_bruteforce(list(range(n4)), L) is None for L in tos)
check("control: G_S4 has %d transitive orientations (paper: two), none 2-dimensional (S4 non CI)"
      % len(tos), len(tos) == 2 and noCI)
tosS = list(transitive_orientations(8, fig["S"]))
# S non-CPT, S^d CPT: exactly the orientations with the universal vertex on top fail Lemma 4
obs = orientation_obstructions(8, fig["S"])
check("control: G_S has %d transitive orientations; some fail Lemma 4 (S) and some pass (S^d)"
      % len(tosS), any(b for _, b in obs) and any(not b for _, b in obs))

# ---- main checks for each of the seven graphs ----------------------------------------
for nm, (n, adj, vn) in seven.items():
    print("==", nm, "rows:", vn[6:])
    check("%s is a split graph" % nm, is_split(n, adj))
    obs = orientation_obstructions(n, adj)
    check("%s is a comparability graph (%d transitive orientations)" % (nm, len(obs)), len(obs) > 0)
    allbad = all(len(b) > 0 for _, b in obs)
    for less, b in obs:
        top = [v for v in range(6) if all(less[u][v] for u in range(6) if u != v)][0]
        print("   orientation: top clique vertex %s; vertices with non-2-dimensional down-set: %s"
              % (vn[top], [vn[z] for z in b]))
    check("%s: EVERY transitive orientation violates Lemma 4  => not CPT" % nm, allbad)
    # An additional check for the same obstruction inside the top lower set.
    s4 = True
    for less, b in obs:
        top = [v for v in range(6) if all(less[u][v] for u in range(6) if u != v)][0]
        W = [v for v in range(n) if v == top or less[v][top]]
        s4 &= contains_induced(induced(adj, W), fig["S4"])
    check("%s: in every orientation the down-set of the top clique vertex contains an induced G_S4" % nm, s4)
    check("%s: direct search also finds no model of the built shape" % nm, find_cpt_model(n, adj) is None)
    # minimality: every one-vertex deletion has a verified model
    good = True
    for v in range(n):
        m, a2, keep = delete_vertex(n, adj, v)
        res = find_cpt_model(m, a2)
        if res is None:
            good = False
            print("   NO MODEL FOUND after deleting", vn[v])
        else:
            less, y, (hn, he, paths) = res
            assert verify_model(m, a2, hn, he, paths)
    check("%s: all %d one-vertex deletions are CPT (explicit models verified)" % (nm, n), good)

# ---- the three extra graphs avoid the conjecture's four graphs ------------------------
for a in new3:
    adjA = seven[a][1]
    res = {b: contains_induced(adjA, fig[b]) for b in "RTUV"}
    check("%s has no induced G_R, G_T, G_U, G_V: %s" % (a, res), not any(res.values()))
# sanity of the containment routine
check("containment routine: G_S contains G_S4, G_T contains G_S, G_R contains G_S4",
      contains_induced(fig["S"], fig["S4"]) and contains_induced(fig["T"], fig["S"])
      and contains_induced(fig["R"], fig["S4"]) and not contains_induced(fig["S4"], fig["S"]))

# print one explicit model as an example: G11 minus Q
n, adj, vn = seven["G11"]
m, a2, keep = delete_vertex(n, adj, vn.index("Q"))
less, y, (hn, he, paths) = find_cpt_model(m, a2)
print("example model for G11 - Q: host tree edges", he)
for i, v in enumerate(keep):
    print("   %-3s -> %s" % (vn[v], sorted(paths[i])))

print("ALL PASS" if ok else "SOME FAILED")

assert ok
