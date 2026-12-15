---
title: Exercises
---

::: exercise exr:ham-small {level=1}
Which of these graphs are Hamiltonian, and which are traceable: the star $K_{1,3}$, the complete bipartite graph $K_{2,3}$, the wheel $W_n$ for $n \ge 3$, the cube $Q_3$ and the pentagonal prism?
:::

::: exercise exr:ham-closure-small {level=1 compute=true}
Use `examples/D3/hamilton`.

1. Build the graph of @fig:ham-closure, with the edge list of its figure program, and check that `Closure` returns $K_7$ and `Chvatal` returns false.
2. Run `HeldKarp` on this graph and on the Petersen graph.
3. Run `Toughness` on the cycle $C_8$ and on $K_{3,5}$, and compare with @chk:ham-toughness and @exr:ham-tough-kmn.
:::

::: exercise exr:ham-tough-kmn {level=1}
Let $1 \le m \le n$ and $n \ge 2$. Show that $t(K_{m,n}) = m/n$. For which $m$ and $n$ is $K_{m,n}$ 1-tough?
:::

::: exercise exr:ham-ore-edges {level=2}
Let $G$ have $n \ge 3$ vertices and at least $\binom{n-1}{2} + 2$ edges. Prove that $G$ satisfies Ore's condition, so it is Hamiltonian. Find a graph with $\binom{n-1}{2} + 1$ edges that is not Hamiltonian.
:::

::: exercise exr:ham-kmn {level=2}
Prove that $K_{m,n}$ is Hamiltonian if and only if $m = n \ge 2$, and traceable if and only if $\lvert m - n \rvert \le 1$.
:::

::: exercise exr:ham-petersen-path {level=2}
Find a Hamiltonian path in the Petersen graph. Show that no Hamiltonian path of the Petersen graph has adjacent ends.
:::

::: exercise exr:ham-herschel {level=2}
Let $G$ be the Herschel graph of @fig:ham-opening, with sides of 5 and 6 vertices.

1. Show that $t(G) \le 5/6$.
2. Show that both ends of a Hamiltonian path of $G$ lie on the side with 6 vertices.
3. The graph is 3-connected with $\alpha(G) = 6$. Does @cor:ham-path-chvatal-erdos apply?
:::

::: exercise exr:ham-degree-sequences {level=2 compute=true}
Write a version of `Chvatal` that takes a sorted list of degrees. Apply it to the sequences $2, 2, 2, 2, 2$ and $2, 3, 3, 3, 3, 4$ and $1, 3, 3, 3, 4, 4$ and $2, 2, 3, 4, 4, 5, 5, 5$. For each sequence that passes, build a graph with these degrees and find a Hamiltonian cycle with `HeldKarp`. What does the failure of the first sequence tell you about $C_5$?
:::

::: exercise exr:ham-closure-traceable {level=3}
Let $G$ have $n \ge 2$ vertices, and let $u, v$ be two vertices that are not adjacent with $\deg(u) + \deg(v) \ge n - 1$. Prove that $G$ is traceable if and only if $G + uv$ is traceable. Use @prop:ham-traceable. Deduce that $G$ is traceable when every two vertices that are not adjacent have a degree sum of at least $n - 1$.
:::

::: exercise exr:ham-posa {level=3}
Derive @cor:ham-posa from @thm:ham-chvatal-degree.
:::

::: exercise exr:ham-grinberg-mod3 {level=3}
Let $G$ be a plane graph in which every face has length 5 or 8, except one face of length 9. Prove that $G$ is not Hamiltonian. Grinberg built a 3-regular, 3-connected planar graph of this kind with 44 vertices [@grinberg1968].
:::

::: exercise exr:ham-petersen-minus {level=3}
A graph $G$ with $n \ge 4$ vertices is *hypohamiltonian* if it is not Hamiltonian and $G - v$ is Hamiltonian for every vertex $v$.

1. Find a Hamiltonian cycle of the Petersen graph minus $u_0$. The Petersen graph has an automorphism that maps $u_0$ to any other vertex. Conclude that it is hypohamiltonian.
2. Prove that every hypohamiltonian graph is 3-connected.
:::

::: exercise exr:ham-line-graph {level=3}
Let $G$ have at least three edges. A closed trail $T$ of $G$ is *dominating* if every edge of $G$ has an end on $T$. Prove that if $G$ has a dominating closed trail, then the line graph $L(G)$ of Chapter 3 is Hamiltonian.
:::

::: exercise exr:ham-tough-bounds {level=3}
Let $G$ be connected and not complete. Prove that $\kappa(G)/\alpha(G) \le t(G) \le \kappa(G)/2$. Check both bounds on the Petersen graph.
:::

::: exercise exr:ham-bondy-paper {level=4}
A graph is *Hamiltonian-connected* if every two vertices are the ends of a Hamiltonian path. Let $G$ have $n \ge 3$ vertices, and let $u, v$ be two vertices that are not adjacent with $\deg(u) + \deg(v) \ge n + 1$. Prove that $G$ is Hamiltonian-connected if and only if $G + uv$ is [@bondy1976]. For two vertices $x, y$, add a new vertex $z$ adjacent to $x$ and $y$, and apply @thm:ham-closure.
:::

::: exercise exr:ham-chvatal-erdos-paper {level=4}
Prove that a graph $G$ with $\kappa(G) \ge \alpha(G) + 1$ is Hamiltonian-connected [@chvatal1972]. For two vertices $x, y$, take a longest path $P$ from $x$ to $y$ and a vertex $w$ off it, and follow the proof of @thm:ham-chvatal-erdos with a fan from $w$ to $P$.
:::

::: exercise exr:ham-posa-lemma {level=4}
Let $P = x_0 x_1 \dots x_k$ be a longest path of $G$. A rotation at an edge $x_k x_i$ with $i < k - 1$ keeps $x_0$ and gives the new end $x_{i+1}$. Let $R$ be the set of the ends of the paths that come from $P$ by a sequence of rotations. Let $N(R)$ be the set of the vertices outside $R$ with a neighbour in $R$. Let $R^-$ be the set of the vertices that come right before a vertex of $R$ on $P$, and $R^+$ the set of those right after one. Prove Pósa's lemma: $N(R) \subseteq R^- \cup R^+$, and so $\lvert N(R) \rvert \le 2 \lvert R \rvert - 1$.
:::
