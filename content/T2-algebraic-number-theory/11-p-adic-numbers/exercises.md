---
title: Exercises
---

::: exercise exr:padl-digits {level=1}
Find the digits of $\frac72$ in $\mathbb{Q}_5$.
:::

::: exercise exr:padl-sizes {level=1}
Compute $\lvert 50 \rvert_5$ and $\bigl\lvert \frac{3}{50} \bigr\rvert_5$.
:::

::: exercise exr:padl-squares-seven {level=1}
Which of the numbers $2$, $3$ and $5$ are squares in $\mathbb{Q}_7$?
:::

::: exercise exr:padl-geometric {level=1}
Find the sum $\sum_{n \geq 0} 7^n$ in $\mathbb{Q}_7$ and its digits.
:::

::: exercise exr:padl-seventeen {level=2}
Show that $x^2 \equiv 17 \pmod{2^k}$ has exactly four solutions modulo $2^k$ for every $k \geq 3$.
:::

::: exercise exr:padl-factorials {level=2}
Show that $\sum_{n \geq 0} n \cdot n! = -1$ in every $\mathbb{Q}_p$.
:::

::: exercise exr:padl-product {level=2}
Prove @prop:padl-product.
:::

::: exercise exr:padl-squares {level=2}
Prove @prop:padl-squares.
:::

::: exercise exr:padl-circle {level=2}
Show that $x^2 + y^2 = 3$ has no solution in $\mathbb{Q}_3$.
:::

::: exercise exr:padl-not-isomorphic {level=2}
Let $p \neq q$ be primes. Show that the fields $\mathbb{Q}_p$ and $\mathbb{Q}_q$ are not isomorphic. Hint: find an integer that is a square in only one of them.
:::

::: exercise exr:padl-periodic {level=3}
Prove @prop:padl-periodic.
:::

::: exercise exr:padl-equivalent {level=3}
Prove that part 3 of @prop:padl-equivalent implies part 1.
:::

::: exercise exr:padl-quadratic-extensions {level=3}
How many quadratic extensions does $\mathbb{Q}_p$ have, up to isomorphism?
:::

::: exercise exr:padl-density {level=3}
Let $S$ be a finite set of primes. Show that $\mathbb{Z}$ is dense in $\prod_{p \in S}\mathbb{Z}_p$, and that $\mathbb{Q}$ is dense in $\mathbb{R} \times \prod_{p \in S}\mathbb{Q}_p$. Here $\mathbb{Q}$ stands for its image under $x \mapsto (x, x, \dots, x)$.
:::

::: exercise exr:padl-exponential {level=3}
Show that the series $\sum x^n/n!$ converges in $\mathbb{Q}_p$ exactly when $\lvert x \rvert_p < p^{-1/(p - 1)}$.
:::

::: exercise exr:padl-skolem {level=4 source=skolem1934a}
Let $u_0, u_1, \dots$ be integers with $u_{m + d} = c_1u_{m + d - 1} + \dots + c_du_m$ for all $m \geq 0$, where $c_1, \dots, c_d$ are integers and $c_d \neq 0$. Show that the set of all $m$ with $u_m = 0$ is the union of a finite set and finitely many sets $\{r, r + M, r + 2M, \dots\}$. Skolem found this for sequences of this kind [@skolem1934a]. Hint: write $u_m = wA^mz$ with a matrix $A$, and choose $M$ such that $A^M$ is the identity modulo $p$.
:::

::: exercise exr:padl-compute {level=2 compute=true}
Compute the first $100$ digits of the root of $x^2 = 2$ in $\mathbb{Z}_7$ that is congruent to $3$. How often does each digit occur?
:::

::: exercise exr:padl-lean {level=2 lean=true}
Prove the strong triangle inequality for rational numbers from the facts on $v_p$. In Mathlib the $p$-adic absolute value is `padicNorm`, and `padicValRat.min_le_padicValRat_add` says that $v_p(x + y) \geq \min(v_p(x), v_p(y))$ if $x + y \neq 0$.

```lean
import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.NumberTheory.Padics.PadicNorm

example (p : ℕ) [Fact p.Prime] (x y : ℚ) :
    padicNorm p (x + y) ≤ max (padicNorm p x) (padicNorm p y) := by
  sorry
```
:::
