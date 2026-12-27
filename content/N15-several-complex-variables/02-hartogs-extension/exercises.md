---
title: Exercises
---

::: exercise exr:hart-four-sets {level=1}
Draw these Reinhardt domains in the plane of $\lvert z \rvert$ and $\lvert w \rvert$ and in the plane of the logarithms. Which ones are logarithmically convex?

1. $\lvert z \rvert + \lvert w \rvert < 1$
2. $\sqrt{\lvert z \rvert} + \sqrt{\lvert w \rvert} < 1$
3. $\lvert z \rvert < \lvert w \rvert < 1$
4. $\max(\lvert z \rvert, \lvert w \rvert) < 1$ and $\min(\lvert z \rvert, \lvert w \rvert) < \frac12$
:::

::: exercise exr:hart-double-power {level=1}
Find the domain of convergence of $\sum_{k \ge 0} z^k w^{2k}$ and its picture in the plane of the logarithms. At which boundary points $(z, w)$ does the sum have an extension?
:::

::: exercise exr:hart-segment {level=1}
Let $n \ge 2$, let $B \subset \mathbb{C}^n$ be an open ball, and let $K \subset B$ be a closed line segment.

1. Show that $B \setminus K$ is connected and that each $f \in \mathcal{O}(B \setminus K)$ extends to $B$.
2. Let $K = \{ (z, w) \in B_2 : z = 0, w \in \mathbb{R} \}$. This set is not compact. Show with @thm:hart-figure that each $f \in \mathcal{O}(B_2 \setminus K)$ still extends to $B_2$.
:::

::: exercise exr:hart-radial {level=1}
Let $f(\zeta) = \varphi(\lvert \zeta \rvert)$ be continuous on $\mathbb{C}$ with compact support. Show that its Cauchy transform is $u(z) = \frac2z \int_0^{\lvert z \rvert} \varphi(s) \, s \, ds$ for $z \ne 0$. Check @ex:hart-disc with the same computation.
:::

::: exercise exr:hart-zeros-compact {level=1}
Let $n \ge 2$ and $f \in \mathcal{O}(\mathbb{C}^n)$, and let $Z = \{ f = 0 \}$ be not empty. Show that $Z$ is not compact.
:::

::: exercise exr:hart-root-bound {level=2}
Let $f \in \mathcal{O}(\Delta^2 \setminus \{ z = 0 \})$ and $\lvert f(z, w) \rvert \le \lvert z \rvert^{-1/2}$. Show that $f$ extends to $\Delta^2$, and that the extension satisfies $\lvert f \rvert \le 1$.
:::

::: exercise exr:hart-values {level=2}
Let $n \ge 2$, let $f$ be holomorphic on the shell $S = \{ r < \lvert z \rvert < R \}$, and let $F$ be its extension to $B(0, R)$. Show that $F$ and $f$ have the same set of values. Show that this is false for $n = 1$, even if $f$ has an extension.
:::

::: exercise exr:hart-triangle {level=2}
Let $T = \{ (z, w) : \lvert z \rvert < \lvert w \rvert < 1 \}$ and $f \in \mathcal{O}(T)$ with the Laurent series $\sum c_{jk} z^j w^k$.

1. For which $(j, k)$ is $c_{jk} = 0$ for all such $f$?
2. Let $f$ be bounded. Show that $c_{jk} = 0$ also for $j + k < 0$.
3. Show that $\frac{z^2}{w}$ is bounded on $T$ and tends to 0 for $(z, w) \to (0, 0)$ in $T$. Show that it has no holomorphic extension to $\Delta^2$.
:::

::: exercise exr:hart-three {level=2}
Let $\Omega$ be the union of the three bidiscs with center 0 and radii $(1, 8)$, $(4, 4)$ and $(8, 1)$. Find $\hat\Omega$ of @thm:hart-reinhardt, and compute both volumes. What is the answer if the middle bidisc has the radii $(2, 2)$?
:::

::: exercise exr:hart-moment-bumps {level=2}
Let $\varphi \in C^\infty_c(\mathbb{C})$ depend only on $\lvert \zeta \rvert$, with $\varphi \ge 0$ and not 0 everywhere.

1. Find the moments $m_j$ of $f_k(\zeta) = \bar\zeta^k \varphi(\zeta)$ for $k \ge 0$.
2. Let $f \in C^1_c(\mathbb{C})$ with $m_j = 0$ for all $j > N$. Find numbers $c_0, \ldots, c_N$ such that $\frac{\partial v}{\partial \bar z} = f - \sum_{k=0}^N c_k f_k$ has a solution with compact support.
3. Give an $f \in C^\infty_c(\mathbb{C})$ for which no finite sum of the $f_k$ is enough.
:::

::: exercise exr:hart-submanifold {level=2}
Let $M \subset \mathbb{C}^n$ be compact, not empty, and a complex submanifold of dimension $k$. Show that $k = 0$ and that $M$ is finite.
:::

::: exercise exr:hart-l2 {level=2}
Let $f \in \mathcal{O}(\Delta^2 \setminus \{ z = 0 \})$ with $\int \lvert f \rvert^2 \, d\lambda < \infty$. Show that $f$ extends to $\Delta^2$. Is it enough that $\int \lvert f \rvert \, d\lambda < \infty$?
:::

::: exercise exr:hart-points {level=2 compute=true}
Let $f(z, w) = \frac{e^{zw}}{2 - z - w}$ as in @ex:hart-circle.

1. Compute the errors of @eq:hart-sum at $(0.8, 0.3)$ for $N = 8, 16, 32$ and $c = 0.6$, and then for $c = 0.7$.
2. The kernel gives the ratio $0.3 / c$ and the pole of $f(0.8, \cdot)$ gives $c / 1.2$. For which $c$ is the larger ratio as small as possible? Compare with part 1.
:::

::: exercise exr:hart-zero-q {level=3}
Let $1 \le q < n$, and let $f$ be a smooth form of type $(0, q)$ on $\mathbb{C}^n$ with compact support and $\bar\partial f = 0$. Show that there is a smooth form $u$ of type $(0, q - 1)$ with compact support and $\bar\partial u = f$. Hint: write $f = d\bar z_n \wedge g + h$, take the transform $G$ of $g$ in $z_n$, and show that $\bar\partial G = f$. Then use induction on $q$ for large $\lvert z_n \rvert$. For $q = n$ give an $f$ for which no such $u$ exists.
:::

::: exercise exr:hart-meromorphic {level=3}
Quotients extend from a Hartogs figure, too. Let $D \subseteq \mathbb{C}$ be a domain, $D_0 \subseteq D$ open and not empty, $0 \le b < 1$, and let $f$ be holomorphic on $D \times \{ b < \lvert w \rvert < 1 \}$ with the Laurent series $f(z, w) = \sum_{k \in \mathbb{Z}} a_k(z) w^k$. Let $m \ge 0$. Suppose that for each $z \in D_0$ there is a polynomial $q_z \ne 0$ in $w$ of degree at most $m$ such that $q_z(w) f(z, w)$ extends to a holomorphic function of $w \in \Delta$.

1. Let $q_z(w) = \sum_{i=0}^m q_i w^i$. Show that $\sum_{i=0}^m q_i \, a_{-k-i}(z) = 0$ for all $k \ge 1$.
2. Show that there are $q_0, \ldots, q_m \in \mathcal{O}(D)$, not all 0 everywhere, such that $Q f$ with $Q(z, w) = \sum_i q_i(z) w^i$ extends to a function $G \in \mathcal{O}(D \times \Delta)$. So $f = \frac GQ$ where $Q \ne 0$. Hint: which determinants of the numbers $a_{-k-i}(z)$ are 0 on $D_0$?
3. Let $g, h \in \mathcal{O}(D_0 \times \Delta)$, let $h$ have no zero with $\lvert w \rvert > b$, and let $f = \frac gh$ for $z \in D_0$ and $b < \lvert w \rvert < 1$. Show that the hypothesis holds on a smaller set $D_0$ with some $m$.
:::

::: exercise exr:hart-bochner {level=3}
Let $n \ge 2$ and $\Omega = \mathbb{C}^n \setminus \{0\}$. A hat over a factor means that it is left out. Let
$$ f = \sum_{j=1}^n (-1)^{j-1} \frac{\bar z_j}{\lvert z \rvert^{2n}} \, d\bar z_1 \wedge \cdots \wedge \widehat{d\bar z_j} \wedge \cdots \wedge d\bar z_n . $$

1. Compare with @eq:hart-form for $n = 2$, and show that $\bar\partial f = 0$.
2. Let $\chi$ be a smooth function on $\mathbb{R}$ with $\chi(s) = 1$ for $s \le 1$ and $\chi(s) = 0$ for $s \ge 2$, and let $\varphi(z) = \chi(\lvert z \rvert)$. Compute $\bar\partial \varphi \wedge f$, and the integral of its coefficient over $\mathbb{C}^n$.
3. Show that there is no smooth form $u$ on $\Omega$ with $\bar\partial u = f$.
:::

::: exercise exr:hart-lines {level=4 source=maneelon2015}
A formal power series $F = \sum_\nu c_\nu z^{\nu_1} w^{\nu_2}$ can be restricted to the line $w = tz$. With $P_k(z, w) = \sum_{i + j = k} c_{ij} z^i w^j$ this gives the series $\sum_k P_k(1, t) z^k$ in one variable. Let $E(F)$ be the set of all $t \in \mathbb{C}$ for which this series has a positive radius of convergence.

1. Let $t_1, t_2, \ldots$ be different numbers that are dense in $\mathbb{C}$, and $F = \sum_{k \ge 0} k! \prod_{i=1}^k (w - t_i z)$. Show that all $t_j$ are in $E(F)$.
2. Show that this $F$ does not converge on any ball with center 0, and that for no $\varepsilon > 0$ there is a holomorphic function on $B(0, \varepsilon)$ with $F$ as its Taylor series.
3. Let $F$ be any formal power series such that $E(F)$ contains a disc. Show that $F$ converges on a ball. Hint: use @thm:baire-category for the sets of all $t$ with $\lvert P_k(1, t) \rvert \le m^k$ for all $k \ge 1$, and then Cauchy's estimates for the polynomials $P_k(1, t)$.
4. Show that for a series that converges on no ball the set $E(F)$ is a countable union of closed sets without interior points.
:::

::: exercise exr:hart-lean {level=2 lean=true}
Let $f(z, \zeta)$ be a function for $z$ in an open set $U$ and $\zeta$ on the circle $C(0, c)$. Prove in Lean that the integral $\int_{C(0,c)} \frac{f(z, \zeta)}{\zeta - w} \, d\zeta$ is holomorphic in $w$ for fixed $z$, and holomorphic in $z$ for fixed $w$. In the second theorem $f'$ is the derivative of $f$ in $z$. Both $f$ and $f'$ are given as continuous functions. For a holomorphic $f$ this holds by @thm:hsev-equivalent. The theorem `hasFPowerSeriesOn_cauchy_integral` of Mathlib helps for $w$. For $z$ use the theorem `intervalIntegral.hasDerivAt_integral_of_dominated_loc_of_deriv_le`.

```lean
import Mathlib.Analysis.Calculus.ParametricIntervalIntegral
import Mathlib.Analysis.Complex.CauchyIntegral

open Metric Set MeasureTheory

theorem cauchy_holomorphic_right {g : ℂ → ℂ} {c : ℝ} (hc : 0 < c)
    (hg : ContinuousOn g (sphere 0 c)) :
    DifferentiableOn ℂ (fun w => ∮ ζ in C(0, c), (ζ - w)⁻¹ * g ζ) (ball 0 c) := by
  sorry

theorem cauchy_holomorphic_left {U : Set ℂ} (hU : IsOpen U) {c : ℝ} (hc : 0 < c)
    {f f' : ℂ → ℂ → ℂ}
    (hf : ContinuousOn (fun p : ℂ × ℂ => f p.1 p.2) (U ×ˢ sphere 0 c))
    (hf' : ContinuousOn (fun p : ℂ × ℂ => f' p.1 p.2) (U ×ˢ sphere 0 c))
    (hd : ∀ z ∈ U, ∀ ζ ∈ sphere (0 : ℂ) c, HasDerivAt (fun z => f z ζ) (f' z ζ) z)
    {w : ℂ} (hw : w ∈ ball 0 c) :
    DifferentiableOn ℂ (fun z => ∮ ζ in C(0, c), (ζ - w)⁻¹ * f z ζ) U := by
  sorry
```
:::

## Talk about it

- A friend says: "$\frac{1}{z}$ on $\mathbb{C}^2$ is a function with a singularity, so @cor:hart-isolated is false." What do you answer?
- We have three proofs that a point can be removed for $n \ge 2$: by @thm:hart-figure, by @thm:hart-extension and by @prop:hart-codim2. Which one would you show first, and what does each one say more?
- For $n = 1$ the equation with compact support needs infinitely many conditions. For $n \ge 2$ it needs $\bar\partial f = 0$. Is this one condition weaker or stronger?
