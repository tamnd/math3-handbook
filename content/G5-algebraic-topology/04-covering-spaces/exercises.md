---
title: Exercises
---

::: exercise exr:covr-square-map {level=1}
Let $p_2(z) = z^2$ on the unit circle $S^1 \subseteq \mathbb{C}$. For $w \in S^1$, show that $U = S^1 \setminus \{ -w \}$ is evenly covered, and write down its two sheets and the inverse of $p_2$ on each of them. Then find the lifts from $1$ of the loops $\omega_1$ and $\omega_2$, and say which of them is a loop.
:::

::: exercise exr:covr-deck-line {level=1}
Let $\varphi$ be a deck transformation of $p \colon \mathbb{R} \to S^1$. Show that $\varphi(x) - x$ is an integer for each $x$, and that it does not depend on $x$. Conclude that $\operatorname{Deck}(\mathbb{R}) \cong \mathbb{Z}$, and check that the isomorphism of @thm:covr-deck-group sends the class of degree $n$ to the translation by $n$.
:::

::: exercise exr:covr-torus-six {level=1}
Let $f \colon T^2 \to T^2$ be the map induced on $T^2 = \mathbb{R}^2 / \mathbb{Z}^2$ by $(x, y) \mapsto (2 x, 3 y)$. Show that $f$ is well defined, and list the points of the fiber over the class of $(0, 0)$. Show that $f$ is a covering map with $6$ sheets. Compute $f_* \colon \mathbb{Z}^2 \to \mathbb{Z}^2$ and check @prop:covr-sheets.
:::

::: exercise exr:covr-lean-line {level=1 lean=true}
Prove in Lean that the map $\mathbb{R} \to \mathbb{R} / \mathbb{Z}$ is a covering map. In Mathlib, `AddCircle (1 : ℝ)` is the quotient of $\mathbb{R}$ by the subgroup $\mathbb{Z}$, the coercion `(↑)` is the quotient map, and `IsCoveringMap` is @def:covr-covering.

```lean
import Mathlib.Topology.Covering.AddCircle
import Mathlib.Topology.Instances.AddCircle.Real

example : IsCoveringMap ((↑) : ℝ → AddCircle (1 : ℝ)) := by
  sorry
```
:::

::: lean exr:covr-lean-line
:::

::: exercise exr:covr-simply-connected-trivial {level=2}
Let $X$ be simply connected and locally path-connected, and let $p \colon \tilde{X} \to X$ be a covering map. Show that each path component of $\tilde{X}$ is open, and that $p$ maps it homeomorphically onto $X$. Conclude that $\tilde{X}$ is isomorphic to a trivial covering $X \times D \to X$ with $D$ discrete.
:::

::: exercise exr:covr-rpn-torus {level=2}
Let $n \ge 2$. Show that each map $\mathbb{R}P^n \to S^1 \times S^1$ is nullhomotopic. Then find a map $S^1 \times S^1 \to \mathbb{R}P^2$ that is not nullhomotopic, and prove that it is not.
:::

::: exercise exr:covr-seven-covers {level=2}
Use @cor:covr-permutations to list the connected $3$-sheeted covering spaces of the figure eight up to isomorphism, by pairs $(\sigma, \tau)$ of permutations of $\{ 1, 2, 3 \}$. Show that there are seven of them. Which of them are normal? For each, give the number of subgroups of $F_2$ in its conjugacy class, and check that these numbers add up to $13$.
:::

::: exercise exr:covr-lens-higher {level=2}
Let $n \ge 2$, $m \ge 2$, and let $r_1, \dots, r_n$ be integers prime to $m$. Let $\mathbb{Z}/m$ act on $S^{2n - 1} \subseteq \mathbb{C}^n$ by $k \cdot (z_1, \dots, z_n) = (\zeta^{k r_1} z_1, \dots, \zeta^{k r_n} z_n)$, with $\zeta = e^{2 \pi i / m}$. Show that the orbit space has fundamental group $\mathbb{Z}/m$. How many path-connected covering spaces does it have, up to isomorphism?
:::

::: exercise exr:covr-torus-klein {level=2}
Let $G$ be the group of @ex:covr-klein. Show that the maps $a^m b^{2 k}$ are the translations by the vectors $(m, 2 k)$, and that they form a normal subgroup $G_0$ of index $2$ in $G$. Show that $\mathbb{R}^2 / G_0$ is a torus and that the induced map $\mathbb{R}^2 / G_0 \to \mathbb{R}^2 / G$ is a $2$-sheeted covering map. Which subgroup of $\pi_1(K)$ belongs to it?
:::

::: exercise exr:covr-sheets-divide {level=2}
Let $X$ be path-connected and locally path-connected. Let $p \colon \tilde{X} \to X$ and $p' \colon \tilde{X}' \to X$ be covering maps with $\tilde{X}$ and $\tilde{X}'$ path-connected, and let $r \colon \tilde{X} \to \tilde{X}'$ be a map with $p' \circ r = p$. The end of the proof of @thm:covr-universal shows that $r$ is onto and a covering map. Let $p$ have $n$ sheets, with $n$ finite. Show that $p'$ has a finite number $m$ of sheets, and that $r$ has $n / m$ sheets. Then find all such maps $r$ for $p(z) = z^6$ and $p'(z) = z^2$ on the circle.
:::

::: exercise exr:covr-warsaw {level=3}
Let $Y \subseteq \mathbb{R}^2$ be the Warsaw circle: the closed topologist's sine curve $\{ (x, \sin(1/x)) : 0 < x \le 1 \} \cup (\{ 0 \} \times [-1, 1])$, with an arc outside it from $(1, \sin 1)$ to $(0, -1)$.

1. Show that $Y$ is path-connected but not locally path-connected.
2. Show that $\pi_1(Y)$ is trivial.
3. Find a map $f \colon Y \to S^1$ that has no lift to $\mathbb{R}$, and explain which step of the proof of @thm:covr-lifting-criterion fails.
:::

::: exercise exr:covr-orbit-plane {level=3}
Let $\mathbb{Z}$ act on $Y = \mathbb{R}^2 \setminus \{ 0 \}$ by $n \cdot (x, y) = (2^n x, 2^{-n} y)$. Show that this is a covering space action. Show that the orbit space $Y / \mathbb{Z}$ is not Hausdorff, by the images of $(1, 0)$ and $(0, 1)$. Find $\pi_1(Y / \mathbb{Z}) / q_* \pi_1(Y)$.
:::

::: exercise exr:covr-earring-bouquet {level=3}
Let $B = \bigvee_{n \ge 1} S^1$ be the bouquet of countably many circles of @def:svk-bouquet, with the topology of a graph, and let $W$ be the Hawaiian earring. Show that $B$ is semilocally simply connected and not compact. Show that the map $B \to W$ that sends the $n$-th circle onto $C_n$ is a continuous bijection but not a homeomorphism.
:::

::: exercise exr:covr-rank-covers {level=3}
Let $X$ be a connected finite graph with $V$ vertices and $E$ edges, and let $p \colon \tilde{X} \to X$ be a connected $n$-sheeted covering space. Show that $\tilde{X}$ is a graph with $n V$ vertices and $n E$ edges, whose edges are the lifts of the edges of $X$. Deduce from @cor:svk-graph-rank that a subgroup of index $n$ in a free group of rank $r$ is free of rank $n (r - 1) + 1$. For which $s$ does $F_3$ have a subgroup of finite index that is free of rank $s$?
:::

::: exercise exr:covr-hall-general {level=4 source=hall1949}
Let $s_n(F_k)$ be the number of subgroups of index $n$ in the free group $F_k$ of rank $k \ge 1$.

1. Show that $s_n(F_k) = n (n!)^{k - 1} - \sum_{j = 1}^{n - 1} ((n - j)!)^{k - 1} s_j(F_k)$, and check that it gives $s_n(F_1) = 1$.
2. Show that $s_n(F_k) / (n (n!)^{k - 1}) \to 1$ as $n \to \infty$ for $k \ge 2$.
:::

::: exercise exr:covr-stallings-howson {level=4 source=stallings1983}
Let $H$ and $J$ be finitely generated subgroups of $F_k$, with folded graphs $\Gamma_H$ and $\Gamma_J$ from @alg:covr-fold. Let $\Gamma$ be the labelled graph whose vertices are the pairs $(u, v)$, with $u$ a vertex of $\Gamma_H$ and $v$ a vertex of $\Gamma_J$. It has an arrow labelled $x$ from $(u, v)$ to $(u', v')$ when $\Gamma_H$ has an arrow labelled $x$ from $u$ to $u'$ and $\Gamma_J$ has one from $v$ to $v'$.

1. Show that $\Gamma$ is folded, and that a reduced word reads a closed walk from the base pair in $\Gamma$ if and only if it lies in $H \cap J$.
2. Deduce that $H \cap J$ is finitely generated (Howson's theorem).
3. Show that $H$ is a free factor of a subgroup of finite index in $F_k$, by adding arrows to $\Gamma_H$ until it is a covering graph (Marshall Hall's theorem).
:::

::: exercise exr:covr-hall-compute {level=2 compute=true}
Use the functions `HallCounts`, `TransitivePairs` and `CoverClasses` of the Go package `covers`. Compute $s_n$ for $n \le 10$, and $t_n$ and $c_n$ for $n \le 5$. Check $t_n = (n - 1)! \, s_n$. For $n = 2, 3, 4$, compare $c_n$ with the number of subgroups of index $n$, and explain why $c_n \le s_n$.
:::

::: exercise exr:covr-fold-compute {level=2 compute=true}
Use the function `Fold` of the Go package `covers`, with `A` and `B` for $a^{-1}$ and $b^{-1}$. Fold the subgroups $\langle a^2, b^2, a b \rangle$, $\langle a b a^{-1}, b \rangle$ and $\langle a^3, b, a b a^{-1}, a^2 b a^{-2} \rangle$ of $F_2$. For each, decide whether it has finite index, give the index when it does, and test whether $a b a b$ lies in it.
:::
