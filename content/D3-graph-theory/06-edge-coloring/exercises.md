---
title: Exercises
---

::: exercise exr:ecol-small {level=1 compute=true}
Find the chromatic index of the cycle $C_n$, of the star $K_{1,n}$, of $K_{2,3}$, of the prism and of the wheel $W_n$ with $n \ge 4$ rim vertices. The prism is the cubic graph made of two triangles $abc$ and $a'b'c'$ and the edges $aa'$, $bb'$ and $cc'$. Check your values for small $n$ with `ChromaticIndex` in `examples/D3/edgecolor`.
:::

::: exercise exr:ecol-line-k4 {level=1}
1. Show that $L(K_4)$ is the octahedron $K_{2,2,2}$.
2. Let $S$ be a set of edges of a graph in which any two edges share an end. Show that all edges of $S$ contain one vertex, or $S$ is the set of edges of a triangle.
3. Deduce that $\omega(L(G)) = \Delta(G)$ for every graph $G$ with $\Delta(G) \ge 3$.
:::

::: exercise exr:ecol-k33 {level=1 compute=true}
Let $K_{3,3}$ have the sides $\{a_1, a_2, a_3\}$ and $\{b_1, b_2, b_3\}$. For an edge coloring $c$ with the colors $1, 2, 3$, write $c(a_i b_j)$ in row $i$ and column $j$ of a $3 \times 3$ table. Show that this gives a bijection between these edge colorings and the Latin squares of order 3, and count them. Check the count with a short program that uses `Proper`.
:::

::: exercise exr:ecol-complete {level=2}
1. Show that $\chi'(K_n) = n - 1$ for even $n$ and $\chi'(K_n) = n$ for odd $n$. Use @thm:fctr-complete-one-factorization and @thm:ecol-overfull.
2. Show that $K_n - e$ is of class two for odd $n \ge 5$. What happens for $n = 3$?
:::

::: exercise exr:ecol-cut-vertex {level=2}
Let $G$ be an $r$-regular graph with $r \ge 1$ that has a cut vertex $v$. Show that $G$ is of class two. Consider a component $C$ of $G - v$ that contains a neighbour of $v$, and the parity of $|C|$.
:::

::: exercise exr:ecol-petersen-line {level=2 compute=true}
Let $P$ be the Petersen graph. Find the number of vertices and of edges of $L(P)$ and its degrees. Use @exr:ecol-line-k4 to find $\omega(L(P))$, and find $\chi(L(P))$. Check your answers with `LineGraph` and `Colorable`.
:::

::: exercise exr:ecol-hamiltonian-tait {level=2}
Show that a cubic graph with a Hamiltonian cycle has a Tait coloring. Show that the prism of @exr:ecol-small and the cube $Q_3$ have Hamiltonian cycles.
:::

::: exercise exr:ecol-greedy-bad {level=2}
Greedy edge coloring takes the edges in a given order and gives each edge the least color that no earlier edge at either end has. Show that for each $\Delta \ge 2$ there is a tree with largest degree $\Delta$ and an order of its edges in which greedy uses $2\Delta - 1$ colors. So the bound of @prop:ecol-greedy-bound is best possible for greedy.
:::

::: exercise exr:ecol-shannon-sharp {level=2}
1. Show that the Shannon triangle with largest degree $\Delta$ has $\chi' = \lfloor 3\Delta/2 \rfloor$, and that for odd $\Delta$ its multiplicity is $\mu = (\Delta + 1)/2$.
2. Show that for odd $\Delta$ the bound of @thm:ecol-vizing-multigraph is one more than the truth for this multigraph.
3. Show that @thm:ecol-vizing-multigraph gives @thm:ecol-shannon for every multigraph with $\mu \le \Delta/2$.
:::

::: exercise exr:ecol-konig-hall {level=3}
Give a third proof of @thm:ecol-konig. Let $G$ be bipartite with sides $X$ and $Y$ and with $\Delta = \Delta(G) \ge 1$.

1. Use Hall's theorem (@thm:hall) to find a matching $M_X$ that covers all vertices of degree $\Delta$ in $X$, and in the same way a matching $M_Y$ for $Y$.
2. Each component of $M_X \cup M_Y$ is a path or an even cycle. Choose edges from each component to get one matching that covers all vertices of degree $\Delta$.
3. Remove this matching and use induction on $\Delta$.
:::

::: exercise exr:ecol-rotation {level=3}
Prove @lem:ecol-fan-rotation.
:::

::: exercise exr:ecol-parity-lemma {level=3}
Let $G$ be a cubic graph with a Tait coloring, and let $S$ be a set of vertices. For each color, show that the number of edges of this color with one end in $S$ and one end outside $S$ has the same parity as $|S|$. Deduce that a cubic graph with a bridge has no Tait coloring.
:::

::: exercise exr:ecol-petersen-parity {level=3}
Number the Petersen graph as in Chapter 4: the outer cycle $u_0 u_1 u_2 u_3 u_4$, the inner edges $v_i v_{i+2}$ and the spokes $u_i v_i$, with indices modulo 5. Suppose that it has a Tait coloring.

1. Use @exr:ecol-parity-lemma with $S = \{u_0, \dots, u_4\}$ to show that one color is on three spokes and the other two colors on one spoke each.
2. Let color 1 be on three spokes, and let $u_j v_j$ and $u_k v_k$ be the other two spokes. Show that $u_j u_k$ and $v_j v_k$ are both edges of color 1.
3. Derive a contradiction.
:::

::: exercise exr:ecol-petersen-vertex {level=3}
Let $P$ be the Petersen graph and $v$ a vertex.

1. Show that $P - v$ is of class two. Use the parity of the number of vertices that a matching covers.
2. Show that no subgraph $H$ of $P - v$ with $\Delta(H) = 3$ is overfull. So @thm:ecol-overfull does not explain the class of $P - v$.
:::

::: exercise exr:ecol-konig-paper {level=4}
D. Kőnig proved in 1916 that regular bipartite graphs have 1-factorizations, and derived his line coloring theorem from this fact [@konig1916]. His step is a regular supergraph, as in @sec:ecol-konig, but without multiple edges. Let $G$ be a bipartite graph with largest degree $\Delta$ and least degree $\delta < \Delta$. Take a second copy $G'$ of $G$, with the sides exchanged, and join each vertex $x$ of degree less than $\Delta$ to its copy $x'$. Show that the result is a simple bipartite graph with least degree $\delta + 1$ that contains $G$. Deduce that $G$ is a subgraph of a $\Delta$-regular simple bipartite graph.
:::

::: exercise exr:ecol-misra-paper {level=4}
J. Misra and D. Gries gave @alg:ecol-misra-gries with a running time of $O(mn)$ [@misra1992].

1. Let the fan stop growing as soon as some color $d$ free at its last vertex is free at $u$, or is the color of an edge $uw$ with $w$ in the fan. Show that the proof of @thm:ecol-misra-gries still works.
2. Keep a table that gives, for each vertex $x$ and each color $\gamma$, the neighbour $y$ with $c(xy) = \gamma$, or none. Keep also a list of the free colors at each vertex. Show that one step of the algorithm then takes time $O(n)$.
:::

::: exercise exr:ecol-shannon-paper {level=4}
Shannon's bound [@shannon1949] has a short proof for even $\Delta$ by 2-factors.

1. Let $G$ be a multigraph without loops with even largest degree $\Delta$. Show that $G$ is a subgraph of a $\Delta$-regular multigraph without loops. Use two copies of $G$.
2. Use @cor:fctr-two-factorable, whose proof by Euler tours works for multigraphs without loops, to color the edges of $G$ with $3\Delta/2$ colors.
3. Why does this method give a weaker bound for odd $\Delta$?
:::

::: exercise exr:ecol-holyer-paper {level=4}
Holyer's paper [@holyer1981] also gives a result on vertex colorings.

1. Show that the problem of @thm:ecol-holyer is in NP.
2. Show that the line graph of a cubic graph is 4-regular.
3. Deduce from @thm:ecol-holyer that the problem of deciding whether a 4-regular graph has a vertex coloring with three colors is NP-complete.
:::
