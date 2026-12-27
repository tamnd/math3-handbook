---
title: Exercises
---

::: exercise exr:jhol-planes {level=1}
In $\mathbb{C}^2$ take the real planes spanned by the vectors $(1, 1)$ and $(i, i)$, by $(1, 0)$ and $(0, 1)$, and by $(1, 0)$ and $(i, 2)$. Which of them are complex lines, and which are Lagrangian? Find the value of $\omega_0$ on an orthonormal basis of each plane, up to the sign.
:::

::: exercise exr:jhol-cube {level=1}
Find the energy of $\zeta \mapsto \zeta^3$ on the disc $|\zeta| < R$, first as a map to $(\mathbb{C}, \omega_0)$ and then as a map to $\mathbb{C}P^1 = \mathbb{C} \cup \{\infty\}$ with $\omega_{\mathrm{FS}}$. What do you get for $R = 1$ and for $R \to \infty$?
:::

::: exercise exr:jhol-identity {level=1}
Let $\Sigma$ be a connected Riemann surface and $u \colon \Sigma \to \mathbb{C}^n$ a $J_0$-holomorphic curve that is constant on an open set that is not empty. Show that $u$ is constant. Conclude that two such curves on $\Sigma$ are equal if they agree on such a set.
:::

::: exercise exr:jhol-line-ball {level=1}
Let $L \subset \mathbb{C}^n$ be a complex line with the distance $\delta < r$ from $0$, not necessarily through $0$. Find the area of $L \cap B^{2n}(r)$. For which lines does the inequality of @thm:jhol-monotonicity hold, and why does the theorem not apply to the others?
:::

::: exercise exr:jhol-surface {level=2}
Let $\Sigma$ be an oriented surface with a Riemannian metric $g$, and let $J$ be the rotation by a right angle in the positive direction.

1. Show that $J$ is a smooth almost complex structure that is compatible with the area form, and that $g_J = g$.
2. Show that two metrics $g$ and $g'$ give the same $J$ if and only if $g' = fg$ with a positive function $f$.
:::

::: exercise exr:jhol-s6 {level=2}
Let $e_1, \dots, e_7$ be the standard basis of $\mathbb{R}^7$, with the indices modulo $7$. The *vector product* of $\mathbb{R}^7$ is bilinear and antisymmetric. For each $k$ and $(a, b, c) = (k, k + 1, k + 3)$ it has $e_a \times e_b = e_c$, $e_b \times e_c = e_a$ and $e_c \times e_a = e_b$.

1. Show that this defines $e_i \times e_j$ for all $i \ne j$, and that $\langle x \times y, z\rangle$ changes its sign when two arguments are exchanged.
2. Show that $x \times (x \times y) = \langle x, y\rangle x - |x|^2y$.
3. Show that $J_xy = x \times y$ is an almost complex structure on $S^6$. Can a symplectic form tame it?
:::

::: exercise exr:jhol-product {level=2}
Let $(M_1, J_1)$ and $(M_2, J_2)$ be almost complex manifolds, and $J = J_1 \oplus J_2$ on $M_1 \times M_2$. Show that $u = (u_1, u_2)$ is $J$-holomorphic if and only if $u_1$ and $u_2$ are holomorphic for $J_1$ and $J_2$. Show that $N_J = 0$ if and only if $N_{J_1} = 0$ and $N_{J_2} = 0$.
:::

::: exercise exr:jhol-tensor {level=2}
1. Show that $N_J(JX, Y) = -JN_J(X, Y) = N_J(X, JY)$.
2. Let $J\partial_j = \sum_k J^k_j\,\partial_k$ in a chart. Express $N_J(\partial_i, \partial_j)$ by the functions $J^k_j$ and their first derivatives.
3. Let $M$ have dimension $4$, and let $v, w \in T_xM$ be independent over $\mathbb{C}$. Show that $N_J = 0$ at $x$ if $N_J(v, w) = 0$.
:::

::: exercise exr:jhol-lagrangian {level=2}
Let $\omega$ tame $J$ on a vector space, and let $L$ be a Lagrangian subspace. Show that $L \cap JL = 0$, so $L$ contains no complex line. Give a $J$ on $(\mathbb{R}^4, \omega_0)$ with $J^2 = -1$ for which some Lagrangian plane is a complex line.
:::

::: exercise exr:jhol-coordinates {level=2}
Let $J$ be an almost complex structure near $0$ in $\mathbb{R}^4 = \mathbb{C}^2$ with $J(0) = J_0$. For a map $u$ into $\mathbb{C}^2$ let $u_\zeta = \frac12(u_s - iu_t)$ and $u_{\bar\zeta} = \frac12(u_s + iu_t)$. Show that near $0$ the equation @eq:jhol-curve is
$$ u_{\bar\zeta} + Q(u)\,\overline{u_\zeta} = 0 $$
with a smooth complex $2 \times 2$ matrix $Q$ and $Q(0) = 0$. What is the equation for $Q = 0$?
:::

::: exercise exr:jhol-harmonic {level=2}
Let $u \colon \Sigma \to \mathbb{C}^n$ be $J_0$-holomorphic, and let $\Delta = \partial_s^2 + \partial_t^2$ in a chart.

1. Show that the real and imaginary parts of the coordinates $u_k$ are harmonic, that is, $\Delta = 0$ on them, and that $\Delta|u|^2 = 4|u_s|^2$.
2. Let $\Sigma$ be connected and without boundary, and let $|u|$ have a maximum. Show that $u$ is constant.
3. Let $\Sigma$ be compact and connected with a boundary that is not empty. Show that $u(\Sigma)$ lies in each closed ball that contains $u(\partial\Sigma)$.
:::

::: exercise exr:jhol-torus {level=2}
Let $T = \mathbb{R}^{2n}/L\mathbb{Z}^{2n}$ with the form $\omega_T$ that $\omega_0$ induces, and let $\omega_T$ tame $J$. Show that each $J$-sphere in $T$ is constant. For $J = J_0$, find a nonconstant holomorphic curve in $T$ on a closed Riemann surface.
:::

::: exercise exr:jhol-critical {level=3}
Let $\Sigma$ be a connected Riemann surface, and let $u \colon \Sigma \to \mathbb{C}^n$ be a $J_0$-holomorphic curve that is not constant. Show that the points with $du = 0$ are isolated. Show also that $u$ is injective near a point $p$ with $du_p \ne 0$, and give an injective $u$ with $du = 0$ at a point.
:::

::: exercise exr:jhol-soap {level=3}
Let $S$ be an oriented surface, embedded in the open ball $B^m(r)$ as a closed subset, with $0 \in S$. For a vector field $X$ let $\operatorname{div}_SX = \sum_{i=1}^2 \langle D_{e_i}X, e_i\rangle$, where $e_1, e_2$ is an orthonormal basis of $T_xS$. Call $S$ *minimal* if $\int_S \operatorname{div}_SX \, dA = 0$ for each smooth $X$ with compact support in the ball.

1. Let $m = 2n$, and let $S$ be a $J_0$-holomorphic curve. Show that $S$ is minimal.
2. Let $S$ be minimal, and let $a(s)$ be the area of $S \cap B^m(s)$. Show that $a(s)/s^2$ does not fall, and that it tends to $\pi$ for $s \to 0$. Use $X = \varphi(|x|/s)\,x$.
3. Compare the proof with that of @thm:jhol-monotonicity.
:::

::: exercise exr:jhol-double-line {level=3}
Let $u_\varepsilon(\zeta) = [\varepsilon\zeta : \zeta^2 : 1]$ for $\varepsilon > 0$, with $u_\varepsilon(\infty) = [0 : 1 : 0]$.

1. Show that $u_\varepsilon$ is an injective holomorphic sphere, and find its equation, its energy and its limit for $\varepsilon \to 0$.
2. Show that the maps converge with all derivatives on $S^2$, so that no bubble forms. What is lost in the limit?
:::

::: exercise exr:jhol-rational-curves {level=4 source=wendl2010}
Let $u = [P_0 : P_1 : P_2]$ with polynomials $P_k$ in $\zeta$ of degree at most $d \ge 1$. They have no common zero, and at least one has the degree $d$.

1. Show that $u$ is a holomorphic sphere in $\mathbb{C}P^2$ with the energy $d\pi$ and $c_1(u) = 3d$.
2. Count the complex parameters of these maps, and subtract those of the Möbius maps. Compare with @eq:jhol-dimension.
3. A curve through a given point satisfies one complex condition. How many points should fix finitely many curves of degree $d$? Prove that for $d = 1$ two points fix exactly one line. Prove that for $d = 2$ five points, no three of them on a line, fix exactly one conic, and that it is the image of a map $u$ as above.
:::

::: exercise exr:jhol-hyperbola {level=2 compute=true}
Parametrize the part of $xy = \varepsilon$ in the unit ball of $(\mathbb{C}^2, \omega_0)$ by $x = \zeta$, and use $\sigma = \log|\zeta|$. Compute its area by Simpson's rule with $200$ intervals in $\sigma$, for $\varepsilon = 0.1$, $0.01$ and $0.001$. Compare with a closed formula up to $10^{-6}$. What is the limit for $\varepsilon \to 0$, and which surface has it?
:::

::: exercise exr:jhol-lean {level=2 lean=true}
Prove the inequality of @lem:jhol-wirtinger in $\mathbb{R}^4$ with the coordinates $(q_1, q_2, p_1, p_2)$, in the squared form.

```lean
example (v w : Fin 4 → ℝ) :
    (v 0 * w 2 + v 1 * w 3 - v 2 * w 0 - v 3 * w 1) ^ 2 ≤
      (∑ i, v i ^ 2) * (∑ i, w i ^ 2) - (∑ i, v i * w i) ^ 2 := by
  sorry
```
:::
