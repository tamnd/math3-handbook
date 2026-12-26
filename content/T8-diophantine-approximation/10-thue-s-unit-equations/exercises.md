---
title: Exercises
---

::: exercise exr:dsun-six {level=1}
Find the six integer solutions of $x^3 - 3xy^2 + y^3 = 1$ with $\lvert x\rvert, \lvert y\rvert \leq 3$. Show that the map $(x, y) \mapsto (-y, x - y)$ does not change the form, and that it sorts the six solutions into two orbits of size $3$.
:::

::: exercise exr:dsun-two {level=1}
Find all solutions of $x + y = 1$ in $\{2\}$-units of $\mathbb{Q}$, without the help of T2.
:::

::: exercise exr:dsun-ms-triple {level=1}
Check @thm:dsun-mason-stothers for $(t + 1)^2 - (t - 1)^2 = 4t$, and show that the bound is an equality here.
:::

::: exercise exr:dsun-reducible {level=2}
Prove the two exceptional cases of @prop:dsun-thue-condition in detail. For $F = cL^k$ with a linear form $L$, and for $F = cQ^k$ with an indefinite quadratic form $Q$ that is irreducible over $\mathbb{Q}$, find an $m \neq 0$ with infinitely many solutions. Give a reducible cubic form that takes some nonzero value infinitely often, and show that every such cubic form is a constant times the cube of a linear form.
:::

::: exercise exr:dsun-catalan-small {level=2}
Find all integers $a, b \geq 0$ with $1 + 2^a = 3^b$, by congruences modulo $3$ and $4$ and a factorization.
:::

::: exercise exr:dsun-two-three-five {level=2}
Find all integers $a, b, c \geq 1$ with $2^a + 3^b = 5^c$. Which solutions are added if $a, b, c \geq 0$ are allowed?
:::

::: exercise exr:dsun-mod-nine {level=2}
Show that $x^3 - 2y^3 = 5$ has no integer solutions.
:::

::: exercise exr:dsun-six-images {level=2}
Let $x$ be a solution of $x + y = 1$ in $S$-units of $K$, with $y = 1 - x$. Show that $1/x$, $1/(1 - x)$, $(x - 1)/x$ and $x/(x - 1)$ give solutions too. For which $x$ are there fewer than six different values?
:::

::: exercise exr:dsun-golden {level=2}
Find all units $u$ of $\mathbb{Z}[\frac{1 + \sqrt5}2]$ such that $1 - u$ is a unit. Use the norm and the trace.
:::

::: exercise exr:dsun-norm-two {level=2}
Let $K$ be a number field with a prime ideal of norm $2$. Show that there is no unit $u$ of $\mathcal{O}_K$ such that $1 - u$ is a unit.
:::

::: exercise exr:dsun-davenport {level=2}
Let $f, g \in \mathbb{C}[t]$ be coprime, with $f$ not constant and $f^3 \neq g^2$. Show that $\deg(f^3 - g^2) \geq \frac12\deg f + 1$.
:::

::: exercise exr:dsun-degenerate {level=2}
Show that $x_1 + x_2 + x_3 + x_4 = 1$ has infinitely many solutions in $\{2\}$-units of $\mathbb{Q}$, and that all but finitely many of them have a partial sum that is $0$.
:::

::: exercise exr:dsun-recurrence {level=2}
Let $u_0 = 0$, $u_1 = 1$ and $u_{n+2} = 2u_{n+1} - 3u_n$. Show that the hypothesis of @cor:dsun-recurrence holds, and that $u_n \neq 0$ for every $n \geq 1$.
:::

::: exercise exr:dsun-syzygy-two {level=3}
Check part (1) of @lem:dsun-syzygy for $N = 2$, and part (3) for $N = 1$, with the forms given after the lemma.
:::

::: exercise exr:dsun-abc-fermat {level=3}
Assume the abc conjecture. Show that there is an $n_0$ such that $x^n + y^n = z^n$ has no solution in positive integers for $n \geq n_0$, and that for each $n \geq 4$ there are only finitely many solutions with $\gcd(x, y) = 1$.
:::

::: exercise exr:dsun-from-units {level=4}
Derive @thm:dsun-thue from @thm:dsun-s-unit, with Siegel's identity @eq:dsun-siegel-identity [@evertsegyory2015].
:::

::: exercise exr:dsun-compute {level=2}
(Compute.) Find the solutions of $x + y = 1$ in $\{2, 3, 11\}$-units of $\mathbb{Q}$ that come from equations $a + b = c$ with $c \leq 10^{12}$. How many pairs are there, and what does the search prove?
:::

::: exercise exr:dsun-lean {level=2 lean=true}
Use the theorem of Mason and Stothers in the form of Mathlib to show that a solution of $a^3 + b^3 = c^3$ in nonzero coprime polynomials over $\mathbb{Q}$ has $\deg a = 0$.

```lean
import Mathlib.NumberTheory.FLT.Polynomial

open Polynomial

example {a b c : ℚ[X]} (ha : a ≠ 0) (hb : b ≠ 0) (hc : c ≠ 0)
    (hab : IsCoprime a b) (heq : a ^ 3 + b ^ 3 = c ^ 3) : a.natDegree = 0 := by
  sorry
```
:::
