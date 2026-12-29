---
title: Exercises
---

::: exercise exr:brmk-discs {level=1}
Show that $B(x, r) + B(y, s) = B(x + y, r + s)$ in $\mathbb{R}^n$, so that two balls give equality in @eq:brmk-bm. Then let $Q$ be a square of side $a$ in the plane. Find the area of $Q + rB$, and compare its square root with $a + \sqrt{\pi} \, r$.
:::

::: exercise exr:brmk-multiplicative {level=1}
Assume that form 3 of @cor:brmk-measurable holds for all nonempty compact sets $A, B \subseteq \mathbb{R}^n$ and all $0 \le t \le 1$. Deduce @thm:brmk-compact. Treat the case $\operatorname{vol}(A) = 0$ separately.
:::

::: exercise exr:brmk-square-segment {level=1}
Let $Q = [0, 1]^2$ and let $S = [0, \ell u]$ be a segment of length $\ell$ in the direction $u = (\cos \theta, \sin \theta)$. Show that $\operatorname{vol}(Q + S) = 1 + \ell (|\cos \theta| + |\sin \theta|)$. For which $\theta$ is it least, and how does this compare with @eq:brmk-bm?
:::

::: exercise exr:brmk-difference-examples {level=1}
Find $Q - Q$ for the square $Q = [0, 1]^2$ and $H - H$ for the half-disc $H = \{ x \in B : x_2 \ge 0 \}$. Compare $\operatorname{vol}(H - H)$ with the bounds $4 \operatorname{vol}(H)$ and $6 \operatorname{vol}(H)$.
:::

::: exercise exr:brmk-ellipsoids {level=1}
For $a \in (0, \infty)^n$ let $E_a = \{ x : \sum_i x_i^2 / a_i^2 \le 1 \}$. Show that $E_a + E_b \supseteq E_{a + b}$, and deduce the inequality for $E_a$ and $E_b$ from @lem:brmk-boxes. Show that for $n = 2$ the set $E_a + E_b$ is not an ellipse if $a = (2, 1)$ and $b = (1, 2)$.
:::

::: exercise exr:brmk-cube-diagonal {level=2 compute=true}
Cut the cube $[0, 1]^3$ by the planes $x_1 + x_2 + x_3 = \sigma$, $0 \le \sigma \le 3$. Find the area $A(\sigma)$ of each section. Then use `SectionArea` of the Go package to compute it at $\sigma = 0, 0.1, \dots, 3$; the plane is $\langle x, u \rangle = \sigma / \sqrt{3}$ for the unit vector $u = (1, 1, 1) / \sqrt{3}$. Check your formula, check that $\int_0^3 A(\sigma) \, d\sigma = \sqrt{3}$, and check that $\sqrt{A}$ is concave.
:::

::: exercise exr:brmk-sum-twice {level=2}
Let $K$ and $L$ be convex bodies with $K + L = 2K$. Show that $L = K$. Find a compact set $B \ne [0, 1]$ with $[0, 1] + B = 2 [0, 1]$.
:::

::: exercise exr:brmk-determinant {level=2}
Let $P$ and $R$ be positive definite symmetric $n \times n$ matrices. Show that $\det(P + R)^{1/n} \ge \det(P)^{1/n} + \det(R)^{1/n}$, with equality only for $R = \lambda P$. Why is the inequality for the ellipsoids $\{ x : \langle P^{-1} x, x \rangle \le 1 \}$ no proof?
:::

::: exercise exr:brmk-lean-boxes {level=2 lean=true}
In Lean, prove two cases of the inequality. First, for $a \le b$ and $c \le d$ show $\operatorname{vol}([a, b]) + \operatorname{vol}([c, d]) \le \operatorname{vol}([a, b] + [c, d])$ with `MeasureTheory.volume` and `Real.volume_Icc`. Second, for positive $a, b : \texttt{Fin } n \to \mathbb{R}$ with $n > 0$ show the inequality of @lem:brmk-boxes. Use `Real.geom_mean_le_arith_mean_weighted`.
:::

::: exercise exr:brmk-square-overlap {level=2}
Let $Q = [0, 1]^2$. Show that $\operatorname{vol}(Q \cap (Q + x)) = (1 - |x_1|)(1 - |x_2|)$ for $x \in [-1, 1]^2$. Check that its integral is $1$, that its square root is concave, and compare it with the lower bound of step 2 in the proof of @thm:brmk-rogers-shephard.
:::

::: exercise exr:brmk-symmetric-section {level=2}
Let $K = -K$ be a convex body in $\mathbb{R}^n$, $n \ge 2$, with interior points. Let $u$ be a unit vector, and let $v(s_0) = v(0)$ for some $s_0 > 0$. Show that $v$ is constant on $[-s_0, s_0]$, and that the sections at the heights in $[-s_0, s_0]$ are translates of each other. Give a body in $\mathbb{R}^3$ with this property that is not a cylinder.
:::

::: exercise exr:brmk-difference-lower {level=2}
Let $K$ be a convex body with interior points. Show that $\operatorname{vol}(K - K) = 2^n \operatorname{vol}(K)$ holds if and only if $K = 2c - K$ for a point $c$.
:::

::: exercise exr:brmk-difference-set {level=2}
Let $A \subseteq \mathbb{R}$ have the measure $m < \infty$. Show that $\operatorname{vol}(A - A) \ge 2m$ if $A$ is compact, and also if $A$ is open; say why $A - A$ is measurable in both cases. Find a compact $A$ with $m = 1$ and $\operatorname{vol}(A - A) = 3$.
:::

::: exercise exr:brmk-grunbaum-cones {level=3}
Let $K \subseteq \mathbb{R}^n$, $n \ge 2$, be a convex body with interior points and centroid $c$, and let $H$ be a closed half-space with $c \in H$. Show that equality holds in @thm:brmk-grunbaum if and only if $H = \{ \langle x, u \rangle \ge \langle c, u \rangle \}$ for a unit vector $u$ and $K = \operatorname{conv}(F \cup \{p\})$, where $F$ is a compact convex set in the hyperplane $\langle x, u \rangle = -h_K(-u)$ and $\langle p, u \rangle = h_K(u)$.
:::

::: exercise exr:brmk-triangle-centroid {level=3}
A line through the centroid of a triangle cuts it into two parts. Show that the smaller part has between $\frac49$ and $\frac12$ of the area. Which lines give $\frac49$, and which give $\frac12$?
:::

::: exercise exr:brmk-concavity-exponent {level=3}
For convex bodies $K, L$ and $0 < p \le 1/n$ show that $t \mapsto \operatorname{vol}((1 - t) K + t L)^p$ is concave on $[0, 1]$. For each $p > 1/n$ find bodies with interior points for which it is not concave.
:::

::: exercise exr:brmk-mean-sections {level=3}
Let $K \subseteq \mathbb{R}^n$, $n \ge 2$, be a convex body with interior points, and let $u$ be a unit vector. Let $w = w_K(u)$ be the width (@def:cbod-width), and let $M$ be the largest volume of a section of $K$ orthogonal to $u$. Show that $\frac1n M w \le \operatorname{vol}(K) \le M w \le w \operatorname{vol}_{n-1}(K | u^\perp)$, where $K | u^\perp$ is the orthogonal projection of $K$ to $u^\perp$. Show that the lower bound and the bound $\operatorname{vol}(K) \le M w$ are attained.
:::

::: exercise exr:brmk-simplex-difference {level=4 source=kuperberg2008}
Let $K \subseteq \mathbb{R}^n$ be a convex body with interior points and $D = K - K$.

1. Let $T = \operatorname{conv}\{0, e_1, \dots, e_n\}$ and $p(x) = \max(\sum_i x_i^+, \sum_i x_i^-)$. Show that $T \cap (T + x) = x^+ + (1 - p(x)) T$ when $p(x) \le 1$, and deduce that each simplex gives equality in @thm:brmk-rogers-shephard.
2. Assume equality for $K$. Show that $K \cap (K + x)$ is a translate of a dilate of $K$ for each interior point $x$ of $D$.

The source states that equality holds only for simplices [@kuperberg2008, proof of Corollary 1.8]. This last step is not proved here.
:::

## Talk about it

1. The inequality compares a sum with its parts by the $n$-th root of volume. Why is the volume itself the wrong quantity to compare?
2. Which proofs of this chapter need interior points, and what fails for a segment in the plane?
3. Steiner symmetrization and mass transport give other proofs of the inequality. What would each need from this chapter?

Project: extend the Go package to compute $\operatorname{vol}(K - K)/\operatorname{vol}(K)$ for random polygons, and plot the values against the bounds $4$ and $6$. Which polygons come near $6$?
