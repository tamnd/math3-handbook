---
title: Exercises
---

::: exercise exr:hsev-square {level=1}
Let $f(z) = \lvert z \rvert^2$ on $\mathbb{C}^n$. Compute $\bar\partial f$ and $\partial\bar\partial f$. At which points is $f$ complex differentiable?
:::

::: exercise exr:hsev-ellipsoid {level=1}
Let $a, b > 0$. Find the volume of $\{ (z, w) : \lvert z \rvert^2 / a^2 + \lvert w \rvert^2 / b^2 < 1 \}$ in two ways: with @eq:hsev-volume, and with a linear map and @eq:hsev-jacobian.
:::

::: exercise exr:hsev-product-series {level=1}
Find the power series of $\frac{1}{(1 - z)(1 - w)}$ at the origin, and all points of $\mathbb{C}^2$ where it converges absolutely.
:::

::: exercise exr:hsev-closed-forms {level=1}
Which of the forms $\bar w \, d\bar z + \bar z \, d\bar w$, $\bar w \, d\bar z - \bar z \, d\bar w$ and $e^z w \bar z \, d\bar z$ on $\mathbb{C}^2$ are $\bar\partial$-closed? Solve $\bar\partial u = f$ for those that are.
:::

::: exercise exr:hsev-cusp {level=1}
Let $M = \{ (z, w) : z^2 = w^3 \}$. Show that $t \mapsto (t^3, t^2)$ is a bijection from $\mathbb{C}$ onto $M$, and that $M$ without the origin is a complex submanifold. Show that near the origin $M$ is not a graph $w = g(z)$ or $z = g(w)$ with $g$ holomorphic.
:::

::: exercise exr:hsev-modulus-only {level=2}
Let $\Omega \subseteq \mathbb{C}^n$ be open and $f \in \mathcal{O}(\Omega)$. Suppose that $f(z) = f(w)$ if $\lvert z_1 \rvert = \lvert w_1 \rvert$ and $z_j = w_j$ for $j \ge 2$. Show that $\partial_1 f = 0$ on $\Omega$.
:::

::: exercise exr:hsev-growth {level=2}
Let $f \in \mathcal{O}(\mathbb{C}^2)$ and $\lvert f(z, w) \rvert \le C (1 + \lvert z \rvert)^\alpha (1 + \lvert w \rvert)^\beta$ with real $\alpha, \beta \ge 0$. Show that $f$ is a polynomial, of degree at most $\alpha$ in $z$ and at most $\beta$ in $w$.
:::

::: exercise exr:hsev-ball-automorphisms {level=2}
Show that a unitary matrix gives an automorphism of $B_n$. Then show that each automorphism of $B_n$ is $U \circ \varphi_a$ with a unitary $U$ and $a \in B_n$, and that $U$ and $a$ are unique.
:::

::: exercise exr:hsev-torus-maximum {level=2}
Let $f$ be continuous on $\overline{P}(a, r)$ and holomorphic on $P(a, r)$. Show that $\lvert f \rvert$ takes its maximum over $\overline{P}(a, r)$ on the torus $\mathbb{T}(a, r)$.

For the ball no smaller set serves all functions: let $S \subset \partial B_n$ with $S \ne \partial B_n$. Find a function $f$, continuous on $\overline{B_n}$ and holomorphic on $B_n$, such that $\lvert f \rvert$ does not take its maximum over $\overline{B_n}$ at any point of $S$.
:::

::: exercise exr:hsev-schwarz-ball {level=2}
Let $F \colon B_n \to B_m$ be holomorphic with $F(0) = 0$. Show that $\lvert F(z) \rvert \le \lvert z \rvert$ on $B_n$ and $\lvert F'(0) v \rvert \le \lvert v \rvert$ for all $v$.
:::

::: exercise exr:hsev-hurwitz {level=2}
1. Let $\Omega \subseteq \mathbb{C}^n$ be a domain, and let $f_k \in \mathcal{O}(\Omega)$ have no zeros and converge locally uniformly to $f$. Show that $f = 0$, or $f$ has no zeros.
2. Let $n \ge 2$, let $f$ be holomorphic near $a$ and $f(a) = 0$. Show that each neighborhood of $a$ contains another zero of $f$.
:::

::: exercise exr:hsev-fold {level=2}
Let $F(z, w) = (z, zw)$. Find $F(\Delta^2)$, and show that it is not open. Show that $F$ is biholomorphic from $\{ (z, w) \in \Delta^2 : z \ne 0 \}$ onto its image, and compute the volume of $F(\Delta^2)$.
:::

::: exercise exr:hsev-lines {level=2}
Let $f(z, w) = \frac{z \lvert w \rvert^2}{\lvert z \rvert^2 + \lvert w \rvert^2}$ and $f(0, 0) = 0$. Show that $f$ is continuous on $\mathbb{C}^2$ and that it is holomorphic on each complex line through 0. Show that $f$ is not holomorphic near 0. Is it real differentiable at 0?
:::

::: exercise exr:hsev-torus {level=2 compute=true}
Let $T_N f(z)$ be the sum @eq:hsev-grid, and let $R > r$. Suppose that for each $j$ the function $f$ is holomorphic on an open set that contains
$$ E_j = \{ \zeta : \lvert \zeta_j \rvert \le R_j , \ \lvert \zeta_i \rvert \le r_i \text{ for } i \ne j \} , \qquad \text{and } \lvert f \rvert \le M \text{ on } E_j . $$

1. Let $z \in P(0, r)$, and let $q$ be the largest of all $\lvert z_j \rvert / r_j$ and $r_j / R_j$. Show that
$$ \lvert T_N f(z) - f(z) \rvert \le \frac{3 n M q^N}{(1 - q)^n (1 - q^N)} . $$
2. Compute the error for $f = \frac{1}{3 - z - w}$ on the unit torus at $z = 0$ for $N = 4, 8, 16, 32$. Which coefficient of the series rules it, and how does it fall?
:::

::: exercise exr:hsev-cartan-fails {level=3}
1. Let $F(z, w) = (z, w + z^2)$ on $\mathbb{C}^2$. Compute $F^m$, and say why this does not contradict the proof of @thm:hsev-cartan.
2. Show that neither $\mathbb{C}^2$ nor $\Delta \times \mathbb{C}$ is biholomorphic to a bounded domain.
:::

::: exercise exr:hsev-polydisc-automorphisms {level=3}
Show that each automorphism of $\Delta^n$ has the form $z \mapsto (g_1(z_{\sigma(1)}), \ldots, g_n(z_{\sigma(n)}))$ with a permutation $\sigma$ and automorphisms $g_j$ of $\Delta$.
:::

::: exercise exr:hsev-shears {level=4 source=forstnerickutzschebauch2022}
Let $G$ be the group of all automorphisms $F$ of $\mathbb{C}^2$ with $F(0) = 0$ and $F'(0) = I$. For a bounded domain that contains 0 the same group is trivial by @thm:hsev-cartan.

1. For $h \in \mathcal{O}(\mathbb{C})$ with $h(0) = h'(0) = 0$ let $S_h(z, w) = (z, w + h(z))$. Show that $h \mapsto S_h$ is an injective homomorphism into $G$. So $G$ contains a copy of the additive group $\mathbb{C}^N$ for each $N$.
2. Show that $G$ is not abelian.
3. Let $k \ge 2$, and let $p, q$ be homogeneous polynomials of degree $k$ in $z, w$ with $\partial_1 p + \partial_2 q = 0$. Find a homogeneous $H$ of degree $k + 1$ with $p = \partial_2 H$ and $q = -\partial_1 H$.
4. Use that the powers $(\alpha z + \beta w)^{k+1}$ span the homogeneous polynomials of degree $k + 1$. Find $F \in G$ with $F(z, w) = (z, w) + (p, q) + O(\lvert (z, w) \rvert^{k+1})$.
:::

::: exercise exr:hsev-lean {level=2 lean=true}
Prove the identity theorem on a bidisc in Lean: a function of two variables that is complex differentiable on the bidisc and 0 near the origin is 0. Use the first theorem below for slices.

```lean
import Mathlib.Analysis.Complex.CauchyIntegral

open Metric Topology

theorem eq_zero_on_disc {g : ℂ → ℂ} {r : ℝ}
    (hg : DifferentiableOn ℂ g (ball 0 r)) (h0 : ∀ᶠ z in 𝓝 0, g z = 0) :
    ∀ z ∈ ball (0 : ℂ) r, g z = 0 := by
  sorry

theorem eq_zero_on_bidisc {f : ℂ × ℂ → ℂ} {r s : ℝ}
    (hf : DifferentiableOn ℂ f (ball 0 r ×ˢ ball 0 s))
    (h0 : ∀ᶠ p in 𝓝 ((0 : ℂ), (0 : ℂ)), f p = 0) :
    ∀ p ∈ ball (0 : ℂ) r ×ˢ ball (0 : ℂ) s, f p = 0 := by
  sorry
```
:::

## Talk about it

- **Teach a classmate.** Explain with the picture of $\lvert z \rvert$ and $\lvert w \rvert$ why the values on the corner of the rectangle fix the function inside.
- **Discuss.** A differential equation with more equations than unknown functions needs a condition. Where else have you met a system that has a solution only if the data fit together?
- **Project.** Compute Cauchy's integral for a function of your choice on a torus. How many points do you need for six correct digits when the torus comes close to a pole?
