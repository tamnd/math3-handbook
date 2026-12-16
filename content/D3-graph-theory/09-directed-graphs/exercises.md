---
title: Exercises
---

::: exercise exr:dig-topological-count {level=1}
Let $D$ be a directed acyclic graph. Show that $D$ has exactly one topological order if and only if $D$ has a directed Hamiltonian path.
:::

::: exercise exr:dig-strong-components {level=1 compute=true}
The arcs are $12$, $21$, $23$, $34$, $45$, $53$, $46$, $67$, $78$ and $86$. Find the strong components and the condensation. Check your answer with `Strong` and `Condensation` in `examples/D3/digraph`.
:::

::: exercise exr:dig-scores {level=1 compute=true}
List the score sequences of the tournaments on five vertices with @thm:dig-landau-scores, and check the list with `Landau`. Which of them belong to strong tournaments?
:::

::: exercise exr:dig-transitive-triangle {level=2}
Show that a tournament is transitive if and only if it has no directed cycle of length 3.
:::

::: exercise exr:dig-count-n4 {level=2 compute=true}
There are $2^6 = 64$ tournaments on the vertex set $\{1, 2, 3, 4\}$. Count how many of them have each of the four score sequences of @fig:dig-landau. Check the counts with `Scores` and a loop over the 64 tournaments.
:::

::: exercise exr:dig-unique-path {level=2}
Show that a transitive tournament has exactly one Hamiltonian path.
:::

::: exercise exr:dig-de-bruijn-3-2 {level=2}
Draw $B(3, 2)$, find an Euler circuit, and write down a de Bruijn sequence for $k = 3$ and $n = 2$. Compare it with `DeBruijn(3, 2)`.
:::

::: exercise exr:dig-three-kings {level=2}
Let $T$ be a tournament in which no vertex beats all others. Show that $T$ has at least three kings. Hint: if $u$ is beaten by some vertex, a king of the subtournament on the vertices that beat $u$ is a king of $T$.
:::

::: exercise exr:dig-robbins-dfs {level=3}
Let $G$ be a connected graph with no bridge. Run depth-first search from a root $r$, orient each tree edge away from $r$ and each other edge toward $r$. Show that the result is strong. This is `Orient` in `examples/D3/digraph`.
:::

::: exercise exr:dig-camion-direct {level=3}
Give a direct proof that a strong tournament $T$ with $n \ge 3$ vertices has a Hamiltonian cycle. Show first that $T$ has a directed cycle, take a longest one, and show that its length is $n$.
:::

::: exercise exr:dig-strong-scores {level=3}
Let $s_1 \le \dots \le s_n$ be the score sequence of a tournament $T$. Show that $T$ is strong if and only if $s_1 + \dots + s_k > \binom{k}{2}$ for $1 \le k < n$.
:::

::: exercise exr:dig-richardson-strong {level=3}
Let $D$ be a strong directed graph with no directed cycle of odd length. Fix a vertex $r$. Show that all directed walks from $r$ to a vertex $v$ have lengths of the same parity. Then show that the set of vertices at even distance from $r$ is a kernel.
:::

::: exercise exr:dig-insertion-count {level=3}
An algorithm finds a Hamiltonian path of a tournament on $n$ vertices. It learns the tournament only by asking who won the game between two vertices. Show that in the worst case it asks at least $\log_2 n!$ times. Hint: answer as a transitive tournament would.
:::

::: exercise exr:dig-robbins-paper {level=4}
Read the paper of H. E. Robbins [@robbins1939]. State the traffic problem that it solves, and compare its proof with the proof of @thm:dig-robbins.
:::

::: exercise exr:dig-landau-paper {level=4}
Read the paper of H. G. Landau on score structures [@landau1953]. Which question about animal societies led him to score sequences? Compare his proof of @thm:dig-landau-scores with the proof by Hall's theorem.
:::

::: exercise exr:dig-semi-kernel-paper {level=4}
Read the note of V. Chvátal and L. Lovász [@chvatal1974]. Translate their theorem into the form of @def:dig-semi-kernel, and compare their proof with the proof of @thm:dig-semi-kernel.
:::
