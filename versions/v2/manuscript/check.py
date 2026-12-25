"""Verify the square description in the folded cube and its deletions."""
from itertools import combinations
from least import failures, maximal, van_diest
from math import comb

V = set(range(16))
N = [{u for u in V if bin(u ^ v).count("1") in (1, 4)} for v in range(16)]
squares = [s for s in combinations(range(16), 4)
           if all(len(N[x].intersection(s)) == 2 for x in s)]
if len(squares) != 40:
    raise ValueError(len(squares))
for v in V:
    if len(N[v]) != 5 or v in N[v]:
        raise ValueError(v)
    for u in range(v):
        if len(N[u] & N[v]) != (0 if u in N[v] else 2):
            raise ValueError((u, v))
for s in combinations(V, 5):
    if not any(N[v].intersection(s) for v in s):
        if sum(row.issuperset(s) for row in N) != 1:
            raise ValueError(s)

for r in range(3):
    vertices = range(r, 16)
    g = [{u-r for u in N[v] if u >= r} for v in vertices]
    if not maximal(g):
        raise ValueError(r)
    for m in range(1, 5):
        actual = {tuple(x+r for x in seq) for seq in failures(g,m)}
        expected = set()
        if m == 4:
            expected = {tuple(sorted(V.difference(s))) for s in squares
                        if set(range(r)).issubset(s)}
        if actual != expected:
            raise ValueError((r,m))
        print(len(g), "vertices,", 3*m, "positions,", comb(len(g)-1+3*m,3*m),
              "multisets,", len(actual), "failures")
f = (2,15,8,4,5,9,14,3,12,11,7,6,10,13)
if set(f) != set(range(2,16)) or any(
        {f[x] for x in row} != N[f[i]].intersection(f)
        for i,row in enumerate(van_diest())):
    raise ValueError("Y14 labelling")
print("The displayed bijection preserves all neighbourhoods.")

# Łuczak, Polcyn and Reiher, Fig. 4.4(d), in the order a, b, c.
a, b, c = (4,9,7,10), (8,5,11,6), (12,13,15,14)
labels = a+b+c
edges = {frozenset((x,y)) for i,x in enumerate(a) for j,y in enumerate(b)
         if i != j}
for i in range(4):
    for v in (a[i], b[i], c[(i+1)%4]):
        edges.add(frozenset((v,c[i])))
if (set(labels) != set(range(4,16)) or len(edges) != 24 or any(
        (frozenset((x,y)) in edges) != (x in N[y])
        for x,y in combinations(labels,2))):
    raise ValueError("Figure 4.4(d)")
def independent_counts(vertices):
    return [sum(all(x not in N[y] for x,y in combinations(s,2))
                for s in combinations(vertices,k)) for k in (4,5)]
if independent_counts(labels) != [18,0]:
    raise ValueError("independent sets")
print("Figure 4.4(d) agrees on all 66 pairs, with 18 independent four-sets and no independent five-set.")
for s in squares:
    if independent_counts(V.difference(s)) != [18,0]:
        raise ValueError(s)
print("All 40 square complements have independence number four.")

# Badalov, section 6, and Van Diest, Table 1, graph6 order.
masks = (30,225,353,1569,2689,2062,1542,1298,2692,344,2248,1328,
         1313,2241,2566,282)
f = (0,3,2,4,6,10,12,13,7,14,8,15,1,5,9,11)
code = "OsaCB@G[BoBwLGDw@YONo"
bits = "".join(format(ord(x)-63,"06b") for x in code[1:])
if ord(code[0])-63 != 16 or len(bits) != 120 or set(f) != V:
    raise ValueError("X16 format")
for u,v in combinations(V,2):
    i,j = sorted((f[u],f[v]))
    if (masks[u] & masks[v] == 0) != (bits[j*(j-1)//2+i] == "1"):
        raise ValueError((u,v))
g = [{v for v in V if masks[u] & masks[v] == 0} for u in range(16)]
if not maximal(g) or [sum(1 for _ in failures(g,m)) for m in range(1,5)] != [0,0,0,2]:
    raise ValueError("X16 sequence tests")
print("Badalov to X16 agrees on all 120 pairs. X16 failures by length are 0, 0, 0, 2.")
