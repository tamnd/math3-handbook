---
title: Exercises
---

::: exercise exr:dmet-twelve {level=1}
List the reduced fractions with the denominator $12$ in $[0, 1)$. Find $\operatorname{leb}(A_{12})$ for $\psi(12) = \frac14$ and for $\psi(12) = \frac12$.
:::

::: exercise exr:dmet-square {level=1}
Let $\psi(q) = \frac1{q^2}$. Show that $\operatorname{leb}(W(\psi)) = 0$, that the union of the $A_q$ with $q \geq 10$ has a measure less than $\frac29$, and that $W(\psi)$ contains no rational number.
:::

::: exercise exr:dmet-coprime {level=1}
Let $\gcd(q, r) = 1$. Show that modulo $qr$ each $k$ prime to $qr$ has the form $ar - bq$ for exactly one pair with $a$ prime to $q$ modulo $q$ and $b$ prime to $r$ modulo $r$. Compare $\operatorname{leb}(A_4 \cap A_5)$ with the product of the measures for $\psi(4) = \psi(5) = \frac12$.
:::

::: exercise exr:dmet-vwa {level=1}
Show that the set of the very well approximable numbers in $[0, 1)$ has measure $0$.
:::

::: exercise exr:dmet-primes {level=2}
Let $\psi(q) = 0$ if $q$ is not a prime. Show that $\sum_p\psi(p)\frac{\varphi(p)}p$ and $\sum_p\psi(p)$ both converge or both diverge. Find $\operatorname{leb}(W(\psi))$ for $\psi(p) = \frac1p$ and for $\psi(p) = p^{-1.1}$.
:::

::: exercise exr:dmet-block {level=2}
Take $N = 30$ and $\varepsilon = \frac1{10}$ in @ex:dmet-counterexample. List the values of $\psi$, compute the two sums, and find the measure of the set of the $\xi \in [0, 1)$ with $\lVert q\xi\rVert < \psi(q)$ for some divisor $q > 1$ of $30$.
:::

::: exercise exr:dmet-digit {level=2}
Let $E$ be the set of the $\xi \in [0, 1)$ whose decimal expansion contains the digit $7$ infinitely often. Prove with points of density that $\operatorname{leb}(E)$ is $0$ or $1$. Then find it.
:::

::: exercise exr:dmet-constant {level=2}
Let $K \geq 1$. In @lem:dmet-quasi-independence let $\operatorname{leb}(A_q \cap A_r) \leq K\operatorname{leb}(A_q)\operatorname{leb}(A_r)$ for all $q \neq r$. Show that $\operatorname{leb}(E) \geq \frac1K$. Give an example with equality.
:::

::: exercise exr:dmet-parts {level=2}
Let $F(q) = \sum_{n\leq q}\frac{\varphi(n)}n$. Show that $F(q) \geq cq$ for some $c > 0$ and all $q \geq 1$. Deduce the divergent half of @cor:dmet-khinchin from @thm:dmet-duffin-schaeffer by summation by parts.
:::

::: exercise exr:dmet-upper {level=2}
Let $0 < s \leq 1$ and $\sum_qq\bigl(\frac{\psi(q)}q\bigr)^s < \infty$. Show that $\dim_HW(\psi) \leq s$, and deduce the upper half of @thm:dmet-jarnik-besicovitch.
:::

::: exercise exr:dmet-exponent-three {level=2}
Let $X$ be the set of the $\xi \in W(3)$ that lie in no $W(\tau)$ with $\tau > 3$. Show that $\dim_HX = \frac23$. Hint: use the measure $\mu$ of @prop:dmet-mass.
:::

::: exercise exr:dmet-liouville {level=2}
Deduce from @thm:dmet-jarnik-besicovitch that the set of the Liouville numbers has the Hausdorff dimension $0$ (compare @thm:dliu-dimension-zero).
:::

::: exercise exr:dmet-bad-null {level=2}
Show with @lem:dmet-cassels that $\mathrm{Bad}$ has measure $0$. Use no continued fractions.
:::

::: exercise exr:dmet-dense {level=2}
Show from the definition that a winning set is dense in $\mathbb{R}$. Show that $\mathbb{R}$ without one point is $\alpha$-winning for $\alpha \leq \frac12$, and deduce the same for $\mathbb{R}$ without a countable set.
:::

::: exercise exr:dmet-sum-of-two {level=3}
Show that every real number is a sum of two badly approximable numbers. Show more: for real $x_1, x_2, \dots$ there is one $\xi \in \mathrm{Bad}$ such that $x_i - \xi \in \mathrm{Bad}$ for every $i$.
:::

::: exercise exr:dmet-littlewood-half {level=3}
Show @eq:dmet-littlewood for $\alpha = \sqrt2$ and each $\beta \notin \mathrm{Bad}$, and for almost every pair $(\alpha, \beta)$. Show for almost every $\beta$ that even $\liminf_{q\to\infty}q(\log q)\lVert q\sqrt2\rVert\lVert q\beta\rVert = 0$.
:::

::: exercise exr:dmet-exact-order {level=4 source=bugeaud2003}
Let $X$ be the set of the $\xi \in [0, 1)$ with $\lvert\xi - \frac aq\rvert < q^{-3}$ for infinitely many reduced fractions, but with $\lvert\xi - \frac aq\rvert < q^{-3}(\log q)^{-4}$ for only finitely many. Show that $\dim_HX = \frac23$.
:::

::: exercise exr:dmet-lean {level=2 lean=true}
Prove @prop:dmet-convergence in Lean, for a summable $\psi$ and all fractions $\frac aq$ with $0 \leq a \leq q$.

```lean
import Mathlib.MeasureTheory.OuterMeasure.BorelCantelli
import Mathlib.MeasureTheory.Measure.Lebesgue.Basic

open MeasureTheory Filter

example (ψ : ℕ → ℝ) (h0 : ∀ q, 0 ≤ ψ q) (h : Summable ψ) :
    volume {x : ℝ | ∃ᶠ q : ℕ in atTop, ∃ a ≤ q, |x - a / q| < ψ q / q} = 0 := by
  sorry
```
:::
