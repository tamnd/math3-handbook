---
title: Exercises
---

::: exercise exr:dcfr-matrix-product {level=1}
Write $[2; 3, 4]$ as a product of three matrices. Read its value and the convergent before it from the product.
:::

::: exercise exr:dcfr-root-three {level=1}
Compute the approximation constant of $\sqrt3$.
:::

::: exercise exr:dcfr-neighbors {level=1}
Find the three neighbors of $(1, 5, 13)$ in the tree of Markov triples.
:::

::: exercise exr:dcfr-seven-points {level=1}
Find the lengths of the arcs for $\xi = \sqrt2 - 1$ and $N = 7$, and how often each occurs.
:::

::: exercise exr:dcfr-hurwitz {level=2}
Put $S_n = x_{n+1} + q_{n-1}/q_n$. Show that of three numbers $S_{n-1}, S_n, S_{n+1}$ in a row with $n \geq 1$, at least one is greater than $\sqrt5$. Conclude again that $1/k(\xi) \geq \sqrt5$.
:::

::: exercise exr:dcfr-negative {level=2}
Show that $\xi$ and $-\xi$ are equivalent, and find the partial quotients of $-\xi$ from those of $\xi$.
:::

::: exercise exr:dcfr-root-thirteen {level=2}
Show that the Lagrange spectrum contains $\sqrt{13}$.
:::

::: exercise exr:dcfr-coprime {level=2}
Show that two members of a Markov triple have no common factor greater than $1$.
:::

::: exercise exr:dcfr-edges {level=2}
Let $F_n$ be the Fibonacci numbers, and let $P_0 = 0$, $P_1 = 1$, $P_{n+1} = 2P_n + P_{n-1}$. Show that $(1, F_{2n-1}, F_{2n+1})$ and $(2, P_{2n-1}, P_{2n+1})$ are Markov triples for $n \geq 1$, up to the order.
:::

::: exercise exr:dcfr-first-integral {level=2}
Compute $A_1$ and $A_2$ in @eq:dcfr-integrals. Deduce from $A_2$ that $\frac{19}{7} < e < 2.7265$.
:::

::: exercise exr:dcfr-square {level=2}
Let $\xi^2$ be irrational. Show that $\mu(\xi) \leq 2\mu(\xi^2)$.
:::

::: exercise exr:dcfr-moebius {level=2}
Let $\xi$ be irrational, and let $a, b, c, d$ be integers with $ad - bc \neq 0$. Show that $\frac{a\xi+b}{c\xi+d}$ has the irrationality exponent of $\xi$.
:::

::: exercise exr:dcfr-e-quotient {level=2}
Show that $\frac{e+1}{e-1} = [2; 6, 10, 14, \dots]$. First deduce $A_{n+1} = (4n+2)A_n + A_{n-1}$ from @eq:dcfr-e-recurrences.
:::

::: exercise exr:dcfr-third {level=3}
Show that the third element of the Lagrange spectrum is $\sqrt{221}/5$, and that it belongs to the numbers equivalent to $[\overline{2; 2, 1, 1}]$ only.
:::

::: exercise exr:dcfr-uncountable {level=3}
Show that uncountably many numbers have the approximation constant $\frac13$. Separate blocks $2, 2$ by longer and longer runs of $1$.
:::

::: exercise exr:dcfr-prime-power {level=4 source=zhang2007}
Let $m = p^n$ be a Markov number with a prime $p$ and $n \geq 1$. Show that $m$ is the largest entry of exactly one Markov triple. For two triples $(a, b, m)$ and $(a', b', m)$ look at $(ab')^2 - (a'b)^2$ and at $(aa')^2 - (bb')^2$ modulo $m^2$.
:::

::: exercise exr:dcfr-table {level=2 compute=true}
Make a table of $1/k(\sqrt d)$ for the non-square $d \leq 50$ with @prop:dcfr-period. Guess a formula and prove it.
:::

::: exercise exr:dcfr-lean {level=2 lean=true}
Prove the descent step of the tree of Markov triples in Lean.

```lean
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

example (x y z : ℤ) (hx : 0 < x) (hxy : x < y) (hyz : y < z)
    (h : x ^ 2 + y ^ 2 + z ^ 2 = 3 * x * y * z) :
    x ^ 2 + y ^ 2 + (3 * x * y - z) ^ 2 = 3 * x * y * (3 * x * y - z) ∧
      0 < 3 * x * y - z ∧ 3 * x * y - z < y := by
  sorry
```
:::
