---
title: Answers to the milestone check
---

These are the answers to @sec:d3-milestone-check. After each answer, the brackets name the sections to read again. Another correct proof or construction is also right.

## Connectivity and matchings

1. The paths $000, 100, 110, 111$ and $000, 010, 011, 111$ and $000, 001, 101, 111$ share only their ends. A fourth path would leave $000$ by a fourth edge, but $000$ has degree 3. The three neighbours $100$, $010$ and $001$ of $000$ separate it from $111$, and no two vertices do. Menger's theorem says that the smallest size of a separating set equals the largest number of such paths, here 3. (@sec:kcon-separators and @sec:kcon-menger.)
2. The blocks are the triangle $abv$, the triangle $cdv$ and the edge $ce$. The cut vertices are $v$ and $c$. The block tree is a path: the block $abv$, the vertex $v$, the block $cdv$, the vertex $c$, and the block $ce$. (@sec:kcon-blocks.)
3. Take $S = \{z\}$. Then $G - S$ has the three triangles as odd components, so $\operatorname{odd}(G - S) - |S| = 2$, and the Tutte-Berge formula gives at most $(10 - 2)/2 = 4$ edges in a matching. The matching $\{zx, yy'\}$ in the first triangle $xyy'$, with one edge in each of the other two triangles, has 4 edges. So the largest size is 4. (@sec:gmat-tutte and @sec:gmat-tutte-berge.)
4. Take a vertex $v$ and three copies of $K_4$ with one edge subdivided. Join $v$ to the subdividing vertex of each copy. Every vertex has degree 3, and the graph has 16 vertices. Each copy has 5 vertices, so $G - v$ has three odd components, and Tutte's condition fails for $S = \{v\}$. The three edges at $v$ are bridges, so the graph fails the hypothesis "no bridge" of Petersen's theorem. (@sec:fctr-petersen.)

## Cycles and colorings

5. Delete the $m$ vertices of the smaller part. This leaves $n > m$ isolated vertices. A Hamiltonian graph has at most $|S|$ components after the deletion of a set $S$, so $K_{m,n}$ is not Hamiltonian. In $K_{3,3}$ the nonadjacent pairs lie in one part, and their degrees add up to $3 + 3 = 6 = n$. So the closure adds all of them, and the closure is $K_6$. By the theorem of Bondy and Chvátal, $K_{3,3}$ is Hamiltonian, as the cycle around the hexagon shows. (@sec:ham-closure and @sec:ham-toughness.)
6. $M(G)$ has $2n + 1$ vertices and $3m + n$ edges, so $M(C_5)$ has 11 vertices and 20 edges. Its chromatic number is $\chi(C_5) + 1 = 4$. It has no triangle, since Mycielski's construction keeps a graph triangle-free, and it has the 4-cycle $v_1 v_2 v_3 u_2$, since the copy $u_2$ of $v_2$ is joined to the neighbours $v_1$ and $v_3$ of $v_2$. So its shortest cycle has length 4. (@sec:vcol-mycielski.)
7. $K_5$ has 10 edges, and a matching in it has at most 2 edges. So four colors cover at most 8 edges, and $\chi'(K_5) = 5$: the graph is overfull, so it is of class two. $K_{3,4}$ is bipartite with $\Delta = 4$, so $\chi'(K_{3,4}) = 4$ by Kőnig's theorem. (@sec:ecol-konig and @sec:ecol-classes.)
8. Let $x$ and $y$ be the two vertices of one part. Give $x$ the list $\{1, 2\}$, $y$ the list $\{3, 4\}$, and the four other vertices the lists $\{1, 3\}$, $\{1, 4\}$, $\{2, 3\}$ and $\{2, 4\}$. Each choice of colors for $x$ and $y$ uses up the whole list of one other vertex. Not every planar graph is 4-choosable: Voigt built a planar graph that is not. Thomassen proved that every planar graph is 5-choosable. (@sec:lcol-two-choosable, @sec:lcol-thomassen and @sec:lcol-voigt.)

## Extremal and directed

9. By Turán's theorem the largest graph with 10 vertices and no $K_4$ is the Turán graph $T(10, 3)$, with the parts of sizes 4, 3 and 3. It has $45 - 6 - 3 - 3 = 33$ edges. By Mantel's theorem a graph with 7 vertices and no triangle has at most $\lfloor 49/4 \rfloor = 12$ edges, and $K_{3,4}$ attains this. (@sec:tur-mantel and @sec:tur-turan.)
10. Yes. The sum is $10 = \binom{5}{2}$, and the sums of the first $k$ terms are $0, 1, 4, 7, 10$, which are at least $\binom{k}{2} = 0, 1, 3, 6, 10$. So Landau's condition holds. In a tournament for it, $v_1$ loses every game, $v_2$ beats only $v_1$, and $v_3$, $v_4$, $v_5$ beat $v_1$ and $v_2$ and form a directed 3-cycle. (@sec:dig-kings-scores.)

## Linear algebra

11. Delete one row and the same column of the Laplacian $L = 4I - J$ of $K_4$. The cofactor is $\det \begin{bmatrix} 3 & -1 & -1 \\ -1 & 3 & -1 \\ -1 & -1 & 3 \end{bmatrix} = 16$. The eigenvalues of $L$ are 0 and three times 4, so the count is $(4 \cdot 4 \cdot 4)/4 = 16$. Both agree with Cayley's formula $4^{4 - 2}$. (@sec:gmx-matrix-tree.)
12. The eigenvalue $k = 3$ has multiplicity 1. The other two are the roots of $x^2 - (a - c)x - (k - c) = x^2 + x - 2$, which are $r = 1$ and $s = -2$. Their multiplicities $f$ and $g$ satisfy $f + g = 9$ and $3 + f - 2g = 0$, since the trace of $A$ is 0. So $f = 5$ and $g = 4$. (@sec:srg-eigenvalues.)

## Planarity

13. Suppose $K_{3,3}$ is drawn in the plane. It has no triangle, so each face has at least 4 edges on its boundary, and $4f \le 2m = 18$. Euler's formula gives $f = 2 - 6 + 9 = 5$, but $4 \cdot 5 > 18$. For the Petersen graph each face has at least 5 edges, so $5f \le 2m = 30$ and $f \le 6$. Euler's formula gives $f = 2 - 10 + 15 = 7$, a contradiction. (@sec:kur-plane-graphs.)
14. Delete the diagonal $\{0, 4\}$. Take the parts $\{1, 3, 6\}$ and $\{2, 5, 7\}$. The edges $12$, $15$, $32$, $37$, $62$, $65$ and $67$ join them directly, and the paths $1, 0, 7$ and $3, 4, 5$ join the last two pairs. A subdivision of $K_5$ needs five vertices of degree 4, but $V_8$ is cubic. So $V_8$ is not planar, and its Kuratowski subgraphs are subdivisions of $K_{3,3}$. (@sec:kur-minors and @sec:kur-kuratowski.)
15. The fourth vertex is the average of its three neighbours, $(1, 1)$. The Heawood number is $H(2) = \lfloor (7 + \sqrt{97})/2 \rfloor = 8$. The graph $K_8$ has genus $\lceil 4 \cdot 5 / 12 \rceil = 2$ by the theorem of Ringel and Youngs, and it needs 8 colors. (@sec:kur-tutte-embedding and @sec:kur-heawood.)
