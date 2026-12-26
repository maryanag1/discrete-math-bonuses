import csv
import random

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components, shortest_path

N, M, g = 10000, 50000, 20
size = N // g

def generate(p, q, seed=42):
    rng = random.Random(seed)
    edges = set()
    while len(edges) < M:
        u = rng.randrange(N)
        j = u // size if rng.random() < p else rng.randrange(g)
        v = j * size
        if rng.random() >= q:
            v += rng.randrange(size)
        if u != v:
            edges.add((u, v))
    return sorted(edges)

def analyse(edges, removed=()):
    removed = set(removed)
    keep = np.array([v for v in range(N) if v not in removed])
    u, v = np.array(edges).T
    A = csr_matrix((np.ones(len(u)), (u, v)), shape=(N, N))
    A = (A + A.T)[keep, :][:, keep]
    nc, labels = connected_components(A, directed=False)
    sizes = np.bincount(labels)
    big = np.flatnonzero(labels == sizes.argmax())

    rng = np.random.default_rng(2026)
    sources = rng.choice(big, min(200, len(big)), replace=False)
    D = shortest_path(A, directed=False, unweighted=True, indices=sources)
    E = D[:, big]
    i, j = np.unravel_index(E.argmax(), E.shape)
    diameter = int(E[i, j])
    upper = 2 * int(E.max(axis=1).min())
    witness = (int(keep[sources[i]]), int(keep[big[j]]))

    # Выборка из 200 000 пар.
    sources = rng.choice(len(keep), 200, replace=True)
    D = shortest_path(A, directed=False, unweighted=True, indices=sources)
    targets = rng.integers(0, len(keep)-1, (200, 1000))
    targets += targets >= sources[:, None]
    pairs = D[np.arange(200)[:, None], targets]
    good = np.count_nonzero(pairs <= 6)
    return (sorted(map(int, sizes), reverse=True), diameter,
            upper, witness, int(good))

def hubs(edges):
    degree = np.bincount(np.array(edges).ravel(), minlength=N)
    return sorted(range(N), key=lambda x: (-degree[x], x))[:20]

def run(p,q):
    E = generate(p,q)
    internal = sum(u//size == v//size for u,v in E)/M
    H = hubs(E)
    print(p, q, internal, "all", analyse(E),
          "removed", analyse(E,H), "hubs", H, flush=True)

if __name__ == '__main__':
    with open('links_hw2.csv', 'w', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(['from', 'to'])
        writer.writerows(generate(.85, .2))
    for p,q in [(.85,.2),(0,0),(.5,.2),(.85,0)]:
        run(p,q)
