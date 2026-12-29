"""C17, Chapter 7: small exact helpers for the figures of polyhedra.

polytope(A, b) lists the vertices of the bounded polyhedron A x <= b in R^3 (or R^2) by solving each set of d rows,
the edges as the pairs of vertices whose common tight rows have rank d - 1, and the facets as the rows whose tight
vertices span a set of dimension d - 1, each with its vertices in cyclic order. bfs(n, edges, s) gives the distances
from s in the graph.
"""

import itertools
from collections import deque

import numpy as np

EPS = 1e-9


def polytope(A, b):
    A, b = np.asarray(A, float), np.asarray(b, float)
    m, d = A.shape
    verts = []
    for rows in itertools.combinations(range(m), d):
        M = A[list(rows)]
        if abs(np.linalg.det(M)) < EPS:
            continue
        x = np.linalg.solve(M, b[list(rows)])
        if np.all(A @ x <= b + EPS) and not any(np.allclose(x, y) for y in verts):
            verts.append(x)
    tight = [frozenset(np.flatnonzero(np.abs(A @ x - b) < 1e-7)) for x in verts]
    edges = []
    for i, j in itertools.combinations(range(len(verts)), 2):
        common = sorted(tight[i] & tight[j])
        if common and np.linalg.matrix_rank(A[common]) == d - 1:
            edges.append((i, j))
    facets = {}
    for r in range(m):
        idx = [i for i in range(len(verts)) if r in tight[i]]
        if len(idx) < d:
            continue
        pts = np.array([verts[i] for i in idx])
        if np.linalg.matrix_rank(pts[1:] - pts[0]) != d - 1:
            continue
        if d == 3:
            c = pts.mean(axis=0)
            n = A[r] / np.linalg.norm(A[r])
            e1 = pts[0] - c
            e1 /= np.linalg.norm(e1)
            e2 = np.cross(n, e1)
            idx.sort(key=lambda i: np.arctan2((verts[i] - c) @ e2, (verts[i] - c) @ e1))
        facets[r] = idx
    return verts, tight, edges, facets


def bfs(n, edges, s):
    adj = [[] for _ in range(n)]
    for i, j in edges:
        adj[i].append(j)
        adj[j].append(i)
    dist, prev, queue = [-1] * n, [-1] * n, deque([s])
    dist[s] = 0
    while queue:
        x = queue.popleft()
        for y in adj[x]:
            if dist[y] < 0:
                dist[y], prev[y] = dist[x] + 1, x
                queue.append(y)
    return dist, prev


def find(verts, p):
    hits = [i for i, x in enumerate(verts) if np.allclose(x, p)]
    assert len(hits) == 1, p
    return hits[0]
