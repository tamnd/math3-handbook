---
title: Solutions
---

## Check yourself

::: answer chk:ecol-line-graphs
1. The four edges of $K_{1,4}$ share the center, so $L(K_{1,4}) = K_4$. The four edges of $P_5$ form a chain in which each edge meets the next one, so $L(P_5) = P_4$.
2. The edges at a vertex of degree $d$ give $\binom{d}{2}$ edges of $L(G)$. So $L(G)$ has $3 + 3 + 1 + 1 + 1 = 9$ edges.
3. Paths from $x$ start with different edges at $x$, so no single vertex of $L(G)$ stands for $x$. The new vertex $a$ is adjacent in $L(G')$ to exactly the edges at $x$, so it plays the part of $x$. In the same way $b$ plays the part of $y$.
:::

::: answer chk:ecol-konig
1. The edge $uv$ has no color yet, so at most $\Delta - 1$ edges at $u$ have a color. One of the $\Delta$ colors is free.
2. In the triangle $uvx$ with $c(ux) = 1$ and $c(vx) = 2$, color 2 is free at $u$ and color 1 at $v$. The $21$-path from $v$ is $v x u$, and it ends at $u$. After the swap, color 2 is free at $v$ but no longer at $u$. Bipartiteness gives the sides of the path vertices, and this shows that $u$ is not on the path.
3. The vertices of $Q_3$ are the words of three bits, and each edge changes one bit. Give each edge the position of the bit that it changes.
:::

::: answer chk:ecol-vizing
1. The edge $uv_2$ has color 2, and color 2 is not free at $v_0$, since the edge $v_0 a_0$ has it.
2. The color $c_0$ is free at $u$, so the edge of $P$ at $u$ has the other color $d$. This edge is $uv_{j+1}$.
3. Take $P_3$ with the edges $ua$ and $ub$ and the colors $1, 2, 3$. The edge $ua$ gets color 1. For $ub$ the fan is $b, a$, since color 1 of $ua$ is free at $b$. Color $d = 2$ is free at $a$ and at $u$, so the rotation gives $ub$ color 1 and $ua$ color 2. For $K_3$ with the vertices $x, y, z$: $xy$ gets 1. For $xz$ the fan at $x$ is $z, y$, and the rotation with $d = 2$ gives $c(xz) = 1$ and $c(xy) = 2$. For $yz$ the fan at $y$ is $z, x$, and the rotation with $d = 3$ gives $c(yz) = 2$ and $c(xy) = 3$. No path swap is needed.
:::

::: answer chk:ecol-classes
1. Both are of class one. Let the rim be $r_1, \dots, r_n$ in cyclic order and use the colors $1, \dots, n$ modulo $n$. Give the spoke to $r_i$ the color $i$ and the rim edge $r_i r_{i+1}$ the color $i + 2$. At $r_i$ the colors are $i$, $i + 1$ and $i + 2$, which are different for $n \ge 3$. At the hub the colors are $1, \dots, n$.
2. $K_{2n+1}$ has $n(2n + 1) = 2n^2 + n$ edges. After the removal of $n - 1$ edges, $2n^2 + 1$ edges remain. These $n - 1$ edges have at most $2n - 2$ ends, so some vertex keeps degree $2n$. So $\Delta = 2n$, and $2n^2 + 1 > 2n \cdot n$.
3. $K_4$ has an even number of vertices, so it is not overfull. It is of class one: the three perfect matchings $\{12, 34\}$, $\{13, 24\}$ and $\{14, 23\}$ are the color classes. $K_4$ with one edge subdivided is overfull, by @fig:ecol-overfull, so it is of class two.
:::

::: answer chk:ecol-multigraphs
1. With $\Delta = 5$ the pairs have 2, 2 and 3 edges, seven in all, and any two of them share an end. Give them the colors $1, \dots, 7$.
2. Vizing's bound gives $6 + 2 = 8$, and Shannon's bound gives 9. Vizing's bound is better.
3. Kőnig's proof uses only the colors free at each vertex and the paths in two colors, and these work with parallel edges. A fan speaks of the color of the edge $uv_i$, and it moves this color to $uv_{i-1}$. With parallel edges, $uv_i$ is not one edge, and the color may already be on another edge from $u$ to $v_{i-1}$.
:::

::: answer chk:ecol-tait
1. $10 + 11 = 01$. Also $01 + 10 = 11$ and $11 + 11 = 00$.
2. For $K_4$ with the vertices $1, 2, 3, 4$, use the three perfect matchings of the answer to @chk:ecol-classes as color classes. For $Q_3$, use the coloring of the answer to @chk:ecol-konig.
3. The three edges at a vertex of $G$ have the colors $01$, $10$ and $11$. Two of them, $10$ and $11$, have first bit 1.
:::

## Exercises

::: solution exr:ecol-small
The cycle $C_n$ has $\chi' = 2$ for even $n$, with alternating colors, and $\chi' = 3$ for odd $n$, since it is regular of odd order. The star has $\chi'(K_{1,n}) = n$, since all edges meet at the center. $K_{2,3}$ has $\chi' = 3$ by @thm:ecol-konig. The prism has the Hamiltonian cycle $a b c c' b' a' a$. Its edges get the colors 1 and 2 in turn, and the other edges $ac$, $bb'$ and $a'c'$ form a perfect matching with color 3. So $\chi' = 3$. The wheel $W_n$ has $\chi' = n$ by the coloring of the answer to @chk:ecol-classes.
:::

::: solution exr:ecol-line-k4
1. $K_4$ has six edges, and each edge is disjoint from one other edge only, the opposite one. So $L(K_4)$ is $K_6$ minus a perfect matching, which is $K_{2,2,2}$.
2. Let $ab$ be in $S$. If all edges of $S$ contain $a$, or all contain $b$, we are done. Otherwise $S$ has an edge $e$ that does not contain $a$ and an edge $f$ that does not contain $b$. Then $e = bx$ and $f = ay$, since they meet $ab$. Also $e$ and $f$ share an end, so $x = y$. Any further edge of $S$ meets $ab$, $bx$ and $ax$, so it has two of the ends $a$, $b$, $x$. So $S$ is the triangle $abx$.
3. A clique of $L(G)$ is a set $S$ as in part 2. The edges at one vertex give at most $\Delta(G)$ elements, and a triangle gives $3 \le \Delta(G)$. The edges at a vertex of largest degree form a clique of size $\Delta(G)$.
:::

::: solution exr:ecol-k33
The three edges at $a_i$ have different colors, so row $i$ contains $1, 2, 3$ once each. The three edges at $b_j$ have different colors, so column $j$ does too. Conversely, a Latin square gives an edge coloring in the same way. A Latin square of order 3 is fixed by its first row and its second row. The first row is one of $3! = 6$ orders, and the second row is one of the two cyclic shifts of the first. So there are 12 edge colorings with the colors $1, 2, 3$.
:::

::: solution exr:ecol-complete
1. For even $n$, a 1-factorization of $K_n$ has $n - 1$ perfect matchings, and they form the color classes. For odd $n$, $K_n$ is regular of odd order, so it is of class two by @thm:ecol-overfull, and $\chi'(K_n) = n$.
2. $K_n - e$ has $n(n - 1)/2 - 1$ edges, and $\Delta = n - 1$, since $n \ge 4$. It is overfull if
$$ \frac{n(n - 1)}{2} - 1 > (n - 1) \cdot \frac{n - 1}{2} , $$
that is, $(n - 1)/2 > 1$, or $n > 3$. So it is of class two for odd $n \ge 5$. For $n = 3$, $K_3 - e$ is the path $P_3$, which is of class one.
:::

::: solution exr:ecol-cut-vertex
Suppose that $G$ has an edge coloring with $r$ colors. Each vertex has $r$ edges with different colors, so each color class is a perfect matching. The components of $G - v$ that contain no neighbour of $v$ are components of $G$. Since $v$ is a cut vertex, at least two components of $G - v$ contain neighbours of $v$. Let $C$ be one of them, and let $s$ be the number of edges from $v$ to $C$. Then $1 \le s \le r - 1$.

Let $M$ be a color class. The vertices of $C$ are covered by edges of $M$ inside $C$, in pairs, and possibly by one edge of $M$ from $v$. So $|C|$ is odd if the edge of $M$ at $v$ goes to $C$, and even otherwise. This happens for $s \ge 1$ of the colors, and the other case for $r - s \ge 1$ colors. This is a contradiction.
:::

::: solution exr:ecol-petersen-line
$L(P)$ has 15 vertices. Each edge $uv$ has $d(u) + d(v) - 2 = 4$ neighbours, so $L(P)$ is 4-regular with 30 edges. The Petersen graph has no triangle, so by @exr:ecol-line-k4 its cliques in $L(P)$ lie at one vertex, and $\omega(L(P)) = 3$. By @thm:ecol-line-chromatic and @thm:ecol-petersen-class-two, $\chi(L(P)) = 4$. The program agrees: `LineGraph` gives 15 vertices and 30 edges. The function `Colorable` looks for an edge coloring, and on $P$ it is false with three colors and true with four.
:::

::: solution exr:ecol-hamiltonian-tait
A cubic graph has an even number of vertices, since the degrees add up to $3n$, which is even. So the Hamiltonian cycle has even length, and its edges get the colors $01$ and $10$ in turn. Each vertex has one more edge, so the other edges form a perfect matching. Give them the color $11$. For the prism, see the solution to @exr:ecol-small. For $Q_3$, the cycle $000, 001, 011, 010, 110, 111, 101, 100$ is Hamiltonian.
:::

::: solution exr:ecol-greedy-bad
Take an edge $uv$. Give $u$ the further neighbours $p_1, \dots, p_{\Delta - 1}$, which are leaves. Give $v$ the further neighbours $w_1, \dots, w_{\Delta - 1}$, and give each $w_j$ the further neighbours $q_{j,1}, \dots, q_{j, \Delta - 1}$, which are leaves. This tree has largest degree $\Delta$.

First take the edges at $u$ to the leaves. They get $1, \dots, \Delta - 1$. Then take the edges at each $w_j$ to its leaves. They get $1, \dots, \Delta - 1$ too. Then take $vw_1, \dots, vw_{\Delta - 1}$ in this order. When $vw_j$ comes, $w_j$ has the colors $1, \dots, \Delta - 1$, and $v$ has the colors $\Delta, \dots, \Delta + j - 2$. So $vw_j$ gets $\Delta + j - 1$. At the end $u$ has $1, \dots, \Delta - 1$ and $v$ has $\Delta, \dots, 2\Delta - 2$, so $uv$ gets $2\Delta - 1$.
:::

::: solution exr:ecol-shannon-sharp
1. Any two of its $\lfloor 3\Delta/2 \rfloor$ edges share an end, so $\chi' \ge \lfloor 3\Delta/2 \rfloor$, and @thm:ecol-shannon gives equality. For odd $\Delta$, the largest number of parallel edges is $\lceil \Delta/2 \rceil = (\Delta + 1)/2$.
2. For odd $\Delta$, $\Delta + \mu = (3\Delta + 1)/2$, while $\lfloor 3\Delta/2 \rfloor = (3\Delta - 1)/2$.
3. If $\mu \le \Delta/2$, then $\Delta + \mu \le 3\Delta/2$. The chromatic index is an integer, so $\chi' \le \lfloor 3\Delta/2 \rfloor$.
:::

::: solution exr:ecol-konig-hall
1. Let $X_\Delta$ be the set of vertices of degree $\Delta$ in $X$, and let $S \subseteq X_\Delta$. Exactly $\Delta |S|$ edges start in $S$, and they end in $N(S)$. Each vertex of $N(S)$ is an end of at most $\Delta$ edges. So $\Delta |S| \le \Delta |N(S)|$, and Hall's theorem, for $X_\Delta$ and its edges to $Y$, gives $M_X$. In the same way we get $M_Y$.
2. Each vertex meets at most one edge of $M_X$ and one of $M_Y$, so the components are paths and cycles with alternating edges, and the cycles are even. On a cycle, take the edges of $M_X$. They cover the cycle. Let $Q$ be a path, and let $z$ be an end of $Q$. If the edge of $Q$ at $z$ is in $M_X$, then $z$ meets no edge of $M_Y$. So if $z$ is in $Y$, then $z$ has degree less than $\Delta$. In the same way, if the end edge is in $M_Y$ and $z$ is in $X$, then $z$ has degree less than $\Delta$. If $Q$ has an odd number of edges, both end edges are in the same matching, and this matching covers $Q$. If $Q$ has an even number of edges, both ends lie on the same side. If it is $X$, take the edges of $M_X$ on $Q$. They miss only the end whose edge is in $M_Y$, and this end has degree less than $\Delta$. If it is $Y$, take the edges of $M_Y$.
3. Let $M$ be the matching of part 2. Then $G - M$ has largest degree $\Delta - 1$. By induction it has an edge coloring with $\Delta - 1$ colors, and $M$ gets one more color. For $\Delta = 1$, $G$ is a matching.
:::

::: solution exr:ecol-rotation
Let $\gamma_i$ be the old color of $uv_i$ for $1 \le i \le k$. Only the edges $uv_0, \dots, uv_k$ change. So we check the vertices $u, v_0, \dots, v_k$.

At $u$ the colors $\gamma_1, \dots, \gamma_k$ stay on edges at $u$, and $d$ is added. The color $d$ was free at $u$, so the colors at $u$ are still different. Let $0 \le i \le k - 1$. At $v_i$ only the edge $uv_i$ changes, and its new color $\gamma_{i+1}$ was free at $v_i$ by the definition of a fan. At $v_k$ only $uv_k$ changes, and its new color $d$ was free at $v_k$. So the coloring is proper. Every edge that had a color still has one, and $uv_0$ has the color $\gamma_1$.
:::

::: solution exr:ecol-parity-lemma
Let $M$ be a color class. Each vertex meets all three colors, so $M$ is a perfect matching. The edges of $M$ inside $S$ cover an even number of vertices of $S$, and each other vertex of $S$ meets one edge of $M$ that leaves $S$. So the number of edges of $M$ that leave $S$ is $|S|$ minus an even number.

Let $e$ be a bridge, and let $S$ be the vertex set of one component of $G - e$. Then $e$ is the only edge that leaves $S$. Its color appears once on this cut, and the other two colors appear 0 times. These numbers have different parities, which contradicts the first part.
:::

::: solution exr:ecol-petersen-parity
1. The edges that leave $S$ are the five spokes. By @exr:ecol-parity-lemma each color is on an odd number of spokes. Three odd numbers that add up to 5 are $3$, $1$ and $1$ in some order.
2. A vertex $u_i$ whose spoke has color 1 has no other edge of color 1. The vertex $u_j$ has one edge of color 1, and it lies on the outer cycle. Its other end is an outer vertex whose spoke does not have color 1, so it is $u_k$. In the same way, the edge of color 1 at $v_j$ is an inner edge, and it goes to $v_k$.
3. The edge $u_j u_k$ gives $k = j \pm 1$, and the edge $v_j v_k$ gives $k = j \pm 2$, modulo 5. Both cannot hold. So the Petersen graph has no Tait coloring.
:::

::: solution exr:ecol-petersen-vertex
1. $P - v$ has 9 vertices: the three neighbours of $v$ have degree 2, and the other six have degree 3. Suppose that $P - v$ has an edge coloring with three colors. Each color class $M$ covers all six vertices of degree 3. It covers an even number of vertices, so it covers 0 or 2 of the three vertices of degree 2. Each vertex of degree 2 is covered by two of the three classes, so the three classes cover 6 such vertices in all. So each class covers exactly two of them, and each color is free at exactly one vertex of degree 2. Put $v$ back and give each edge $vx$ the color that is free at $x$. These three colors are different, so this is an edge coloring of $P$ with three colors, which contradicts @thm:ecol-petersen-class-two.
2. Let $H$ have $n_H$ vertices, $n_H$ odd, and suppose that $H$ has more than $3(n_H - 1)/2$ edges. For $n_H = 9$, $H$ needs more than 12 edges, but $P - v$ has 12. For $n_H = 7$, $H$ needs more than 9 edges. Seven vertices of $P$ span $15 - 9 + e$ edges, where $e \le 2$ is the number of edges among the other three vertices, since $P$ has no triangle. So they span at most 8 edges. For $n_H = 5$, $H$ needs more than 6 edges. A graph with five vertices and 6 edges has a cycle. If it has no cycle of length at most 4, the cycle has length 5, and a sixth edge is a chord of it, which gives a cycle of length 3 or 4. But $P$ has girth 5. For $n_H \le 3$, $H$ cannot have $\Delta(H) = 3$.
:::

::: solution exr:ecol-konig-paper
Let $G$ have the sides $X$ and $Y$, and let $G'$ have the copies $X'$ and $Y'$. The new graph has the sides $X \cup Y'$ and $Y \cup X'$. The edges of $G$ and of $G'$ go between these sides, and so does each new edge $xx'$ or $yy'$. A new edge joins a vertex to its copy, so it is not parallel to an old edge. A vertex of degree less than $\Delta$ gains one edge, and a vertex of degree $\Delta$ gains none. So the least degree becomes $\delta + 1$, and the largest stays $\Delta$. After $\Delta - \delta$ such steps the graph is $\Delta$-regular, simple and bipartite, and it contains $G$.
:::

::: solution exr:ecol-misra-paper
1. The proof uses the maximality of the fan only once: if $d$ is not free at $u$, then the edge $uw$ of color $d$ has $w$ in the fan. The fan of part 1 stops only when this holds or $d$ is free at $u$.
2. The table gives the edge of a color at a vertex in time $O(1)$, and the lists give a free color in time $O(1)$. A mark on the fan vertices tests membership in time $O(1)$. The fan has at most $\Delta + 1 \le n$ vertices, so it grows in time $O(n)$. The path has at most $n$ vertices, and the table follows it in time $O(n)$. A swap changes the free colors only at the two ends of the path, and it changes two table entries for each edge. The rotation changes at most $n$ edges. So one step takes time $O(n)$, and the algorithm takes time $O(mn)$, after the tables are built in time $O(n\Delta) \le O(mn)$.
:::

::: solution exr:ecol-shannon-paper
1. Take a copy $G'$ of $G$, and join each vertex $x$ to its copy $x'$ by $\Delta - d(x)$ new parallel edges. Then every vertex has degree $\Delta$, and no loop arises.
2. The regular multigraph splits into $\Delta/2$ 2-factors. Each 2-factor is a union of disjoint cycles, some of which may have length 2. A cycle of even length needs two colors and one of odd length three. So each 2-factor needs at most three colors of its own, and $3\Delta/2$ colors suffice. Restrict to $G$.
3. A regular multigraph of odd degree has no 2-factorization, since a 2-factorization gives each vertex even degree. The method then needs $\Delta + 1$ in place of $\Delta$, and gives $3(\Delta + 1)/2$, which is 2 more than $\lfloor 3\Delta/2 \rfloor = (3\Delta - 1)/2$.
:::

::: solution exr:ecol-holyer-paper
1. A coloring with three colors is a certificate. It has one color for each edge, and it can be checked in time $O(m)$.
2. An edge $uv$ of a cubic graph has $d(u) + d(v) - 2 = 4$ neighbours in the line graph.
3. Given a cubic graph $G$, build $L(G)$ in polynomial time. By @thm:ecol-line-chromatic, $G$ has an edge coloring with three colors if and only if $L(G)$ has a vertex coloring with three colors. So an algorithm for 4-regular graphs decides the problem of @thm:ecol-holyer. The problem for 4-regular graphs is in NP by the same certificate argument, so it is NP-complete.
:::
