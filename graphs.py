"""graph definitions shared by the check scripts (Fig. 7 posets of the
DAM paper as I read them from the Hasse diagrams, and the seven graphs)."""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from cpt_lib import rows_graph, poset_graph

# ---- Fig. 7 posets, read from the Hasse diagrams (DAM 245 p.146; same drawings as
# Fig. 5.2 of Gudino's thesis).  Main chain c1<...<c6 = 0..5 (c1<..<c4 for S4, c1<..<c5 for S).
def chain(k):
    return [(i, i + 1) for i in range(k - 1)]

# S4: chain c1..c4; r: c1<r<c4; a<c3; b>c2
S4 = (7, chain(4) + [(0, 4), (4, 3), (5, 2), (1, 6)])
# S = S4 plus a top element (chain c1..c5): u: c2<u<c5; w: c1<w<c4; l<c3
S = (8, chain(5) + [(1, 5), (5, 4), (0, 6), (6, 3), (7, 2)])
# R: u: c2<u<c6; w: c1<w<c5; l1<c4; l2>c3
R = (10, chain(6) + [(1, 6), (6, 5), (0, 7), (7, 4), (8, 3), (2, 9)])
# T: u: c3<u<c6; w: c1<w<c4; m: c2<m<c5; p<c4; q>c3
T = (11, chain(6) + [(2, 6), (6, 5), (0, 7), (7, 3), (1, 8), (8, 4), (9, 3), (2, 10)])
# U: as T but p<c5, q>c2
U = (11, chain(6) + [(2, 6), (6, 5), (0, 7), (7, 3), (1, 8), (8, 4), (9, 4), (1, 10)])
# V: as T but p<c4, q>c2
V = (11, chain(6) + [(2, 6), (6, 5), (0, 7), (7, 3), (1, 8), (8, 4), (9, 3), (1, 10)])
# V^d as drawn: p<c5, q>c3
Vd = (11, chain(6) + [(2, 6), (6, 5), (0, 7), (7, 3), (1, 8), (8, 4), (9, 4), (2, 10)])

fig = {name: poset_graph(*P)[0] for name, P in
       [("S4", S4), ("S", S), ("R", R), ("T", T), ("U", U), ("V", V), ("Vd", Vd)]}

# ---- the graphs in row notation ------------------------------------------
def Gij(i, j):
    return rows_graph([("X", i, 0), ("P", 1, 3), ("Q", 2, 2), ("R", 3, 1), ("Y", 0, j)])

H = rows_graph([("r30", 3, 0), ("r21", 2, 1), ("r12", 1, 2), ("r03", 0, 3)])
seven = {"H": H}
for i in range(1, 4):
    for j in range(i, 4):
        seven["G%d%d" % (i, j)] = Gij(i, j)

