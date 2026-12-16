---
title: Summary
---

- The dual $G^{*}$ of a connected plane graph has a vertex in each face and an edge across each edge. It has $f$ vertices, $m$ edges and $n$ faces, and a bridge of $G$ gives a loop of $G^{*}$. A plane triangulation with $n$ vertices has $3n - 6$ edges, and for $n \ge 4$ it is 3-connected.
- $H$ is a topological minor of $G$ if $G$ contains a subdivision of $H$, and a minor if $H$ arises by deletions and contractions. A topological minor is a minor. For $K_{3,3}$ the converse holds, and a $K_5$ minor gives a subdivision of $K_5$ or of $K_{3,3}$. Planar graphs are minor-closed.
- Kuratowski's theorem: a graph is planar if and only if it has no subdivision of $K_5$ or $K_{3,3}$. Thomassen's proof: a smallest counterexample is 3-connected, an edge $e$ with $G/e$ 3-connected exists, and a drawing of $G/e$ extends to $G$ unless a Kuratowski subgraph appears. Wagner's theorem is the same statement with minors.
- Tutte's theorem: fix a face cycle of a 3-connected planar graph on a convex polygon and put each other vertex at the average of its neighbours. The linear system has one solution, and it is a convex drawing. Fáry's theorem follows: every planar graph has a drawing with straight edges.
- The test of Demoucron, Malgrange and Pertuiset adds one path of a fragment at a time, into a face that admits it, and prefers a fragment with only one admissible face. It decides planarity in polynomial time. Deleting the edges that are not needed for nonplanarity leaves a Kuratowski subgraph as a certificate.
- The four color theorem is proved with an unavoidable set of reducible configurations. Discharging starts from the charges $\deg(v) - 6$, whose sum is $-12$. Wernicke's theorem: a triangulation with least degree 5 has an edge with degrees 5 and 5, or 5 and 6.
- A rotation system gives face walks and the genus $g = (2 - n + m - f)/2$, a nonnegative integer. Graphs of genus $g \ge 1$ are $H(g)$-colorable, and $K_{H(g)}$ shows that this is best possible, by the theorem of Ringel and Youngs. $K_7$ lies on the torus.
- Gonthier's proof of the four color theorem is checked by Coq. It defines planar maps by Euler's formula and checks the configurations by computation inside the proof.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $G^{*}$ | the dual of a plane graph G, with a vertex in each face of G and an edge across each edge of G | @sec:kur-plane-graphs |
| $G/e$ | the graph G/e that the contraction of the edge e of G gives | @sec:kur-kuratowski |
| $\gamma(G)$ | the genus of a connected graph G, the least genus of a rotation system of G, as gamma(G) | @sec:kur-heawood |
| $H(g)$ | the Heawood number of the genus g, the floor of (7 + sqrt(1 + 48g))/2, as H(g) | @sec:kur-heawood |
