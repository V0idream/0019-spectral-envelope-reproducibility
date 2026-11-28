"""Compare Chang and Lin's Theorem 1.1 with 0019's strict tree census."""
from collections import Counter
from itertools import combinations_with_replacement, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_independent import C, fits, neighbors, second_cmp, graph_poly, tree_key


def append_path(edges, root, length):
    for _ in range(length):
        new = len(edges) + 1  # Current graph is a tree on consecutive labels.
        edges.append((root, new))
        root = new
    return root


def arms(lengths):
    edges = []
    for length in lengths:
        append_path(edges, 0, length)
    return tuple(edges)


def double(k, left, right):
    edges = []
    endpoint = append_path(edges, 0, k)
    for length in left:
        append_path(edges, 0, length)
    for length in right:
        append_path(edges, endpoint, length)
    return tuple(edges)


def firefly(a, lengths):
    edges = []
    for _ in range(a):
        center = append_path(edges, 0, 1)
        append_path(edges, center, 1)
        append_path(edges, center, 1)
    for length in lengths:
        append_path(edges, 0, length)
    return tuple(edges)


def chang_lin():
    for n in range(1, 5):
        yield "(i) stars", arms((1,)*n)
    for n in range(4, 13):
        yield "(ii) paths", arms((n-1,))

    t2 = [((2,1),(2,1)), ((2,2),(2,1)), ((2,2),(2,2))]
    t2 += [((2,1),(r,p,q)) for r in (2,3)
           for p in (1,2) for q in range(1,p+1)]
    t2 += [((2,1),(4,1,1)), ((2,1),(4,2,1)), ((2,1),(1,1,1)),
           ((2,1),(1,1,1,1)), ((2,2),(1,1,1)), ((2,1),(3,3,1))]
    t3 = [((3,q),(2,t)) for q,t in product((1,2,3),(1,2))]
    t3 += [((3,q),(3,t)) for q,t in product((1,2),(1,2))]
    t3 += [((3,1),(3,3)), ((3,1),(1,1,1))]
    t4 = [((4,q),(2,1)) for q in (1,2,3,4)]
    t4 += [((4,q),right) for q,right in product((1,2),((2,2),(3,1)))]
    t4 += [((4,1),(3,2)), ((4,1),(4,1))]
    t5 = [((5,1),(2,1)), ((5,2),(2,1))]

    for lengths in ((6,1,1),(6,2,1),(6,3,1),(6,2,2),(6,3,2),(6,4,1)):
        yield "(iii) T1", arms(lengths)
    for index, rows in enumerate((t2,t3,t4,t5),2):
        for left,right in rows:
            yield f"(iii) T{index}", double(1,left,right)

    for degree in (3,4):
        for lengths in combinations_with_replacement(range(1,6),degree):
            if lengths[-1] >= 2:
                yield "(iv) starlike", arms(lengths)
    for a in (2,3,4):
        yield "(v) F_a", firefly(a,())
    for a in range(1,4):
        for b in range(1,5-a):
            for lengths in combinations_with_replacement(range(1,6),b):
                yield "(vi) F_a,q", firefly(a,lengths)


def grown_trees():
    n = 2
    current = {tree_key(neighbors(2,((0,1),))): ((0,1),)}
    while current:
        yield from ((n,key,edges) for key,edges in current.items())
        following = {}
        for edges in current.values():
            for v, near in enumerate(neighbors(n,edges)):
                if len(near) < 4:
                    added = edges + ((v,n),)
                    key = tree_key(neighbors(n+1,added))
                    if key not in following and fits(n+1,added,C):
                        following[key] = added
        n += 1
        current = following


def main():
    from_source = {}
    source_equals = {}
    for family, edges in chang_lin():
        n = 1+len(edges)
        adj = neighbors(n,edges)
        if max(map(len,adj)) > 4:
            continue
        relation = second_cmp(graph_poly(n,edges,True),C)
        if relation > 0:
            raise AssertionError((family,n,edges))
        key = (n,tree_key(adj))
        (source_equals if relation == 0 else from_source).setdefault(key,family)
    from_growth = {(n,key) for n,key,edges in grown_trees()}
    print("Chang–Lin exact family counts:", dict(sorted(Counter(from_source.values()).items())))
    print("Boundary equality types removed:", len(source_equals))
    print("Distinct strict published-family types:",len(from_source))
    print("Independent tree-growth types:",len(from_growth))
    print("Only published-family, only growth:",len(from_source.keys()-from_growth),
          len(from_growth-from_source.keys()))
    assert set(from_source) == from_growth and len(from_growth) == 198


if __name__ == "__main__":
    main()
