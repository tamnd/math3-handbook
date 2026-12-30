---
title: Exercises
---

::: exercise exr:mdm-u25-dual {level=1}
Find all circuits and all cocircuits of $U_{2,5}$. Check your list of cocircuits against $U_{2,5}^{*} = U_{3,5}$ and against part 3 of @prop:mdm-cocircuits.
:::

::: exercise exr:mdm-coloops {level=1}
Show that an element $e$ of a matroid $M$ is a coloop exactly when no circuit of $M$ contains $e$. Which edges of a graph are the coloops of its cycle matroid?
:::

::: exercise exr:mdm-k4-cocircuits {level=1}
Find all cocircuits of $M(K_4)$ with @prop:mdm-bonds, and check the count with part 3 of @prop:mdm-cocircuits and the seven flats of rank 2 of $M(K_4)$.
:::

::: exercise exr:mdm-binary-dual {level=1}
Let $M$ be the matroid over $\mathbb{F}_2$ of the matrix
$$ A = \begin{pmatrix} 1 & 0 & 1 & 1 \\ 0 & 1 & 1 & 0 \end{pmatrix} . $$
Use part 2 of @prop:mdm-representable-dual to find a matrix over $\mathbb{F}_2$ for $M^{*}$. Which pairs of elements are parallel in $M$, and which in $M^{*}$?
:::

::: exercise exr:mdm-loop-components {level=1}
Find the components of the matroid over $\mathbb{Q}$ of the five columns $(1, 0)$, $(2, 0)$, $(0, 1)$, $(0, 0)$, $(1, 1)$, and check part 2 of @prop:mdm-components.
:::

::: exercise exr:mdm-circuit-cocircuit {level=2}
Show that a circuit and a cocircuit of a matroid never have exactly one common element. (Use part 3 of @prop:mdm-cocircuits and the closure.)
:::

::: exercise exr:mdm-uniform-minors {level=2}
Let $0 \le k \le n$ with $n \ge 1$, and let $e$ be an element of $U_{k,n}$. Show that $U_{k,n} \setminus e \cong U_{k,n-1}$ if $k < n$, and $U_{k,n} / e \cong U_{k-1,n-1}$ if $k \ge 1$. What happens for $k = n$ and for $k = 0$? Conclude that each minor of a uniform matroid is uniform.
:::

::: exercise exr:mdm-rank-two-f3 {level=2}
Find all $x, y \in \mathbb{F}_3$ such that the matrix
$$ \begin{pmatrix} 1 & 0 & 1 & 1 \\ 0 & 1 & x & y \end{pmatrix} $$
over $\mathbb{F}_3$ represents $U_{2,4}$. Show that each representation of $U_{2,4}$ over $\mathbb{F}_3$ can be brought to this form by the three changes that follow @def:mdm-representable and a renaming of the elements.
:::

::: exercise exr:mdm-k4-self-dual {level=2}
Let $\sigma$ send each edge of $K_4$ to the edge with no common end. Show that $\sigma$ maps the circuits of $M(K_4)$ onto the cocircuits. Conclude that $M(K_4) \cong M(K_4)^{*}$.
:::

::: exercise exr:mdm-two-drawings {level=2}
Join two vertices $u$ and $v$ by four paths with $1, 2, 2$ and $3$ edges, with no common vertices other than $u$ and $v$. Draw the graph in the plane with the paths in the order $1, 2, 2, 3$ around $u$, and in the order $1, 2, 3, 2$. Show that the two dual graphs are not isomorphic. Why are their cycle matroids isomorphic?
:::

::: exercise exr:mdm-binary-count {level=2 compute=true}
Write a program that lists the matroids on at most $5$ elements up to isomorphism and tests each one for a representation over $\mathbb{F}_2$. Count the binary ones for each number of elements. Describe the matroids on $5$ elements that are not binary, and check that each has a minor isomorphic to $U_{2,4}$.
:::

::: exercise exr:mdm-ingleton-graph {level=2}
In the cycle matroid of a cycle with the four edges $1, 2, 3, 4$, compute both sides of @eq:mdm-ingleton for $A = \{1\}$, $B = \{2\}$, $C = \{3\}$, $D = \{4\}$. Do the same in $U_{2,4}$.
:::

::: exercise exr:mdm-sum-flats {level=2}
Let $M_1$ and $M_2$ be matroids on disjoint sets $E_1$ and $E_2$. Show that the flats of $M_1 \oplus M_2$ are the sets $F_1 \cup F_2$ with $F_i$ a flat of $M_i$. Conclude that $L(M_1 \oplus M_2)$ is isomorphic to the product $L(M_1) \times L(M_2)$, ordered in each coordinate.
:::

::: exercise exr:mdm-mod-p {level=3}
Let $A$ be a matrix with integer entries, and let $A_p$ be the same matrix read over $\mathbb{F}_p$ for a prime $p$. Show that each independent set of $M[A_p]$ is independent in $M[A]$ over $\mathbb{Q}$. Show that $M[A_p] = M[A]$ for all but finitely many primes $p$. What happens for the matrix of @def:mtd-fano?
:::

::: exercise exr:mdm-wheel {level=3}
For $n \ge 3$ the wheel $W_n$ has a cycle $v_1 v_2 \cdots v_n$, its rim, and a hub $h$ joined to each $v_i$. Show that a drawing of $W_n$ has a dual graph isomorphic to $W_n$, so that $M(W_n) \cong M(W_n)^{*}$. Show that $M(W_n)$ is connected, and that each edge lies in a circuit with three elements and in a cocircuit with three elements.
:::

::: exercise exr:mdm-whitney {level=4}
This exercise shows that a 3-connected graph is determined by its cycle matroid. Here a graph has no loops and no parallel edges, and 3-connected means @def:kcon-k-connected with $k = 3$. Prove the claim in four steps.

1. Let $G$ be 3-connected and let $v$ be a vertex. Show that the set $\delta(v)$ of edges at $v$ is a bond, and that $M(G) \setminus \delta(v)$ is connected. Use @prop:mdm-graph-connected.
2. Let $D$ be a bond of a connected graph $G$ that is not of the form $\delta(v)$. Show that $M(G) \setminus D$ is not connected.
3. Conclude that in a 3-connected graph the sets $\delta(v)$ are exactly the cocircuits $D$ of $M(G)$ for which $M(G) \setminus D$ is connected. Show that different vertices give different sets.
4. Let $G$ and $H$ be 3-connected and let $\varphi$ be an isomorphism from $M(G)$ to $M(H)$. Build an isomorphism of graphs from $G$ to $H$ that maps each edge $e$ to $\varphi(e)$.

Why does the claim fail for the path and the star with three edges of @sec:mdm-planar?
:::

::: exercise exr:mdm-lean-dual-dual {level=2 lean=true}
Prove in Lean that the dual of the dual of a matroid is the matroid itself, as in part 3 of @thm:mdm-dual.

```lean
import Mathlib

example {α : Type*} (M : Matroid α) : M.dual.dual = M := by
  sorry
```
:::

## Talk about it

- Tell a friend how the spanning trees of a map and of its dual graph match up, with the graph of @sec:mdm-opening. Then ask: what plays the role of the dual graph for a graph that cannot be drawn in the plane?
- Deletion and contraction make each matroid smaller in two ways. Which properties of a matroid survive both? Discuss graphic, cographic, binary, regular and connected matroids.
- The Fano matroid separates the fields with $1 + 1 = 0$ from the others. Which other small matroids could separate fields? Think of $U_{2,k}$ and @prop:mdm-line.
- *Teach it.* Explain why $V_8$ comes from no vectors, with the subspaces of @lem:mdm-ingleton and the numbers 16 and 15. Ask your listener which step uses linear algebra and not only the laws of a matroid.
- Project: For the graphs with at most 6 vertices, find all pairs of graphs with isomorphic cycle matroids that are not isomorphic. Check that no such pair consists of two 3-connected graphs.
