---
title: Spanning trees in D3
---

## Spanning trees in D3 {#sec:pidm-link-d3 link=D3}

This section links the chapter to the graph theory volume, and the rest of the book does not depend on it. D3, Chapter 10 proves the [[matrix-tree-theorem|matrix-tree theorem]] of Kirchhoff (@thm:gmx-matrix-tree): for a connected graph $G$ and any vertex $v$, the determinant $\det L_v$ of the reduced Laplacian is the number $\tau(G)$ of [[spanning-tree|spanning trees]] of $G$, the trees inside $G$ that contain all its vertices. With @thm:pidm-critical-order this gives
$$ |K(G)| = \det L_q = \tau(G) . $$
So the critical group is a group whose order is the number of spanning trees, and by @thm:pidm-recurrent-group the recurrent configurations of the sandpile are as many as the spanning trees.

The examples of @sec:pidm-critical agree with the counts of D3. The cycle $C_n$ has $n$ spanning trees, one for each edge left out, and $K(C_n) \cong \mathbb{Z}/n$ (@prop:pidm-cycle). The complete graph $K_n$ has $n^{n-2}$ spanning trees by Cayley's formula (@cor:gmx-cayley-third), and $K(K_n) \cong (\mathbb{Z}/n)^{n-2}$ (@prop:pidm-complete). The square with a diagonal is $K_4$ minus an edge, and @fig:gmx-cauchy-binet shows its $8$ spanning trees, with other names for the vertices; its critical group is $\mathbb{Z}/8$. The wheels of @exr:pidm-compute have $16, 45, 121, 320, \dots$ spanning trees.

The two volumes see the same determinant from two sides. D3 expands $\det L_v$ by the Cauchy-Binet formula (@thm:gmx-cauchy-binet) into a sum with one term $1$ for each spanning tree. This chapter reduces $L_q$ to its Smith normal form, and the invariant factors split the number $\tau(G)$ into the orders of cyclic groups. The count $\tau(G)$ does not fix the group: the cycle $C_{16}$ and the complete graph $K_4$ both have $16$ spanning trees, but their critical groups are $\mathbb{Z}/16$ and $\mathbb{Z}/4 \oplus \mathbb{Z}/4$.
