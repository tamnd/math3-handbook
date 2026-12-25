---
title: Exercises
---

::: exercise exr:dsie-exponents-four {level=1}
Compute the five exponents of @sec:dsie-opening for $n = 4$. Which values of $s$ give Siegel's minimum?
:::

::: exercise exr:dsie-one-equation {level=1}
Find a basis of the lattice of integer solutions of $3x + 5y + 7z = 0$, and check @eq:dsie-covolume for it.
:::

::: exercise exr:dsie-index-two-terms {level=1}
Compute the index of $x^2y + xy^3$ at $(0, 0)$ with the weights $\frac12$ and $\frac14$, that is, for $d = (2, 4)$.
:::

::: exercise exr:dsie-liouville-constant {level=1}
Compute the constant $c(\alpha)$ of @eq:dsie-liouville for $\alpha = \sqrt[3]{2}$. Compare it with $q^3\lvert\alpha - p/q\rvert$ for $\frac11$ and $\frac54$.
:::

::: exercise exr:dsie-cross-product {level=2}
Let $(a, b, c) \neq 0$ be integers with the greatest common divisor $g$. Show with the cross product that the integer solutions of $ax + by + cz = 0$ form a lattice of covolume $\sqrt{a^2 + b^2 + c^2}/g$.
:::

::: exercise exr:dsie-index-power {level=2}
Show that $\operatorname{ind}(P^r) = r\operatorname{ind}P$. Compute the index of $(x^3 - y^2)^5$ at $(0, 0)$ for $d = (3, 2)$ and for $d = (1, 1)$.
:::

::: exercise exr:dsie-index-derivative {level=2}
Let $P = 2x^3 + 2 - 3x^2y$, $\alpha = \sqrt[3]{2}$ and $d = (2, 1)$. Compute the index of $P$ and of $\partial_{10}P$ at $(\alpha, \alpha)$. Is rule 3 of @prop:dsie-index-rules an equality here?
:::

::: exercise exr:dsie-degree-five {level=2}
Let $\alpha = \sqrt[5]{2}$, $\delta = \frac15$ and $m = 10$. Compute $k$, the numbers of unknowns and of equations in @prop:dsie-thue-polynomial, and the exponent in Siegel's lemma.
:::

::: exercise exr:dsie-determinant-family {level=2}
Compute the determinant $W$ for the polynomials of @eq:dsie-two-parameters. For which fractions $p_1/q_1$ can $P$ and $\partial_{10}P$ both vanish at a point $(p_1/q_1, y)$?
:::

::: exercise exr:dsie-gap-five-halves {level=2}
Let $\tau = \frac52$. Show that two different solutions with $q \leq q'$ satisfy $q' > \frac12q^{3/2}$. How many solutions can have a denominator between $10$ and $10^6$?
:::

::: exercise exr:dsie-cubic {level=2}
Let $m \neq 0$ be an integer. Deduce from @thm:dsie-thue that $x^3 - 2y^3 = m$ has only finitely many solutions in integers.
:::

::: exercise exr:dsie-degree-two {level=2}
Show that @thm:dsie-thue for $n = 2$ follows from Liouville's bound. Then let $\alpha$ be rational. Which step of the proof fails, and which exponents give finitely many solutions?
:::

::: exercise exr:dsie-quadratic {level=2}
Show that $\lvert\sqrt2 - p/q\rvert > 1/((2\sqrt2 + 1)q^2)$ for all integers $p$ and $q \geq 1$. Compare the constant with $c(\sqrt2)$. Why can the exponent $2$ not be made smaller?
:::

::: exercise exr:dsie-siegel-thue {level=2}
Show that Siegel's exponent of @sec:dsie-opening is equal to Thue's for $3 \leq n \leq 6$ and smaller for $n \geq 7$.
:::

::: exercise exr:dsie-quadratic-siegel {level=3}
Let $K$ be a real quadratic field with the discriminant $d_K$. Let $1 \leq M < N$, $A \geq 1$, and let $a_{ij} \in \mathcal{O}_K$ have $\operatorname{house}(a_{ij}) \leq A$. Show that $\sum_ja_{ij}x_j = 0$ for $1 \leq i \leq M$ has a solution $x \in \mathcal{O}_K^N$, $x \neq 0$, with
$$ \operatorname{house}(x_j) \leq d_K^{N/(4(N-M))}(2NA)^{M/(N-M)} . $$
:::

::: exercise exr:dsie-loglog {level=3}
Let $\alpha$ be real and $\tau > 2$. Show that there are numbers $c_1$ and $c_2$, which depend only on $\tau$, such that for $N \geq 4$ at most $c_1 + c_2\log\log N$ solutions of @eq:dsie-tau have $q \leq N$.
:::

::: exercise exr:dsie-siegel-exponent {level=4}
Let $1 \leq s < n$. Take $P = \sum_{h \leq s}P_h(x)y^h$ with $(x - \alpha)^m \mid P(x, \alpha)$. Assume that a derivative $\partial_{j0}P$ with $j \leq s + \theta m$ does not vanish at $(p_1/q_1, p_2/q_2)$, where $\theta$ does not depend on $m$ and $p_2/q_2$, and $\theta \to 0$ as $q_1 \to \infty$. Siegel proved this with a determinant of size $s + 1$. Show that @eq:dsie-tau then has finitely many solutions for $\tau > \frac n{s+1} + s$.
:::

::: exercise exr:dsie-lean {level=2 lean=true}
Define the index at $(0, 0)$ in Lean, and prove that a monomial $cx^ay^b$ with $c \neq 0$ has the index $\frac a{d_1} + \frac b{d_2}$.

```lean
import Mathlib.Algebra.MvPolynomial.Basic
import Mathlib.Order.WithBot

open MvPolynomial

noncomputable def ind (d₁ d₂ : ℚ) (P : MvPolynomial (Fin 2) ℚ) : WithTop ℚ :=
  P.support.inf fun s => ((s 0 / d₁ + s 1 / d₂ : ℚ) : WithTop ℚ)

example (d₁ d₂ c : ℚ) (hc : c ≠ 0) (s : Fin 2 →₀ ℕ) :
    ind d₁ d₂ (monomial s c) = ((s 0 / d₁ + s 1 / d₂ : ℚ) : WithTop ℚ) := by
  sorry
```
:::
