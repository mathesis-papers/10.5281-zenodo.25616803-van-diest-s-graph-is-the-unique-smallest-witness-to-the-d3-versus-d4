"""Check the minimum order and equality case without a graph catalogue."""
from itertools import combinations, combinations_with_replacement
from math import comb

def require(condition):
    if not condition:
        raise ValueError("graph check failed")

def maximal(g):
    return all((j in g[i]) == g[i].isdisjoint(g[j])
               for i, j in combinations(range(len(g)), 2))

def groetzsch():
    g = [set() for _ in range(11)]
    for i in range(5):
        for j in ((i+1) % 5, (i-1) % 5):
            g[i].add(j)
            g[5+i].add(j)
            g[j].add(5+i)
        g[10].add(5+i)
        g[5+i].add(10)
    require(maximal(g))
    return g

def van_diest():
    # Y14, Van Diest, section 9.10, p. 31. Graph6 columns above diagonal.
    code = "M?CaC?rTRQQpicrG?"
    n = ord(code[0]) - 63
    bits = ''.join(format(ord(c)-63, '06b') for c in code[1:])
    require(n == 14 and len(bits) == 96 and bits[91:] == '00000')
    g = [set() for _ in range(n)]
    for j in range(n):
        for i in range(j):
            if bits[j*(j-1)//2 + i] == '1':
                g[i].add(j)
                g[j].add(i)
    require(maximal(g))
    return g

def extensions(r):
    h = groetzsch()
    old = set(range(11))
    independent = []
    missing = {}
    for mask in range(2**11):
        s = frozenset(i for i in old if (mask >> i) & 1)
        if all(h[i].isdisjoint(s) for i in s):
            independent.append(s)
            missing[s] = old.difference(s, *(h[v] for v in s))
    require(len(independent) == 103)
    pairs = list(combinations(range(r), 2))
    for sets in combinations_with_replacement(independent, r):
        for mask in range(2**len(pairs)):
            edges = [e for k,e in enumerate(pairs) if (mask >> k) & 1]
            if any(sets[i] & sets[j] for i,j in edges):
                continue
            # Every old non-neighbour lacking an old common neighbour
            # must be reached through an adjacent new vertex.
            for i, s in enumerate(sets):
                if missing[s] and missing[s].difference(
                        *(sets[u+v-i] for u,v in edges if i in (u,v))):
                    break
            else:
                g = [row.copy() for row in h] + [set(s) for s in sets]
                for i,s in enumerate(sets, 11):
                    for j in s:
                        g[j].add(i)
                for i,j in edges:
                    g[11+i].add(11+j)
                    g[11+j].add(11+i)
                if maximal(g) and len(set(map(frozenset, g))) == len(g):
                    yield g

def isomorphic(g,h):
    if len(g) != len(h):
        return False
    def colours(graph):
        return [(len(row), sorted(len(graph[x]) for x in row)) for row in graph]
    a,b = colours(g),colours(h)
    f = {}
    vertices = range(len(g))
    def extend():
        if len(f) == len(g):
            return all({f[x] for x in g[v]} == h[f[v]] for v in vertices)
        i = min(set(vertices)-f.keys(),
                key=lambda v: (-len(g[v] & f.keys()), a.count(a[v])))
        for j in vertices:
            if j not in f.values() and a[i] == b[j] and all(
                    (x in g[i]) == (y in h[j]) for x,y in f.items()):
                f[i] = j
                if extend():
                    return True
                del f[i]
        return False
    return extend()

def failures(g,m):
    hits = [0]*len(g)
    def visit(low,left):
        if not left:
            yield ()
            return
        for x in range(low,len(g)):
            if any(hits[y] == m for y in g[x]):
                continue
            for y in g[x]:
                hits[y] += 1
            for tail in visit(x,left-1):
                yield (x,) + tail
            for y in g[x]:
                hits[y] -= 1
    yield from visit(0,3*m)

def main():
    y = van_diest()
    counts = [sum(1 for seq in failures(y,m)) for m in range(1,5)]
    require(counts == [0,0,0,4])
    print("Y14 failures:", counts)
    for r in range(4):
        total = passed = 0
        reps = []
        for g in extensions(r):
            total += 1
            if next(failures(g,2), None) is not None:
                continue
            passed += 1
            if not any(isomorphic(g,h) for h in reps):
                reps.append(g)
        separated = 0
        for g in reps:
            if (next(failures(g,3), None) is None and
                    next(failures(g,4), None) is not None):
                require(isomorphic(g,y))
                separated += 1
        print(11+r, "vertices:", comb(102+r,r)*2**comb(r,2),
              "candidates,", total, "maximal twin-free,", passed,
              "pass length 6,", len(reps), "classes,", separated, "separating classes")

if __name__ == "__main__":
    main()
