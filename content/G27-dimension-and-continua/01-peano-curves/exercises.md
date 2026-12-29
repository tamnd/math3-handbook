---
title: Exercises
---

::: exercise exr:pean-hilbert-symmetry {level=1}
Let $R(x, y) = (1 - x, y)$, the reflection of $I^2$ in the line $x = \tfrac12$. Show that $R \circ w_i \circ R = w_{3-i}$ for $i = 0, 1, 2, 3$, and use the uniqueness in @def:pean-hilbert-curve to prove $H(1 - t) = R(H(t))$ for all $t \in I$. Check the identity at $t = \tfrac{1}{12}$, where $H(\tfrac{1}{12}) = (\tfrac12, 0)$.
:::

::: exercise exr:pean-centre-polygon {level=1}
Let $c_0, \dots, c_{4^n - 1}$ be the centres of the cells of the words of length $n$, in the order of the words. Let $\gamma_n \colon I \to I^2$ be the path that is $c_0$ on $[0, \tfrac12 4^{-n}]$, is $c_{4^n - 1}$ on $[1 - \tfrac12 4^{-n}, 1]$, takes the value $c_k$ at the time $(k + \tfrac12) 4^{-n}$, and is linear between these times. Show that $\lvert \gamma_n(t) - H(t) \rvert \le \sqrt{2} \cdot 2^{-n}$ for all $t$. So the polygons of @fig:pean-hilbert converge uniformly to $H$.
:::

::: exercise exr:pean-harmonic-comb {level=1}
The comb is the union $K \subseteq \mathbb{R}^2$ of the segment $I \times \{ 0 \}$, the segment $\{ 0 \} \times I$, and the segments $\{ \tfrac1n \} \times I$ for $n \ge 1$. Show that $K$ is a path-connected continuum, that it is not locally connected at the points $(0, y)$ with $y > 0$, and that it is not a continuous image of $I$.
:::

::: exercise exr:pean-warsaw-circle {level=2}
Let $G = \{ (x, \sin(1/x)) : 0 < x \le 1/\pi \}$, let $J = \{ 0 \} \times [-1, 1]$, and let $A$ be the polygonal arc through $(0, -1)$, $(0, -2)$, $(1/\pi, -2)$ and $(1/\pi, 0)$. The union $W = G \cup J \cup A$ is the Warsaw circle. Show that $W$ is a continuum, that it is arcwise connected, and that it is not locally connected. So the converse of @thm:pean-arcwise fails.
:::

::: exercise exr:pean-peano-holder {level=2}
Let $\gamma \colon I \to I^2$ be a map with two properties for each $n \ge 0$. It maps each interval $[k 9^{-n}, (k + 1) 9^{-n}]$ into a square of side $3^{-n}$, and the squares of two consecutive intervals share an edge. Show that $\lvert \gamma(s) - \gamma(t) \rvert \le 3 \sqrt{5} \, \lvert s - t \rvert^{1/2}$. Peano's curve of Section 1.1 has the two properties, as @fig:pean-opening shows for $n \le 3$.
:::

::: exercise exr:pean-no-injection {level=2}
1. Show that there is no continuous injection $I^2 \to \mathbb{R}$.
2. Let $n \ge 2$. Show that no space-filling curve $\gamma \colon I \to \mathbb{R}^n$ is injective. Use an open ball $B \subseteq \gamma(I)$ and the set $\gamma^{-1}(B)$.
:::

::: exercise exr:pean-polygonal-arcs {level=2}
Let $U \subseteq \mathbb{R}^n$ be open and connected, and let $x \ne y$ in $U$.

1. Deduce from @thm:pean-arcwise that $x$ and $y$ are the end points of a topological arc in $U$. Apply the theorem in a large closed cube.
2. Show directly that $x$ and $y$ are joined by a polygonal path in $U$. Then show that such a path with the least number of segments is a topological arc.
:::

::: exercise exr:pean-ah-padding {level=2}
In the proof of @thm:pean-alexandroff-hausdorff, repeat some children of each node, so that a node $v$ has exactly $2^{j(v)}$ children for some $j(v) \ge 1$. Code the children of $v$ by the $2^{j(v)}$ words of length $j(v)$ in the digits $0$ and $2$. Show that every point of $C$ is then the code of a path, so that $K = C$ and the proof needs no retraction.
:::

::: exercise exr:pean-three-sets {level=2}
1. Let $A_0, A_1, A_2$ be closed sets that cover $\Delta^2$, such that $A_i$ does not meet the facet $F_i$ for each $i$. Show that $A_0 \cap A_1 \cap A_2 \ne \varnothing$.
2. Give three closed sets that cover $\Delta^2$, with $e_i \in A_i$ for each $i$, whose intersection is empty. Which condition of part 1 fails?
:::

::: exercise exr:pean-brouwer-sperner {level=2}
Prove @cor:pean-brouwer for $\Delta^n$ from @thm:pean-sperner, with no use of @lem:pean-kkm. Let $f \colon \Delta^n \to \Delta^n$ be continuous, and label each vertex $v$ of a fine triangulation by some $i \in \chi(v)$ with $f(v)_i \le v_i$. Show that such an $i$ exists, and let the triangulations get finer.
:::

::: exercise exr:pean-earring {level=2}
For $n \ge 1$ let $E_n$ be the circle of radius $\tfrac1n$ with centre $(\tfrac1n, 0)$, and let $E = \bigcup_{n \ge 1} E_n$, the Hawaiian earring.

1. Show that $E$ is a Peano continuum.
2. Write down a continuous map of $I$ onto $E$, with no use of @thm:pean-hahn-mazurkiewicz.
:::

::: exercise exr:pean-hilbert-compute {level=2 compute=true}
Use `HilbertCell` and `HilbertIndex` of examples/G27/curves to list the cells of the Hilbert curve for $n = 3$. Check that the two functions are inverse to each other on the grid of side $2^{-6}$. Then use `HilbertValue` to find the largest value of $\lvert H(s) - H(t) \rvert^2 / \lvert s - t \rvert$ over the times $s \ne t$ in $\{ k / 4^5 \}$, and compare it with the constant of @prop:pean-hilbert-onto. Use `PeanoCell` to list the squares of Peano's curve for $n = 1$.
:::

::: exercise exr:pean-cube-not-holder {level=3}
Show that no map $\gamma \colon I \to Q$ onto the Hilbert cube satisfies $d(\gamma(s), \gamma(t)) \le M \lvert s - t \rvert^{\alpha}$ with constants $M$ and $\alpha > 0$. Use the points of $Q$ whose first $k$ coordinates lie in $\{ 0, 2^{-k}, 2 \cdot 2^{-k}, \dots, 1 \}$ and whose other coordinates are $0$. Compare with @cor:pean-images-of-interval.
:::

::: exercise exr:pean-dendrite {level=3}
A dendrite is a Peano continuum that contains no simple closed curve, that is, no subset homeomorphic to a circle. Show that in a dendrite two distinct points are the end points of exactly one topological arc.
:::

::: exercise exr:pean-four-values {level=3}
1. Show that $H$ takes the value $(\tfrac12, \tfrac14)$ at the four times $\tfrac{5}{48}$, $\tfrac{7}{48}$, $\tfrac{41}{48}$ and $\tfrac{43}{48}$. Use their expansions in base $4$.
2. Show that $H$ takes no value at more than four times.
:::

::: exercise exr:pean-binary-lean {level=2 lean=true}
Define the binary map on the space `ℕ → Bool` of binary sequences. It is the sum of the terms $2^{-n-1}$ over the places $n$ with digit `true`. Prove in Lean that it is continuous.

```lean
import Mathlib

noncomputable def binaryMap (b : ℕ → Bool) : ℝ :=
  ∑' n, (if b n then (1 / 2 : ℝ) ^ (n + 1) else 0)

theorem continuous_binaryMap : Continuous binaryMap := by
  sorry
```

Each term is continuous, since `ℕ → Bool` has the product topology and `Bool` is discrete. The lemma `continuous_tsum` then needs a bound of the terms by a summable sequence, such as `summable_geometric_two`.
:::

## Talk about it

- Cantor's bijection of $I$ onto $I^2$ and Hilbert's curve both connect a segment with a square. Explain to a friend what each one keeps and what it loses, and why no map keeps both.
- The proof of @thm:pean-hahn-mazurkiewicz uses three tools: a map of the Cantor set, small arcs, and a choice of an arc for each gap. Which tool needs local connectedness, and which needs only compactness?
- Sperner's lemma counts labels, and Brouwer's theorem speaks of maps. Which step of the proof of @lem:pean-kkm turns a finite count into a statement about closed sets?
- *Teach it.* Draw the first two polygons of the Hilbert curve on a board, and explain with @eq:pean-self-similar why the curve takes the value $(\tfrac12, \tfrac12)$ three times. Then show with the grid why no value is taken five times.
- Project: Write a program that draws the $n$-th polygon of Peano's curve from the formula of Section 1.1, and compare its order of squares with that of the Hilbert curve. Then draw the polygons of Lebesgue's curve and explain why that curve is differentiable at each point off the Cantor set.
