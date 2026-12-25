---
title: Exercises
---

::: exercise exr:dlwt-cube-root {level=1}
Multiply $1 + \gamma e$ over the three conjugates $\gamma$ of $\sqrt[3]{2}$.
:::

::: exercise exr:dlwt-log-two {level=1}
Deduce from the case $n = 2$ of @thm:dlwt-linear that $\log2$ is transcendental.
:::

::: exercise exr:dlwt-arctan {level=1}
Show that $\arctan2$ is transcendental.
:::

::: exercise exr:dlwt-formal-product {level=1}
Compute the product of the formal sums $[0] + [1]$ and $[0] - [1] + [2]$. Which terms cancel?
:::

::: exercise exr:dlwt-pi-twice {level=2}
Give two proofs from @thm:dlwt-linear that $\pi$ is transcendental, one with $e^{i\pi}$ and one with a value of the sine.
:::

::: exercise exr:dlwt-pairs {level=2}
Show that $e$ and $e^{\sqrt2}$ are algebraically independent over $\mathbb{Q}$. Are $e$, $e^{\sqrt2}$ and $e^{(1+\sqrt2)/2}$?
:::

::: exercise exr:dlwt-arc-end {level=2}
An arc of the unit circle begins at $(1, 0)$ and has an algebraic length $s > 0$. Show that both coordinates of its other end are transcendental.
:::

::: exercise exr:dlwt-hyperbolic {level=2}
Let $\alpha \neq 0$ be algebraic. Show that $\sinh\alpha$, $\cosh\alpha$ and $\tanh\alpha$ are defined and transcendental.
:::

::: exercise exr:dlwt-tan-fixed {level=2}
Show that every real solution $x \neq 0$ of $\tan x = x$ is transcendental.
:::

::: exercise exr:dlwt-order-products {level=2}
In the order of @lem:dlwt-order let $z \prec w$. Show that $rz \prec rw$ for real $r > 0$, and that $-w \prec -z$. For which $u \in \mathbb{C}$ does $z \prec w$ imply $uz \prec uw$ for all $z$ and $w$?
:::

::: exercise exr:dlwt-pair-three {level=2}
Let $C = [\sqrt2] + [-\sqrt2]$, $l = 1$ and $p = 3$. Compute $J_1$ and $J_2$ under the assumption $\operatorname{ev}(C) = 0$, and check @eq:dlwt-congruence.
:::

::: exercise exr:dlwt-omega {level=2}
Show that $xe^x = 1$ has exactly one real solution, and that it is transcendental.
:::

::: exercise exr:dlwt-e-coefficients {level=2}
Which of these series satisfy conditions 2 and 3 of @def:dlwt-e-function: $\sin\beta z$ with algebraic $\beta$, $\ \sum z^n$, $\ \sum z^n/(n!)^2$?
:::

::: exercise exr:dlwt-log-independent {level=2}
Suppose that Schanuel's conjecture is true. Show that $\log2$ and $\log3$ are algebraically independent.
:::

::: exercise exr:dlwt-polynomial-value {level=3}
Let $P(x, y)$ be a polynomial with algebraic coefficients, and let $\alpha \neq 0$ be algebraic. Suppose that the polynomial $P(\alpha, y)$ is not zero. Show that $P(\alpha, e^\alpha) \neq 0$. When is this value algebraic?
:::

::: exercise exr:dlwt-tower {level=3}
Suppose that Schanuel's conjecture is true. Show that $e$ and $e^e$ are algebraically independent, and then that $e$, $e^e$ and $e^{e^e}$ are.
:::

::: exercise exr:dlwt-linear-form {level=4 source=popken1929}
Find a lower bound for $\lvert a_0 + a_1e + a_2e^2\rvert$, for integers $a_i$ that are not all zero and have $\lvert a_i\rvert \leq H$ with $H \geq 3$. The bound may depend on $H$ only. Show that $H^{-c\log\log H}$ is possible with an absolute constant $c$. (Use the fractions of @prop:dliu-hermite-fractions with a suitable prime.)
:::

::: exercise exr:dlwt-lean {level=2 lean=true}
In Mathlib the ring $\mathcal{E}$ is `AddMonoidAlgebra ℂ ℂ`, and $\beta[\alpha]$ is `single α β`. Prove in Lean the rule for the product of two exponentials, and that $\mathcal{E}$ has no zero divisors.

```lean
import Mathlib.Algebra.Group.UniqueProds.VectorSpace
import Mathlib.Algebra.MonoidAlgebra.NoZeroDivisors
import Mathlib.Analysis.Complex.Basic

open AddMonoidAlgebra in
example (z w : ℂ) :
    (single z 1 * single w 1 : AddMonoidAlgebra ℂ ℂ) = single (z + w) 1 := by
  sorry

example (a b : AddMonoidAlgebra ℂ ℂ) (ha : a ≠ 0) (hb : b ≠ 0) :
    a * b ≠ 0 := by
  sorry
```
:::
