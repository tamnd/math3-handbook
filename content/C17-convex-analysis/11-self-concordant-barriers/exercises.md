---
title: Exercises
---

::: exercise exr:scbr-dikin-interval {level=1}
Find the Dikin interval $W(\frac14)$ of $\phi(x) = -\log x - \log(1 - x)$ on $(0, 1)$. Check that it lies in $(0, 1)$, and compare its ends with $0$ and $\frac12$.
:::

::: exercise exr:scbr-decrement {level=1}
Let $c \in \mathbb{R}$ and $\phi(x) = c x - \log x$ on $(0, \infty)$. Show that $\lambda(x) = \lvert c x - 1 \rvert$. For which $c$ has $\phi$ a minimizer? Check @prop:scbr-minimum in both cases.
:::

::: exercise exr:scbr-inverse {level=1}
Compute $\lvert \phi''' \rvert / (\phi'')^{3/2}$ for $\phi(x) = 1/x$ on $(0, \infty)$. Is $\phi$ self-concordant? Is $a \phi$ self-concordant for some $a > 0$?
:::

::: exercise exr:scbr-box {level=1}
Let $a_i < b_i$ and $\phi(x) = -\sum_{i=1}^n \big( \log(x_i - a_i) + \log(b_i - x_i) \big)$ on the box $\prod_i (a_i, b_i)$.

1. Show by @prop:scbr-barrier-rules that $\phi$ is a $2n$-barrier.
2. Show that $\phi$ is an $n$-barrier, and that its [[barrier-parameter|barrier parameter]] is $n$.
:::

::: exercise exr:scbr-psd-identity {level=1}
Let $\phi(X) = -\log \det X$ on the positive definite matrices in $\mathbb{S}^2$, with the trace product. Use $\phi'(X) = -X^{-1}$ and $\phi''(X)[H] = X^{-1} H X^{-1}$. For $X = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$ compute $\phi'(X)$ and $\phi''(X)[X]$, and check the identities of @prop:scbr-homogeneous with $\nu = 2$.
:::

::: exercise exr:scbr-sum-rule {level=2}
Prove the following without @prop:ipm-self-concordant-calculus.

1. If $\phi_1$ and $\phi_2$ are self-concordant on $Q$, so is $\phi_1 + \phi_2$. Use $s^{3/2} + t^{3/2} \le (s + t)^{3/2}$ for $s, t \ge 0$.
2. If $\phi$ is self-concordant and $a \ge 1$, then $a \phi$ is self-concordant.
3. For $0 < a < 1$ the function $-a \log x$ is not self-concordant.
:::

::: exercise exr:scbr-epi-log {level=2 source=nemirovski1996}
Show with @lem:scbr-hypograph that $\phi(u, t) = -\log(t + \log u) - \log u$ is a $2$-barrier on the epigraph $\{ (u, t) : u > 0 , \ t > -\log u \}$.
:::

::: exercise exr:scbr-epi-entropy {level=2 source=nemirovski1996}
Show that $\phi(x, t) = -\log(t - x \log x) - \log x$ is a $2$-barrier on the epigraph $\{ (x, t) : x > 0 , \ t > x \log x \}$.
:::

::: exercise exr:scbr-twice {level=2}
Describe the square $(0, 1)^2$ by the five rows $x_1 > 0$, $x_1 < 1$, $x_1 < 1$, $x_2 > 0$, $x_2 < 1$, so that one row appears twice. Find the [[analytic-centre|analytic centre]] of the logarithmic barrier of these rows, and its parameter by @prop:scbr-barrier-rules.
:::

::: exercise exr:scbr-random-polygon {level=2 compute=true}
For $m = 12$ let $\theta_i = 2\pi(i + u_i)/m$ with independent $u_i$ uniform in $[0, 1)$, and let $Q = \{ x \in \mathbb{R}^2 : \langle a_i, x \rangle < 1 \}$ with $a_i = (\cos \theta_i, \sin \theta_i)$.

1. Why is $Q$ bounded, and why is $0 \in Q$?
2. Write a program for the damped Newton method of @sec:scbr-newton on $\phi(x) = -\sum_i \log(1 - \langle a_i, x \rangle)$, from $x_0 = 0$. Print $\lambda(x_k)$ until it is below $10^{-10}$.
3. Check that once $\lambda < \frac14$, each step roughly squares $\lambda$, as @thm:scbr-newton predicts.
:::

::: exercise exr:scbr-logdet-conjugate {level=2}
Show that the [[conjugate-barrier|conjugate barrier]] of $\phi(X) = -\log \det X$ on $\operatorname{int} \mathbb{S}^n_+$ is $\phi_*(S) = -\log \det S - n$. Check the identity $-\phi'(X) = X^{-1}$ and the inverse map of @thm:scbr-conjugate.
:::

::: exercise exr:scbr-geomean {level=2}
Let $0 < \alpha < 1$ and $f(y, z) = y^\alpha z^{1 - \alpha}$ on $U = \{ y, z > 0 \}$. For a direction $(b, c)$ let $p = b/y$ and $q = c/z$.

1. Show that $D^2 f[h, h] = -\alpha(1 - \alpha)(p - q)^2 f$ and $D^3 f[h, h, h] = \alpha(1 - \alpha)(p - q)^2 \big( (2 - \alpha) p + (1 + \alpha) q \big) f$.
2. Conclude with @lem:scbr-hypograph that $-\log(y^\alpha z^{1 - \alpha} - x) - \log y - \log z$ is a $3$-barrier on $\{ (x, y, z) : y, z > 0 , \ x < y^\alpha z^{1 - \alpha} \}$, and that its parameter is $3$.
:::

::: exercise exr:scbr-ball {level=2}
Show that $\phi(x) = -\log(1 - \lVert x \rVert^2)$ is a $1$-barrier on the open unit ball of $\mathbb{R}^n$. More generally, show this for $-\log f$, where $f$ is a concave quadratic function and the domain is $\{ f > 0 \}$.
:::

::: exercise exr:scbr-kernel {level=3}
Let $\phi$ be self-concordant on $Q$, let $x \in Q$, and let $\phi''(x) v = 0$.

1. Show that $\phi''(y) v = 0$ for all $y \in Q$. Use @eq:scbr-three along the segment from $x$ to $y$.
2. Show that $t \mapsto \phi(y + t v)$ is affine, and that $y + t v \in Q$ for all $t \in \mathbb{R}$ if $\phi$ is closed.
3. Show by $\phi(x) = -\log x_1 + x_2$ on $\{ x_1 > 0 \}$ that $\phi$ need not be constant along $v$.
:::

::: exercise exr:scbr-symmetric {level=3}
Let $a_1, \dots, a_m$ span $\mathbb{R}^n$, $Q = \{ x : \lvert \langle a_i, x \rangle \rvert < 1 \text{ for all } i \}$ and $\phi(x) = -\sum_i \log(1 - \langle a_i, x \rangle^2)$.

1. Show that $\phi$ is a $2m$-barrier with the analytic centre $0$.
2. Show that $Q \subseteq W(0, \sqrt{2m})$, and that this is tight for the cube, where $a_i = e_i$.
3. A symmetric set does not always lie in $W(0, \sqrt\nu)$. Let $\psi(t) = -\log(1 - t^2) + 100 t^2$ on $(-1, 1)$, with the barrier parameter $\nu$. Show that $\psi'^2 < 202 \psi''$, so $\nu < 202 = \psi''(0)$, and conclude that $(-1, 1) \not\subseteq W(0, \sqrt\nu)$.
:::

::: exercise exr:scbr-products {level=3}
Let $K, K_1, K_2$ be proper cones, and $\phi_K$ as in @eq:scbr-laplace.

1. Show that $\phi_{K_1 \times K_2}(x_1, x_2) = \phi_{K_1}(x_1) + \phi_{K_2}(x_2)$.
2. Let $A$ be invertible. Show that $(A K)^* = A^{-\mathsf T} K^*$ and $\phi_{A K}(A x) = \phi_K(x) - \log \lvert \det A \rvert$.
3. Derive $\phi_{\mathbb{R}^n_+}$ from $\phi_{\mathbb{R}_+}$, and show that $\phi_K(A x) = \phi_K(x) - \log \lvert \det A \rvert$ whenever $A K = K$.
:::

::: exercise exr:scbr-homogeneous-cone {level=3}
A proper cone $K$ is *homogeneous* if for all $x, y \in \operatorname{int} K$ there is an invertible linear $A$ with $A K = K$ and $A x = y$. Show that then $\phi_K(x) - \frac12 \log \det \phi_K''(x)$ is constant on $\operatorname{int} K$. Check this for $\mathbb{R}^n_+$.
:::

::: exercise exr:scbr-lean-hessian {level=2 lean=true}
The proof of @thm:scbr-dikin starts from a fact in one variable: if $\psi > 0$ and $\lvert \psi' \rvert \le 2 \psi^{3/2}$, then $u = \psi^{-1/2}$ has $\lvert u' \rvert \le 1$. Prove the resulting bounds in Lean.

```lean
import Mathlib

theorem scbr_hessian_compare (ψ ψ' : ℝ → ℝ) (hpos : ∀ t, 0 < ψ t)
    (hd : ∀ t, HasDerivAt ψ (ψ' t) t)
    (hb : ∀ t, |ψ' t| ≤ 2 * ψ t * Real.sqrt (ψ t)) (t : ℝ) (ht : 0 ≤ t) :
    1 / Real.sqrt (ψ t) ≤ 1 / Real.sqrt (ψ 0) + t ∧
      1 / Real.sqrt (ψ 0) - t ≤ 1 / Real.sqrt (ψ t) := by
  sorry
```
:::

## Talk about it

- The logarithmic barrier of a polytope has a parameter that counts the rows, and the barrier of @sec:scbr-entropic has one that counts the dimension. Which one would you use for a polytope with a million rows in $\mathbb{R}^{10}$, and why?
- The analytic centre depends on the description of a set, and the [[universal-barrier|universal barrier]] depends only on the set. Is the dependence on the description a defect?
- The constant $2$ in self-concordance and the constant $2$ in @lem:scbr-third-moment are reached by the same function, $-\log x$. Is this a coincidence?
- What is a barrier good for if nobody can compute its gradient?
