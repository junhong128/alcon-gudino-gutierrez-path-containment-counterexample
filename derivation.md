# Seven minimal obstructions in the split comparability class

A graph is CPT if its vertices can be represented by paths in one tree, with adjacency exactly when one path properly contains the other. The proposed list in [Alcón, Gudiño and Gutierrez, Conjecture 24, Figures 7 and 8](https://doi.org/10.1016/j.dam.2018.04.009) contains four graphs. See also the [repository record](https://hdl.handle.net/11336/84186). The examples below are split comparability graphs, so they address the more restrictive interpretation as well.

## Graphs

Take a clique L1, L2, L3, R1, R2, R3. Add independent vertices specified by pairs (s,t). Such a vertex has exactly the first s L-neighbors and the first t R-neighbors.

| Graph | Rows |
|---|---|
| H | (3,0), (2,1), (1,2), (0,3) |
| G(i,j) for 1 ≤ i ≤ j ≤ 3 | (i,0), (1,3), (2,2), (3,1), (0,j) |

The four graphs R,T,U,V in the paper correspond to H, G(3,3), G(2,2), G(2,3), respectively. The [graph definitions](graphs.py) encode the orders in Figure 7 separately so that this identification can be checked by isomorphism.

The additional graphs are **G(1,1), G(1,2), G(1,3)** with 29, 30, 31 edges. Each has eleven vertices. The computation verifies that none contains an induced copy of a listed graph.

## Why the finite test suffices

Orient each edge from the smaller path to the larger one. Containment is transitive, so any representation yields a transitive orientation. For each element z, paths strictly below z are intervals in the path of z. Their order must have dimension at most two, meaning that it is the intersection of two linear orders. To see this, represent an interval by its negated left endpoint and its right endpoint. Proper inclusion is coordinatewise dominance with at least one strict inequality. Sort on each coordinate, breaking ties by the other coordinate and breaking exact duplicates oppositely in the two orders.

[check.py](check.py) and [cpt_lib.py](cpt_lib.py) enumerate all transitive orientations by branching on undecided edges and enforcing transitivity. Each of the three new examples has such orientations, respectively four, two and two. In every orientation the checker finds a lower set failing the two-order test. For a direct test, fix the first linear extension. The other order must preserve comparable pairs and reverse every incomparable pair. Test these forced comparisons for consistency and try all first extensions. Failure excludes every possible host tree.

For minimality the program verifies an actual tree and assigned paths after every single-vertex deletion. It tests that the tree is connected and acyclic, the assigned paths are valid, and that strict containments recover exactly the prescribed edges. This supplies 76 positive checks across the seven graphs. Since restricting a representation preserves it, these deletions suffice for minimality. The four proposed graphs cannot be a complete list.

## A proposed extension to chordal comparability graphs

Let P be a finite partially ordered set whose comparability graph is chordal. For z maximal write D[z] for z together with all elements below z. We propose that P can be represented by proper containment of paths in a tree exactly when each D[z] has dimension at most two. This extends the split-order setting of Theorem 20 of the source. The assertion concerns a **given order**. Testing an unoriented graph also requires finding a suitable transitive orientation.

Necessity follows from the interval argument. For sufficiency, work on one connected component at a time. By the clique-tree characterization of chordal graphs there is a tree on maximal cliques in which the cliques containing any vertex form a connected subtree. Maximal cliques are maximal chains. Every such chain has a unique maximal element. Contract the connected set of cliques belonging to each maximal element z. The resulting tree on maximal elements has the property that all nodes z with x in D[z] are connected for each x. Neighboring down-sets meet, since an edge with empty intersection would separate the connected comparability graph.

Induct on the number of nodes of this tree. With one node, give x the interval from minus its rank in the first order to its rank in the second. All endpoints are distinct and no path has length zero. With more nodes remove a leaf r with neighbor j. Let X be the union of the remaining down-sets. The intersection C of D[r] and X equals the intersection of D[r] and D[j] by connectedness. It is a nonempty chain. Two incomparable members of C, together with r and j, would induce a four-cycle.

Let w be the largest member of C. Construct the representation on X by induction and an interval representation of D[r] as above. In both, the paths of C nest strictly with distinct endpoints. Subdivide edges and identify the interval of w with its path in X, matching the nested endpoints in order. All other endpoints on the shared path can be placed distinctly by further subdivision. Extend the two remaining ends of the interval model as new branches. This is a tree.

An element exclusive to X and one exclusive to D[r] are incomparable since both sets are down-sets. If one of their paths lay inside the other it would lie in the common path of w and be strictly below w, putting that element in C. Thus gluing adds no unintended containment. Joining models for separate components by unused tree edges completes the construction.

The general argument is separate from the exhaustive verification of the seven graphs. No completeness claim for the seven-element list is needed here.
