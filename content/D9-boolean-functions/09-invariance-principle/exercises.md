---
title: Exercises
---

::: exercise exr:gsip-exp-noise {level=1}
Let $n = 1$, $a \in \mathbb{R}$ and $f(z) = e^{a z}$. Compute $U_\rho f$ from @def:gsip-noise. Then expand $f$ in the $h_j$ by @eq:gsip-generating, and check your answer with @prop:gsip-eigen.
:::

::: exercise exr:gsip-halfspace-stab {level=2}
Let $a \in \mathbb{R}^n$ with $\lvert a \rvert = 1$ and $f(z) = \mathbf{1}\{\langle a, z \rangle \le 0\}$. Show that $\operatorname{Stab}_\rho[f] = \frac{1}{4} + \frac{1}{2 \pi} \arcsin \rho$ for $-1 < \rho < 1$, for every $n$ and every such $a$.
:::

::: exercise exr:gsip-h2h3 {level=1}
Use only the formulas for $h_2$ and $h_3$ and the moments of $Z$ to compute $\mathbb{E}[h_2(Z) h_3(Z)]$, $\mathbb{E}[h_2(Z)^2]$ and $\mathbb{E}[h_3(Z)^2]$.
:::

::: exercise exr:gsip-cube-power {level=1}
Write $z^3$ and $z^4$ as combinations of $h_0, \dots, h_4$. Then compute $U_\rho (z^3)$.
:::

::: exercise exr:gsip-derivative {level=2}
Use @eq:gsip-hermite-formula to show that $H_j' = j H_{j-1}$ for $j \ge 1$. Deduce that $h_j' = \sqrt{j} \, h_{j-1}$, and check this for $h_3$.
:::

::: exercise exr:gsip-step-coefficients {level=2}
Let $\theta \in \mathbb{R}$ and $f(z) = \mathbf{1}\{z \le \theta\}$ on $\mathbb{R}$. Use @eq:gsip-rodrigues to show that $\hat{f}(0) = \Phi(\theta)$ and $\hat{f}(j) = -\Phi'(\theta) \, h_{j-1}(\theta)/\sqrt{j}$ for $j \ge 1$.
:::

::: exercise exr:gsip-majority-weights {level=3}
Use @exr:gsip-step-coefficients with $\theta = 0$ to find the Hermite coefficients of $\operatorname{sgn}$. Show that their squares are the numbers $c_j$ of @eq:nstb-arcsin. Then prove $\operatorname{Stab}_\rho[\operatorname{sgn}] = \frac{2}{\pi} \arcsin \rho$ in Gaussian space without Sheppard's formula.
:::

::: exercise exr:gsip-completeness {level=3}
Let $\mu$ be a law on $\mathbb{R}$ with $\int e^{c \lvert v \rvert} \, d\mu(v) < \infty$ for some $c > 0$. Let $f \in L^2(\mu)$ be orthogonal to all polynomials. Show that $f = 0$ almost everywhere. Show first that $\int f(v) e^{i t v} \, d\mu(v)$ is $0$ for $\lvert t \rvert < c/2$ when $f$ is orthogonal to all polynomials, and then that it is $0$ for all $t$.
:::

::: exercise exr:gsip-lean-h2 {level=2 lean=true}
Prove in Lean with Mathlib that $h_2$ is orthogonal to $h_0$ under the standard normal law.

```lean
import Mathlib

open MeasureTheory ProbabilityTheory

theorem hermite_two_orth_zero :
    ∫ x, (x ^ 2 - 1) / Real.sqrt 2 ∂(gaussianReal 0 1) = 0 := by
  sorry
```
:::

::: exercise exr:gsip-sharp {level=3}
Let $1 < p < q < \infty$ and $\sqrt{(p - 1)/(q - 1)} < \rho \le 1$. Use $f(z) = e^{a z}$ on $\mathbb{R}$ to show that $\lVert U_\rho f \rVert_q > \lVert f \rVert_p$ for every $a \ne 0$. So the range of $\rho$ in @thm:gsip-hypercontractive is exact.
:::

::: exercise exr:gsip-sum-influences {level=1}
Let $F = (x_1 + \dots + x_n)/\sqrt{n}$. Find all $\operatorname{Inf}_t[F]$ and the right side of @eq:gsip-invariance. For $\psi(s) = s^4$, compare it with the true difference of the fourth moments for signs and Gaussian variables.
:::

::: exercise exr:gsip-fourth-nine {level=1}
Find a law on three points that satisfies @eq:gsip-moments with $\mathbb{E}[Z^4] = 9$. Show that a uniform variable on $[-\sqrt{3}, \sqrt{3}]$ satisfies @eq:gsip-moments with $\mathbb{E}[Z^4] = \frac{9}{5}$.
:::

::: exercise exr:gsip-cyclic-moments {level=2}
Let $n \ge 5$ and let $f$ be the cyclic sum of @sec:gsip-opening. Derive @eq:gsip-cyclic-moments: expand $n^2 f^4$ as a sum over ordered quadruples of edges, and find which quadruples have a nonzero mean for signs and for Gaussian variables. What changes for $n = 4$?
:::

::: exercise exr:gsip-two-bits {level=2}
Let $F = x_1 x_2$. Show that @eq:gsip-invariance holds for $\psi(s) = s^4$, but that the bound is useless. Then show that $\Pr[\lvert F(x) \rvert \le \frac{1}{2}] = 0$ while $\Pr[\lvert G_1 G_2 \rvert \le \frac{1}{2}] > 0$. Which quantity in the theorem stays large?
:::

::: exercise exr:gsip-third-moment {level=2}
Let $F$ be multilinear of degree at most $k$. Let $X$ and $Y$ have independent coordinates with mean $0$ and variance $1$, each with finitely many values of probability at least $\lambda$. The third moments may differ. Let $\psi''$ be Lipschitz with the constant $M$. Show that the difference of the means is at most $\frac{M}{3} (9/\lambda)^{3k/4} \sum_t \operatorname{Inf}_t[F]^{3/2}$.
:::

::: exercise exr:gsip-two-polynomials {level=2}
Let $F_1$ and $F_2$ be multilinear of degree at most $k$, with $X$ and $Y$ as in @thm:gsip-invariance. Let $\Psi : \mathbb{R}^2 \to \mathbb{R}$ have continuous partial derivatives of order $4$, all bounded by $M$. Bound the difference of $\mathbb{E}[\Psi(F_1(X), F_2(X))]$ and $\mathbb{E}[\Psi(F_1(Y), F_2(Y))]$ by $\frac{2M}{3} \, 9^k \sum_t (\operatorname{Inf}_t[F_1]^2 + \operatorname{Inf}_t[F_2]^2)$.
:::

::: exercise exr:gsip-mean-abs {level=2}
Let $F = (x_1 + \dots + x_n)/\sqrt{n}$. Use part 1 of @cor:gsip-lipschitz to bound $\lvert \mathbb{E} \lvert F(x) \rvert - \sqrt{2/\pi} \rvert$. Compute both sides for $n = 100$, with $\mathbb{E} \lvert x_1 + \dots + x_n \rvert = n \binom{n - 1}{\lfloor (n - 1)/2 \rfloor} 2^{1 - n}$.
:::

::: exercise exr:gsip-cyclic-cdf {level=2 compute=true}
For the cyclic sum $f$, compute $\sup_u \lvert \Pr[f(x) \le u] - \Pr[f(G) \le u] \rvert$ for $n = 5, \dots, 100$. Use the law on the cube from @sec:gsip-opening and the eigenvalues on the Gaussian side. Show that the gap is at least half of the largest atom of $f(x)$, and compare it with $2 \Phi'(0)/\sqrt{n}$.
:::

::: exercise exr:gsip-cdf-degree {level=2}
Take @eq:gsip-carbery-wright as given. Let $F$ have degree at most $k \ge 1$ and $\operatorname{Var}(F(X)) = 1$, with $X$ uniform signs. Prove $\lvert \Pr[F(X) \le u] - \Pr[F(G) \le u] \rvert \le (C k + 70) \, \delta^{1/(4k + 1)}$ for all $u$.
:::

::: exercise exr:gsip-carbery-wright-two {level=3}
This is our exercise, a case of @eq:gsip-carbery-wright in one variable. Let $p(z) = a z^2 + b z + c$ with $\mathbb{E}[p(Z)^2] = 1$. Show that $\Pr[\lvert p(Z) \rvert \le \varepsilon] \le 14 \sqrt{\varepsilon}$ for all $\varepsilon > 0$, in four steps.

1. Show that $\{\lvert p \rvert \le \varepsilon\}$ is a union of at most two closed intervals.
2. If $\lvert p \rvert \le \varepsilon$ at $c_0 - L/2$, $c_0$ and $c_0 + L/2$, show that $\lvert p(z) \rvert \le 2 \varepsilon (1 + 2 \lvert z - c_0 \rvert/L)^2$ for all $z$.
3. Bound the probability of a component of length at most $1$ by $2.84 \sqrt{\varepsilon}$.
4. Bound the probability of a longer component by $6.56 \sqrt{\varepsilon}$, and add.
:::

## Talk about it

- The cube and Gaussian space have the same multilinear polynomials but different functions. Explain with $x_1^2$ and with $x_1 x_2$ why the comparison uses multilinear polynomials with small influences.
- Why does the proof of @thm:gsip-invariance need equal third moments, while @prop:gsip-sums needs only equal variances?
- *Teach it.* In ten minutes, explain the replacement of one variable at a time for $\psi(s) = s^4$ and the cyclic sum. Show the rows of @fig:gsip-replace, the Taylor step and the lemma of Bonami.
