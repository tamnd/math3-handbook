---
title: Exercises
---

::: exercise exr:frai-integers {level=1}
Find the age of $(\mathbb{Z}, <)$. Is $(\mathbb{Z}, <)$ the Fraïssé limit of its age?
:::

::: exercise exr:frai-neighbors {level=1}
List all neighbors of the vertex $5$ in the digits graph of @prop:frai-digits.
:::

::: exercise exr:frai-four-vertices {level=1}
Prove that the ultrahomogeneous graphs with $4$ vertices are, up to isomorphism, the graph without edges, the complete graph, two disjoint edges, and the cycle $C_4$. Show that the path with $4$ vertices is not ultrahomogeneous.
:::

::: exercise exr:frai-sets {level=1}
Let $\mathcal{L}$ be the empty language. Show that the finite $\mathcal{L}$-structures form a Fraïssé class, and find its limit.
:::

::: exercise exr:frai-equivalence {level=2}
Let $\mathcal{K}$ be the class of finite sets with an equivalence relation. Show that $\mathcal{K}$ is a Fraïssé class, and describe its limit.
:::

::: exercise exr:frai-complement {level=1}
Prove that the complement of $\mathfrak{R}$, with the same vertices and the edges of $\mathfrak{R}$ as non-edges, is isomorphic to $\mathfrak{R}$.
:::

::: exercise exr:frai-change {level=2}
Take $\mathfrak{R}$, remove finitely many vertices, and then change finitely many pairs from edges to non-edges or back. Prove that the result is isomorphic to $\mathfrak{R}$.
:::

::: exercise exr:frai-tournaments {level=2}
A *tournament* is a set with a binary relation $\to$ such that for any two different elements $a, b$ exactly one of $a \to b$ and $b \to a$ holds, and $a \not\to a$. Show that the finite tournaments form a Fraïssé class. Why is free amalgamation not possible here?
:::

::: exercise exr:frai-posets {level=2}
Let $\mathfrak{P}$ be the limit of the finite partial orders of @ex:frai-partial-orders. Show that each countable partial order is isomorphic to a substructure of $\mathfrak{P}$.
:::

::: exercise exr:frai-degree {level=2}
Show that the finite graphs in which each vertex has at most $2$ neighbors do not have the amalgamation property. Use one vertex with two neighbors that are joined, or two neighbors that are not joined.
:::

::: exercise exr:frai-not-pseudofinite {level=2}
Show that $(\mathbb{Q}, <)$ and the countable atomless Boolean algebra are not pseudofinite.
:::

::: exercise exr:frai-diameter {level=2}
Prove that the fraction of the graphs on $\{1, \dots, n\}$ that are connected and have diameter at most $2$ tends to $1$. Give a proof with @lem:frai-count and no logic, and a second proof with @thm:frai-zero-one.
:::

::: exercise exr:frai-names {level=2}
Add two constants $a$ and $b$ to the language of graphs, and count the graphs on $\{1, \dots, n\}$ with $a$ and $b$ named by $1$ and $2$. Show that the fraction of these structures in which $E(a, b)$ holds does not tend to $0$ or $1$. Which step of the proof of @thm:frai-zero-one fails?
:::

::: exercise exr:frai-aut-rationals {level=3}
Let $G = \operatorname{Aut}(\mathbb{Q}, <)$. Let $L$ be the set of $g \in G$ with $g(x) = x$ for all $x$ below some rational number, let $R$ be the set of $g \in G$ with $g(x) = x$ for all $x$ above some rational number, and let $B = L \cap R$.

1. Show that $B$, $L$ and $R$ are normal subgroups of $G$, different from each other, from $\{1\}$ and from $G$.
2. Show that each $g \in G$ is a product $g = l r$ with $l \in L$ and $r \in R$. Use @prop:frai-extend-automorphism.

:::

::: exercise exr:frai-metric {level=2}
Let $\mathcal{L}$ have a binary relation symbol $D_q$ for each rational $q > 0$. A finite metric space with rational distances is an $\mathcal{L}$-structure in which $D_q(x, y)$ means $d(x, y) = q$. Show that these structures form a Fraïssé class. For the amalgamation of $\mathfrak{B}_1$ and $\mathfrak{B}_2$ over $\mathfrak{A}$, try $d(b_1, b_2) = \min_{a \in A} \big( d(b_1, a) + d(a, b_2) \big)$. If $A$ is empty, give all new pairs one positive distance that is at least the diameters of $\mathfrak{B}_1$ and $\mathfrak{B}_2$. The language is infinite, so Section 9.5 does not apply to this class.
:::

::: exercise exr:frai-hrushovski {level=4}
Let $G$ be a finite graph. Prove that $G$ is an induced subgraph of a finite graph $H$ in which each isomorphism between induced subgraphs of $G$ extends to an automorphism of $H$. Follow these steps.

1. Let $k$ be $1$ more than the largest number of neighbors of a vertex. Let $\Omega$ consist of the edges of $G$ and, for each vertex $v$, a set $F_v$ of $k - \deg(v)$ new points. Let $c(v)$ be the set of the edges at $v$ together with $F_v$.
2. Let $H$ be the graph whose vertices are the subsets of $\Omega$ with $k$ elements, joined if they meet. Show that $c$ embeds $G$ into $H$ as an induced subgraph.
3. Extend an isomorphism $p$ between induced subgraphs of $G$ to a permutation $\pi$ of $\Omega$ with $\pi(c(v)) = c(p(v))$ for each $v$ in the domain of $p$, and finish the proof.

:::

::: exercise exr:frai-directed {level=3}
An *oriented graph* has a relation $\to$ with $a \not\to a$ and never both $a \to b$ and $b \to a$. For $n \geq 8$ let $F_n$ be the tournament on $\{0, \dots, n - 1\}$ with $i \to j$ for $i < j$, except that $i + 1 \to i$ for each $i < n - 1$, and $n - 1 \to 0$.

1. Count the cyclic triangles at each vertex of $F_n$, and prove that $F_n$ does not embed into $F_m$ for $8 \leq n < m$.
2. For $S \subseteq \{8, 9, \dots\}$ let $\mathcal{K}_S$ be the finite oriented graphs into which no $F_n$ with $n \in S$ embeds. Prove that $\mathcal{K}_S$ is a Fraïssé class.
3. Conclude that there are $2^{\aleph_0}$ countable ultrahomogeneous oriented graphs, up to isomorphism.

:::

::: exercise exr:frai-paley-three {level=2 compute=true}
Use the package `randomgraph`. Find the smallest Paley graph with the extension property for $3$, and list the Paley graphs $P_q$ with $q < 50$ that have it. For the smallest one, check the bound of @lem:frai-count: is $f(q, 3) < 1$?
:::

## Talk about it

- Your friend says: "The random graph is random, so two people who build it get different graphs." What is right and what is wrong here?
- *Teach it.* Draw four vertices, cut them into $U$ and $V$, and explain to a friend why a large coin graph almost surely has a witness.
- Project: Change the program of Section 9.9 so that it tests graphs with random edges. How many vertices does it need, in practice, for the extension property for $3$?
