---
title: Exercises
---

::: exercise exr:dsub-one {level=1}
Let $\alpha \neq 0$ be real and $\delta > 0$. Show that only finitely many integers $x \neq 0$ satisfy $\lvert\alpha x\rvert < \lvert x\rvert^{-\delta}$. Show that for $\alpha = \frac1{10}$ they do not lie in the proper subspace $0$ of $\mathbb{Q}$.
:::

::: exercise exr:dsub-plane-y {level=1}
Show that $u = (7, 0, 4)$ satisfies $\lvert u\rvert\,\lvert L_1L_2L_3(u)\rvert < 1$ for the forms of @ex:dsub-three-forms.
:::

::: exercise exr:dsub-height-x2y {level=1}
Find the height of the plane $x = 2y$ in $\mathbb{Q}^3$ and a basis of its integer points.
:::

::: exercise exr:dsub-subfield {level=1}
For $L = x + y\sqrt2 + z\sqrt3$, write the norm form on the plane $y = 0$, and find $\gamma$, $e$ and $f$ of the proof of @cor:dsub-norm-form for it.
:::

::: exercise exr:dsub-roth-back {level=2}
Derive Roth's theorem from @thm:dsub-subspace for $n = 2$.
:::

::: exercise exr:dsub-independent {level=2}
Take $n = 2$ and $L_1 = L_2 = \sqrt2\,x_1 - x_2$. Show that the solutions of @eq:dsub-subspace with $\delta = 1$ lie in no finite set of lines.
:::

::: exercise exr:dsub-algebraic {level=2}
Let $\xi = \sum_{k\geq1}10^{-k!}$. Show that for the forms $x_1$ and $\xi x_1 - x_2$ the solutions of @eq:dsub-subspace with $\delta = 1$ lie in no finite set of lines.
:::

::: exercise exr:dsub-exceptional {level=2}
Find the solutions of @eq:dsub-subspace for the forms $x$, $y$, $x - \sqrt2\,y + z$ and $\delta = \frac12$: show that they lie in the planes $x = 0$ and $y = 0$, except for finitely many points.
:::

::: exercise exr:dsub-two-roots {level=2}
Check that $q = 41$ and $q = 10864$ satisfy @eq:dsub-simultaneous for $\alpha = (\sqrt2, \sqrt3)$ and $\delta = \frac12$. Why does the corollary not need to know whether more $q$ exist?
:::

::: exercise exr:dsub-product-two {level=2}
Let $n = 2$. Show $\lambda_1(Q)\lambda_2(Q) \geq \lvert D\rvert/2$ directly from two vectors that attain the minima. Find $\lambda_1(3)$ and $\lambda_2(3)$ for the body of @fig:dsub-body.
:::

::: exercise exr:dsub-dual-body {level=2}
For the forms $x_1$, $\sqrt2\,x_1 - x_2$ and $c = (1, -1)$, find the dual forms and the body $\Pi^\dagger$ of @sec:dsub-parametric. Find $\mu_1(3)$ and $\mu_2(3)$, and check @eq:dsub-dual-minima at $Q = 3$.
:::

::: exercise exr:dsub-cross-four {level=2}
Let $S \subset \mathbb{Q}^4$ be spanned by $(1, 0, 0, 1)$, $(0, 1, 0, 1)$ and $(0, 0, 1, 1)$. Compute their cross product and $H(S)$, and show that the three vectors are a basis of $S \cap \mathbb{Z}^4$.
:::

::: exercise exr:dsub-dichotomy-lines {level=2}
Let $n = 2$, the forms be $x_1$, $\sqrt2\,x_1 - x_2$, $c = (1, -1)$ and $\delta = \frac12$. Show that $S(Q)$ is the line of $v_1$ and $H(S(Q)) = \lvert v_1\rvert_2$. Find $\eta$, $I$, $V(I)$ and $\gamma$ of @prop:dsub-dichotomy, and show directly that no $Q > 4$ has $\lambda_1(Q) \leq Q^{-1/2}$.
:::

::: exercise exr:dsub-quadratic {level=2}
Let $\alpha$ be real algebraic of degree at least $3$, and $\delta > 0$. For a real quadratic number $\beta$ let $H(\beta)$ be the largest absolute value of a coefficient of its primitive minimal polynomial. Show that $\lvert\alpha - \beta\rvert > H(\beta)^{-3-\delta}$ for all but finitely many $\beta$.
:::

::: exercise exr:dsub-two-forms {level=3}
Let $n = 2$. Show that, up to signs, the forms in the proof of @cor:dsub-linear-form are the dual forms of $x_0$, $\alpha_1x_0 - x_1$, $\alpha_2x_0 - x_2$. Use @eq:dsub-dual-minima to show that a small $\lambda_1(Q)$ for one system makes $\mu_1(Q)\mu_2(Q)$ small for the other.
:::

::: exercise exr:dsub-lacunary {level=3}
Use @prop:dsub-repetitions to show that $\xi = \sum_{k\geq0}2^{-2^k}$ is transcendental.
:::

::: exercise exr:dsub-two-places {level=4}
Write a plan of the proof of @thm:dsub-p-adic for $K = \mathbb{Q}$, $S = \{\infty, \ell\}$ with a prime $\ell$, and $n = 3$. Say which steps of Sections 9.3 to 9.7 change and how.
:::

::: exercise exr:dsub-one-lean {level=2 lean=true}
Prove the first claim of @exr:dsub-one in Lean.

```lean
import Mathlib.Analysis.SpecialFunctions.Pow.Real

example (α δ : ℝ) (hα : α ≠ 0) (hδ : 0 < δ) :
    Set.Finite {x : ℤ | x ≠ 0 ∧ |α * x| < |(x : ℝ)| ^ (-δ)} := by
  sorry
```
:::
