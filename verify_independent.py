"""Exact independent certification for problem 0019 (Python 3.12, SymPy 1.14)."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache, cmp_to_key
from itertools import combinations, combinations_with_replacement, permutations, product
import argparse
import json
from pathlib import Path

from sympy import Matrix, Poly, Rational, Symbol, cancel, fraction, sturm
from sympy.polys.matrices import DomainMatrix

x = Symbol("x")
C = (2, 1, 3, 1)  # (a + b sqrt(d))/c
S3 = (0, 1, 3, 1)
BETA = (3, 1, 5, 2)
HIDDEN = (5, 1, 5, 2)
Q_BUDGET = Q(3661371, 1000000)
BRANCHES = {
    "P1": ("P", (1,)), "P2": ("P", (0, 1)), "P3": ("P", (0, 0, 1)),
    "P4": ("P", (0, 0, 0, 1)), "P5": ("P", (0, 0, 0, 0, 1)),
    "T": ("P", (1, 1)), "C4": ("P", (1, 0, 1)),
    "C5": ("P", (1, 0, 0, 1)), "B": ("C", (0, 0, 1)),
}


def sign(a):
    return (a > 0) - (a < 0)


def quadratic_sign(a, b, d):
    if not a or not b or sign(a) == sign(b):
        return sign(a) or sign(b)
    return sign(a) * sign(a*a - d*b*b)


def shift_signs(coeffs, point):
    """Signs of p(point + z), in ascending powers of z, by scaled Horner."""
    if not isinstance(point, tuple):
        point = Q(point)
        point = (point.numerator, 0, 0, point.denominator)
    a, b, d, c = point
    shifted = [(int(coeffs[0]), 0)]
    scale = 1
    for coefficient in coeffs[1:]:
        scale *= c
        result = [(0, 0)] * (len(shifted) + 1)
        for j, (u, v) in enumerate(shifted):
            left, right = result[j]
            result[j] = (left + a*u + d*b*v, right + b*u + a*v)
            result[j+1] = (u*c, v*c)
        left, right = result[0]
        result[0] = (left + int(coefficient)*scale, right)
        shifted = result
    return [quadratic_sign(u, v, d) for u, v in shifted]


def rank_at(coeffs, point):
    signs = shift_signs(coeffs, point)
    nonzero = [s for s in signs if s]
    return sum(a != b for a, b in zip(nonzero, nonzero[1:])), signs.index(nonzero[0])


def second_cmp(coeffs, point):
    above, equal = rank_at(coeffs, point)
    return 1 if above >= 2 else (0 if above + equal >= 2 else -1)


def charpoly(rows):
    return tuple(int(a) for a in DomainMatrix.from_list_sympy(len(rows), len(rows), rows).charpoly())


def graph_matrix(n, edges, laplacian):
    rows = [[0]*n for _ in range(n)]
    for u, v in edges:
        rows[u][v] = rows[v][u] = -1 if laplacian else 1
        if laplacian:
            rows[u][u] += 1
            rows[v][v] += 1
    return rows


def graph_poly(n, edges, laplacian=False):
    return charpoly(graph_matrix(n, edges, laplacian))


def component_edges(kind, n):
    edges = tuple((j, j+1) for j in range(n-1))
    return edges + ((0, n-1),) if kind == "C" else edges


def blocks(branch):
    kind, attachment = branch
    edges = component_edges(kind, len(attachment))
    adjacency = graph_matrix(len(attachment), edges, False)
    grounded = graph_matrix(len(attachment), edges, True)
    for i, value in enumerate(attachment):
        grounded[i][i] += value
    return adjacency, grounded


def hub_graph(branches):
    edges = []
    offset = 1
    for kind, roots in branches:
        edges.extend((u+offset, v+offset) for u, v in component_edges(kind, len(roots)))
        edges.extend((0, j+offset) for j, value in enumerate(roots) if value)
        offset += len(roots)
    return offset, tuple(edges)


def multisets(weights, budget, equality=False):
    """Enumerate all nonnegative count vectors, with a budget or exact cost."""
    def visit(index, left, counts):
        if index == len(weights):
            if not equality or left == 0:
                yield counts
            return
        weight = weights[index]
        for count in range(int(left // weight) + 1):
            yield from visit(index+1, left-count*weight, counts+(count,))
    yield from visit(0, budget, ())


def expand(items, counts):
    return tuple(item for item, count in zip(items, counts) for _ in range(count))


def branch_census():
    pools = {-1: [], 0: [], 1: []}
    for n in range(1, 12):
        for kind in (("P", "C") if n >= 3 else ("P",)):
            seen = set()
            for mask in range(1, 1 << n):
                roots = tuple((mask >> j) & 1 for j in range(n))
                if roots in seen:
                    continue
                for j in (range(n) if kind == "C" else (0,)):
                    rotated = roots[j:]+roots[:j]
                    seen.update((rotated, rotated[::-1]))
                branch = (kind, roots)
                adjacency, grounded = blocks(branch)
                above, equal = rank_at(charpoly(grounded), C)
                if above:
                    assert rank_at(charpoly(grounded), Q(37321,10000))[0] > 0
                elif not equal:
                    assert rank_at(charpoly(grounded), Q(933,250)) == (0,0)
                pools[1 if above else (0 if equal else -1)].append(branch)
    assert tuple(len(pools[i]) for i in (1, 0, -1)) == (2439, 3, 8)
    print("P1 grounded census:", {i: len(v) for i, v in pools.items()})
    print("P1 critical:", pools[0], "subcritical:", pools[-1])

    def active(branch):
        return rank_at(charpoly(blocks(branch)[0]), S3)[0] > 0

    assert not any(map(active, pools[-1]))
    active_critical = list(filter(active, pools[0]))
    assert len(active_critical) == 1 and active_critical[0][0] == "C"
    assert len(active_critical[0][1]) == 3 and sum(active_critical[0][1]) == 1
    for d in (8, 7, 6, 5):
        failures = []
        for branch in pools[1]:
            _, roots = branch
            _, grounded = blocks(branch)
            full = [[max(d, sum(roots)), *(-v for v in roots)]]
            full.extend([[-v, *row] for v, row in zip(roots, grounded)])
            if second_cmp(charpoly(full), Q(37321,10000)) <= 0:
                failures.append(branch)
        active_failures = list(filter(active, failures))
        print(f"P1 d={d}: failures={len(failures)}, active={len(active_failures)}")
        if d == 8:
            assert not failures
        if d == 6:
            assert not active_failures
    print("P1 d=5 active residual branches:", active_failures)
    count = 0
    for branch in active_failures:
        for counts in multisets([sum(b[1]) for b in pools[-1]], 5-sum(branch[1]), True):
            n, edges = hub_graph((branch,) + expand(pools[-1], counts))
            assert (second_cmp(graph_poly(n, edges), S3) <= 0 or
                    second_cmp(graph_poly(n, edges, True), C) >= 0)
            count += 1
    assert len(active_failures) == 6 and count == 307
    print(f"P1 d=5: {count} exact rooted combinations excluded")
    forbidden = ((8, ((0,1),(0,2),(0,3),(4,5),(4,6),(4,7))),
                 (4, ((0,1),(0,2),(0,3),(1,2),(1,3))),
                 (7, ((0,2),(0,3),(0,4),(1,2),(1,3),(1,4),(0,5),(0,6))))
    assert all(second_cmp(graph_poly(n,e,True), C) > 0 for n,e in forbidden)
    return pools


def neighbors(n, edges):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    return adj


def tree_key(adj):
    """AHU code rooted at the center, or the unordered pair of half codes."""
    degrees = list(map(len, adj))
    leaves = [v for v, d in enumerate(degrees) if d <= 1]
    remaining = len(adj)
    while remaining > 2:
        remaining -= len(leaves)
        next_leaves = []
        for v in leaves:
            for u in adj[v]:
                degrees[u] -= 1
                if degrees[u] == 1:
                    next_leaves.append(u)
        leaves = next_leaves

    def rooted(v, parent):
        return tuple(sorted(rooted(u, v) for u in adj[v] if u != parent))

    if len(leaves) == 1:
        return (rooted(leaves[0], -1),)
    u, v = leaves
    return tuple(sorted((rooted(u, v), rooted(v, u))))


def fits(n, edges, bound, inclusive=False):
    comparison = second_cmp(graph_poly(n, edges, True), bound)
    return comparison < 0 or (inclusive and comparison == 0)


def supergraphs(n, edges, bound, maximum=None, inclusive=False):
    """Yield surviving labeled supersets using a fixed order of edge insertion."""
    degrees = list(map(len, neighbors(n, edges)))
    occupied = {tuple(sorted(e)) for e in edges}
    optional = [e for e in combinations(range(n), 2) if e not in occupied]

    def visit(start, current):
        yield current
        for i in range(start, len(optional)):
            u, v = optional[i]
            if maximum is not None and max(degrees[u], degrees[v]) >= maximum:
                continue
            added = current + ((u, v),)
            if fits(n, added, bound, inclusive):
                degrees[u] += 1
                degrees[v] += 1
                yield from visit(i+1, added)
                degrees[u] -= 1
                degrees[v] -= 1
    yield from visit(0, edges)


def has_subcritical_shape(n, edges, hub):
    adj = neighbors(n,edges)
    unvisited = set(range(n))-{hub}
    critical = 0
    while unvisited:
        component = [unvisited.pop()]
        for v in component:
            for w in adj[v]:
                if w in unvisited:
                    unvisited.remove(w)
                    component.append(w)
        local = [(i,j) for i,j in combinations(range(len(component)),2)
                 if component[j] in adj[component[i]]]
        if max(map(len,neighbors(len(component),local))) > 2:
            return False
        roots = [int(hub in adj[v]) for v in component]
        if len(component) == len(local) == 3 and sum(roots) == 1:
            critical += 1
        else:
            grounded = graph_matrix(len(component),local,True)
            for i,k in enumerate(roots):
                grounded[i][i] += k
            if rank_at(charpoly(grounded),C) != (0,0):
                return False
    return critical == 1


def low_degree():
    level = [((0,1),)]
    sizes = []
    states = hits = 0
    shapes = Counter()
    bad_examples = {}
    deletion_examples = {}
    transition_candidates = set()
    n = 2
    while level:
        sizes.append(len(level))
        children = {}
        seen = set()
        for tree in level:
            adj = neighbors(n, tree)
            for v in range(n):
                if len(adj[v]) == 4:
                    continue
                edges = tree + ((v,n),)
                key = tree_key(neighbors(n+1, edges))
                if key not in seen:
                    seen.add(key)
                    if fits(n+1, edges, C):
                        children[key] = edges
            for edges in supergraphs(n, tree, C, maximum=4):
                states += 1
                a = graph_poly(n, edges)
                assert second_cmp(a, Q(4657,2500)) < 0
                full_adj = neighbors(n,edges)
                degree = max(map(len,full_adj))
                hubs = tuple(u for u,near in enumerate(full_adj) if len(near) == degree)
                if degree == 4 and degree not in deletion_examples:
                    for hub in hubs:
                        if any(len(full_adj[v])-(hub in full_adj[v]) > 2 for v in range(n) if v != hub):
                            deletion_examples[degree] = (n,edges,hub)
                            break
                if second_cmp(a, S3) > 0:
                    hits += 1
                    lap = graph_poly(n,edges,True)
                    if second_cmp(lap,Q_BUDGET) <= 0:
                        transition_candidates.add((n,tuple(sorted(edges)),a,lap))
                    passed = sum(has_subcritical_shape(n,edges,u) for u in hubs)
                    status = "all" if passed == len(hubs) else ("some" if passed else "none")
                    shapes[degree,status] += 1
                    if status != "all":
                        bad_examples.setdefault((degree,status),(n,edges,hubs))
        n += 1
        level = list(children.values())
        print(f"P2 order={n-1}: trees={sizes[-1]} cumulative states={states}", flush=True)
    assert n == 22 and sum(sizes) == 198
    print(f"P2 order={n}: trees=0; total states={states} strict high hits={hits}")
    shape_stats = [[d,status,count] for (d,status),count in sorted(shapes.items())]
    print("P1 low-degree shape census (degree, eligible hubs, states):",shape_stats)
    for key, (m,ed,hubs) in sorted(bad_examples.items()):
        print("P1 failure witness:", key,m,ed,hubs)
        print("P1 witness polynomials:",graph_poly(m,ed),graph_poly(m,ed,True))
    print("P1 degree-4 deletion-only witness:",deletion_examples)
    return (sizes, states, hits, shape_stats, list(bad_examples.values()),
            list(deletion_examples.values())), sorted(transition_candidates)


@cache
def response(name, laplacian):
    branch = BRANCHES[name]
    roots = Matrix(branch[1])
    a, d = blocks(branch)
    matrix = Matrix(d if laplacian else a)
    shifted = x * Matrix.eye(len(roots)) - matrix
    # Block determinant lemma, without explicitly taking a symbolic inverse.
    denominator = shifted.det(method="berkowitz")
    numerator = denominator - (shifted-roots*roots.T).det(method="berkowitz")
    if laplacian:
        return cancel((sum(roots)*denominator+numerator)/(x*denominator))
    return cancel(numerator/denominator)


def spectral_data(names):
    n, edges = hub_graph(tuple(BRANCHES[name] for name in ("B", *names)))
    return graph_poly(n, edges), graph_poly(n, edges, True)


def enclosure(coefficients, rank=2, bits=22):
    lo, hi = Q(-len(coefficients)*2), Q(len(coefficients)*2)
    for _ in range(bits+6):
        mid = (lo+hi)/2
        above, equal = rank_at(coefficients, mid)
        if above >= rank:
            lo = mid
        elif above+equal >= rank:
            return mid, mid
        else:
            hi = mid
    return lo, hi


def polynomial(coefficients):
    return Poly.from_list(coefficients, x)


def same_root(left, right, left_box, right_box):
    if left_box[0] == left_box[1]:
        return second_cmp(right,left_box[0]) == 0
    if right_box[0] == right_box[1]:
        return same_root(right, left, right_box, left_box)
    lo, hi = max(left_box[0],right_box[0]), min(left_box[1],right_box[1])
    if lo > hi:
        return False
    left_poly, right_poly = polynomial(left), polynomial(right)
    if left_poly.count_roots(*left_box) != 1 or right_poly.count_roots(*right_box) != 1:
        return False
    shared = left_poly.gcd(right_poly)
    return shared.degree() > 0 and shared.count_roots(lo, hi) > 0


def compare_roots(left, right, left_box, right_box):
    bits = 22
    while True:
        if left_box[1] < right_box[0]:
            return -1
        if right_box[1] < left_box[0]:
            return 1
        if same_root(left, right, left_box, right_box):
            return 0
        bits *= 2
        left_box, right_box = enclosure(left, bits=bits), enclosure(right, bits=bits)


def transition():
    names = tuple(k for k in BRANCHES if k not in ("B","P5"))
    assert rank_at(charpoly(blocks(BRANCHES["P5"])[1]), Q_BUDGET)[0] >= 1
    weights = [Q(response(k, True).subs(x, Q_BUDGET)) for k in names]
    budget = 1-Q(response("B", True).subs(x, Q_BUDGET))
    assert all(w > 0 for w in weights)
    candidates = []
    count = 0
    exact_cutoffs = Counter()
    baseline_a = spectral_data(("T",)*2)[0]
    baseline_l = spectral_data(("T",)*5)[1]
    a_cut = enclosure(baseline_a,bits=42)
    l_cut = enclosure(baseline_l,bits=42)

    def compare_to_cutoff(coeffs, baseline, box):
        if second_cmp(coeffs,box[0]) < 0:
            return -1
        if second_cmp(coeffs,box[1]) > 0:
            return 1
        return compare_roots(coeffs,baseline,enclosure(coeffs),box)

    for counts in multisets(weights, budget):
        count += 1
        branches = expand(names, counts)
        a, l = spectral_data(branches)
        assert second_cmp(l,Q_BUDGET) <= 0
        cuts = (compare_to_cutoff(a,baseline_a,a_cut),
                compare_to_cutoff(l,baseline_l,l_cut))
        exact_cutoffs[cuts] += 1
        if second_cmp(a,S3) > 0:
            candidates.append((branches, a, l, enclosure(a), enclosure(l)))
    assert count == 795
    assert sum(exact_cutoffs[1,s] for s in (-1,0)) == 570
    assert not any(y > 0 for _,y in exact_cutoffs)
    print("P4 true cutoffs (A vs G1, L vs G4):",sorted(exact_cutoffs.items()))
    candidates.sort(key=cmp_to_key(lambda a,b: compare_roots(a[2],b[2],a[4],b[4])))
    frontier = []
    best = None
    start = 0
    while start < len(candidates):
        end = start+1
        y = candidates[start]
        while end < len(candidates):
            z = candidates[end]
            if compare_roots(y[2],z[2],y[4],z[4]) != 0:
                break
            end += 1
        group = candidates[start:end]
        records = [z for z in group if best is None or compare_roots(z[1],best[1],z[3],best[3]) > 0]
        if records:
            best = max(records, key=cmp_to_key(lambda a,b: compare_roots(a[1],b[1],a[3],b[3])))
            frontier.append((best,records))
        start = end
    assert len(frontier) == 20 and frontier[-1][0][0] == ("T",)*5
    print(f"P4 {count} feasible budget vectors; {len(candidates)} with adjacency second > sqrt(3)")
    for i, (last, records) in enumerate(frontier,1):
        print(f"P4 {i:2}: {last[0]}  tied eligible {[(r[0]) for r in records if r != last]}")
    assert second_cmp(frontier[0][0][2], 3) > 0
    assert second_cmp(frontier[8][0][2],HIDDEN) == 0
    return frontier


def isomorphic(n, left, right):
    """Exact label bijection, restricted by degrees and neighboring degrees."""
    a, b = [list(map(set,neighbors(n,e))) for e in (left,right)]
    def signatures(adj):
        return [(len(row),tuple(sorted(len(adj[v]) for v in row))) for row in adj]
    ap, bp = signatures(a), signatures(b)
    if Counter(ap) != Counter(bp):
        return False
    candidates = {u: [v for v in range(n) if ap[u] == bp[v]] for u in range(n)}
    order = sorted(range(n), key=lambda u:(len(candidates[u]),-len(a[u])))
    mapping = {}
    used = set()
    def visit(i):
        if i == n:
            return True
        u = order[i]
        for v in candidates[u]:
            if v not in used and all((w in a[u]) == (z in b[v]) for w,z in mapping.items()):
                mapping[u] = v
                used.add(v)
                if visit(i+1):
                    return True
                del mapping[u]
                used.remove(v)
        return False
    return visit(0)


def verify_global_transition(frontier, low_candidates):
    ties = Counter()
    for n,edges,a,l in low_candidates:
        ab,lb = enclosure(a),enclosure(l)
        for i,(best,records) in enumerate(frontier,1):
            if compare_roots(a,best[1],ab,best[3]) > 0:
                continue
            cmp = compare_roots(l,best[2],lb,best[4])
            assert cmp >= 0, (i,n,edges,a,l)
            if cmp == 0:
                for r in records:
                    m, other = hub_graph(tuple(BRANCHES[k] for k in ("B",*r[0])))
                    if m == n and isomorphic(n,edges,other):
                        ties[i] += 1
                        break
                else:
                    raise AssertionError((i,n,edges,"new equality graph"))
            break
        else:
            raise AssertionError((n,edges,"new adjacency record"))
    print("P4 low-degree global merge:",len(low_candidates),"labeled candidates;",
          "isomorphic equality states by stage:",dict(sorted(ties.items())))


def mid_equalities():
    seed = ((0,1),(0,2),(3,4),(3,5))
    classes = {}
    relabelings = list(permutations(range(6)))
    possible_edges = list(combinations(range(6),2))
    for edges in supergraphs(6, seed, 3, inclusive=True):
        a = graph_poly(6,edges)
        if second_cmp(a,1) <= 0:
            continue
        adj = neighbors(6,edges)
        if not any(v >= 3 for u in range(3) for v in adj[u]):
            continue
        key = min(tuple(int(p[j] in adj[p[i]]) for i,j in possible_edges) for p in relabelings)
        classes[key] = (edges, a, graph_poly(6,edges,True), enclosure(a))
    print("P5 middle-plateau classes:",len(classes))
    assert len(classes) == 7
    assert sorted(second_cmp(a,S3) for _,a,_,_ in classes.values()) == [-1]*6+[0]
    for edges, a, l, box in classes.values():
        print("P5 plateau:", edges, a, l, box)
    return list(classes.values())


def endpoint_witnesses():
    for names, a_threshold, l_threshold in (
        (("P2",)*3,1,BETA),
        (("B","B","P2"),2,C),
    ):
        n,e = hub_graph(tuple(BRANCHES[k] for k in names))
        a,l = graph_poly(n,e),graph_poly(n,e,True)
        assert second_cmp(a,a_threshold) == second_cmp(l,l_threshold) == 0
        print("P5 endpoint witness:", names, n,e, a,l)



def one_sided_sign(poly, point, direction):
    signs = shift_signs(Poly(poly, x).clear_denoms()[1].all_coeffs(), point)
    power = next(j for j, value in enumerate(signs) if value)
    return signs[power] * direction**power


def no_interior_root(poly, lo, hi):
    chain = sturm(Poly(poly, x).as_expr(), x)
    def variation(point, direction):
        signs = [one_sided_sign(f, point, direction) for f in chain]
        return sum(a != b for a, b in zip(signs, signs[1:]))
    return variation(lo, 1) == variation(hi, -1)


def strictly_positive(expr, lo, hi, sample):
    numerator, denominator = fraction(cancel(expr))
    assert numerator != 0 and expr.subs(x, sample) > 0, expr
    assert no_interior_root(numerator, lo, hi), expr
    assert no_interior_root(denominator, lo, hi), expr


def symbolic_audit():
    a = {k: response(k, False) for k in BRANCHES}
    l = {k: response(k, True) for k in BRANCHES}
    for k, (kind, roots) in BRANCHES.items():
        hidden = []
        for lap in (False, True):
            coeffs = charpoly(blocks((kind,roots))[lap])
            coupled = l[k]*x-sum(roots) if lap else a[k]
            denominator = Poly(fraction(cancel(coupled))[1], x).monic()
            hidden.append(str(polynomial(coeffs).exquo(denominator).factor_list()[1]))
        print(f"P3 {k}: adjacency={a[k]}  Laplacian={l[k]}  hidden A,L={hidden}")

    short_paths = ("P1","P2","P3","P4")
    rules = [(("P5",),("T",)), (("C4",),("T","T")),
             (("C5","C5"),("T","T","P1")),
             (("C5","P1"),("T","P2")), (("C5","P2"),("T","P3")),
             (("C5","P3"),("T","T")), (("C5","P4"),("T","T"))]
    rules += [(pair,("T",)) for pair in combinations_with_replacement(short_paths,2)]
    lower_a = Q(49,25)
    lower_l = Q(181,50)
    for old, new in rules:
        assert sum(k!="T" for k in new) < sum(k!="T" for k in old)
        assert sum(sum(BRANCHES[k][1]) for k in new) >= sum(sum(BRANCHES[k][1]) for k in old)
        da = sum(a[k] for k in new)-sum(a[k] for k in old)
        dl = cancel(sum(l[k] for k in old)-sum(l[k] for k in new))
        strictly_positive(da,lower_a,2,Q(199,100))
        if old == ("P1","P1"):
            assert dl == 0
        elif old == ("P5",):
            numerator, denominator = fraction(dl)
            pole_poly = polynomial(charpoly(blocks(BRANCHES["P5"])[1]))
            assert rank_at(tuple(pole_poly.all_coeffs()), Q(184,50)) == (1,0)
            assert rank_at(tuple(pole_poly.all_coeffs()), Q(3683,1000)) == (0,0)
            assert numerator.subs(x,Rational(37,10)) > 0 and no_interior_root(numerator,Q(184,50),C)
            tri_poly = polynomial(charpoly(blocks(BRANCHES["T"])[1]))
            assert (pole_poly*tri_poly).rem(Poly(denominator,x)).is_zero
            assert denominator.subs(x,Rational(37,10)) > 0
        else:
            strictly_positive(dl,lower_l,C,Q(37,10))
    print("P3 verified all 17 rewrite rules, with P5 numerator positive down to below its actual pole")
    steps = (("T",), ("C5",), ("T","P1"), ("T","P2"),
             ("T","P3"), ("T","P4"), ("T","T"))
    for index, (old,new) in enumerate(zip(steps,steps[1:])):
        strictly_positive(sum(a[k] for k in new)-sum(a[k] for k in old),lower_a,2,Q(199,100))
        lo = lower_l if index < 5 else Q(367514,100000)
        strictly_positive(sum(l[k] for k in new)-sum(l[k] for k in old),lo,C,Q(37,10))
    assert second_cmp(spectral_data(("T",)*4+("P4",))[1],Q(1831,500)) > 0
    assert second_cmp(spectral_data(("T",)*5)[1],Q(1831,500)) < 0
    assert second_cmp(spectral_data(("T",)*5+("P4",))[1],Q(367514,100000)) > 0
    for small in [(),("P1",),("P2",),("P3",),("P4",)]:
        assert second_cmp(spectral_data(("T",)*4+small)[0],lower_a) < 0
    assert second_cmp(spectral_data(("T",)*3+("C5",))[0],lower_a) < 0
    assert second_cmp(spectral_data(("T",)*5)[0],lower_a) > 0
    assert second_cmp(spectral_data(("T",)*5)[1],lower_l) > 0
    assert second_cmp(spectral_data(("T",)*5)[1],Q_BUDGET) < 0
    print("P3 six universal response orderings, size cutoffs and k=3 order reversal verified")

    assert cancel(l["T"]-2*l["P1"]) == 0
    assert cancel(l["C5"]-2*l["P2"]) == 0
    names = tuple(k for k in l if k!="B")
    common = Poly(1,x)
    for k in names:
        common = common.lcm(Poly(fraction(l[k])[1],x))
    rows = [Poly(cancel(common.as_expr()*l[k]),x) for k in names]
    assert Matrix([[row.nth(i) for row in rows] for i in range(common.degree()+1)]).rank() == 6
    checks = [
        2*a["T"]-a["C5"]-2*a["P1"],
        a["C5"]-3*a["P1"],
        a["T"]-a["P1"]-a["P2"],
        a["T"]+a["P2"]-2*a["P1"]-a["P3"],
        a["T"]+a["P3"]-2*a["P1"]-a["P4"],
        a["T"]+a["P4"]-4*a["P1"],
        2*a["P1"]-a["P4"],
        a["T"]-2*a["P1"],
    ]
    for value in checks:
        strictly_positive(value,lower_a,2,Q(199,100))
    print("P5 exact adjacency inequalities for inverse weak rewrites verified")


def adversarial():
    for k in (4,5,8,12):
        for extra in (("P5",),("P5","C5"),("C5","C5"),("C5","P3"),("P1","P1")):
            old = ("T",)*(k+1)+extra
            a,l = spectral_data(old)
            assert second_cmp(a,Q(49,25)) > 0 and second_cmp(l,C) < 0
            if "P5" in extra:
                new = tuple("T" if b=="P5" else b for b in old)
                ap,lp = spectral_data(new)
                assert compare_roots(ap,a,enclosure(ap),enclosure(a)) > 0
                assert compare_roots(lp,l,enclosure(lp),enclosure(l)) < 0
    paw = spectral_data(())
    assert second_cmp(paw[0],S3) < 0 and second_cmp(paw[1],3) == 0
    print("P3 adversarial P5, C5 and weak-tie family counts: 20; paw polynomials:",paw)


def historical_decimals(frontier):
    recorded = (
        (1786008306,3339876887),(1805515643,3414213562),(1818225373,3483773214),
        (1883951037,3484861953),(1899169469,3555434122),(1904079326,3570930766),
        (1906847184,3584890188),(1929831833,3595590674),(1932160502,3618033989),
        (1936106104,3621163887),(1938129838,3627197748),(1939221893,3632332415),
        (1939722622,3637332162),(1950211173,3638778501),(1951031994,3646866673),
        (1953535310,3651614774),(1954613782,3654756439),(1955183990,3657338543),
        (1955232774,3660307835),(1961525403,3661370648),
    )
    for index, ((best,_),expected) in enumerate(zip(frontier,recorded),1):
        observed = []
        for p in best[1:3]:
            lo,hi = enclosure(p,bits=42)
            assert round(lo*10**9) == round(hi*10**9)
            observed.append(round(lo*10**9))
        if tuple(observed) != expected:
            print("P4 difference in historical rounded table:",index,expected,tuple(observed))
    print("P4 checked 40 historical rounded values against rigorous root intervals")


def save_certificate(path, frontier, middle, low):
    def box_strings(box):
        return list(map(str, box))
    data = {
        "transition": [[dict(branches=r[0],adjacency=r[1],laplacian=r[2],
                             adjacency_box=box_strings(enclosure(r[1],bits=42)),
                             laplacian_box=box_strings(enclosure(r[2],bits=42)))
                        for r in [best]+[r for r in records if r != best]]
                       for best,records in frontier],
        "middle_plateau": [dict(edges=e,adjacency=a,laplacian=l,adjacency_box=box_strings(b))
                           for e,a,l,b in middle],
        "low_degree": dict(zip(("tree_counts","states","strict_high_hits","shape_counts",
                                "shape_counterexamples","deletion_only_counterexamples"),low)),
    }
    path.write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8",newline="\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--only", choices=("branches","low","transition","symbolic","endpoints"))
    parser.add_argument("--certificate", type=Path)
    args = parser.parse_args()
    assert rank_at((1,0,-3), S3) == (0,1)
    assert rank_at((1,-4,1), C) == (0,1)
    assert rank_at((1,-3,3,-1), 1) == (0,3)
    assert rank_at((1,-3,0,4), 2) == (0,2)
    low = frontier = middle = None
    if args.only in (None,"branches"):
        branch_census()
    if args.only in (None,"low"):
        low, low_candidates = low_degree()
    if args.only in (None,"transition"):
        frontier = transition()
        historical_decimals(frontier)
    if args.only in (None,"endpoints"):
        middle = mid_equalities()
        endpoint_witnesses()
    if args.only in (None,"symbolic"):
        symbolic_audit()
        adversarial()
    if low is not None and frontier is not None:
        verify_global_transition(frontier, low_candidates)
    if args.certificate:
        assert low and frontier and middle
        save_certificate(args.certificate, frontier, middle, low)


if __name__ == "__main__":
    main()
