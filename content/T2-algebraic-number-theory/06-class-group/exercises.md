---
title: Exercises
---

::: exercise exr:fcls-minus-7 {level=1}
Show that $\mathbb{Q}(\sqrt{-7})$ has class number $1$.
:::

::: exercise exr:fcls-minus-6 {level=1}
Show that $\mathbb{Q}(\sqrt{-6})$ has class number $2$. Give both halves of the proof.
:::

::: exercise exr:fcls-minus-two {level=1}
Deduce from @thm:fcls-cubes that $(\pm5, 3)$ are the only integer solutions of $x^2 + 2 = y^3$. Compare the proof with that of @prop:dio-mordell-minus-two.
:::

::: exercise exr:fcls-minus-163 {level=1}
Show that $M_K < 9$ for $K = \mathbb{Q}(\sqrt{-163})$, and that $h_K = 1$.
:::

::: exercise exr:fcls-generators {level=2}
Prove @prop:fcls-generators.
:::

::: exercise exr:fcls-minus-21 {level=2}
Show that the class group of $\mathbb{Q}(\sqrt{-21})$ is $\mathbb{Z}/2 \times \mathbb{Z}/2$.
:::

::: exercise exr:fcls-minus-47 {level=2}
Let $K = \mathbb{Q}(\sqrt{-47})$ and $\omega = \frac12(1 + \sqrt{-47})$. Use the numbers $\omega$ and $4 + \omega$ to show that $\operatorname{Cl}(K)$ is cyclic of order $5$.
:::

::: exercise exr:fcls-minus-146 {level=2}
The field $\mathbb{Q}(\sqrt{-146})$ has class number $16$. Find all integer solutions of $x^2 + 146 = y^3$.
:::

::: exercise exr:fcls-cbrt-2 {level=2}
Show that $\mathbb{Q}(\sqrt[3]{2})$ has class number $1$.
:::

::: exercise exr:fcls-sqrt-82 {level=2}
Let $K = \mathbb{Q}(\sqrt{82})$ and $\mathfrak{p}_3 = (3, 1 + \sqrt{82})$.

1. Use the numbers $1 + \sqrt{82}$ and $10 + \sqrt{82}$ to show that $[\mathfrak{p}_3]$ generates $\operatorname{Cl}(K)$ and that $[\mathfrak{p}_3]^4 = 1$.
2. Use the unit $9 + \sqrt{82}$ and @lem:fcls-real-generator to show that the order of $[\mathfrak{p}_3]$ is $4$.
3. Why can no congruence for the norm $\pm9$ prove part 2?
:::

::: exercise exr:fcls-hurwitz {level=3}
Prove @lem:fcls-hurwitz with the value of $T$ in @eq:fcls-hurwitz-constant.
:::

::: exercise exr:fcls-all-principal {level=3}
Prove @cor:fcls-all-principal. Write $\operatorname{Cl}(K)$ as a product of cyclic groups, and take one root for each factor.
:::

::: exercise exr:fcls-fails-26 {level=3}
Let $d = 26 = 3 \cdot 3^2 - 1$.

1. Compute the solutions of $x^2 + 26 = y^3$ that @eq:fcls-cubes-solution gives.
2. The pair $(1, 3)$ is another solution. Which hypothesis of @thm:fcls-cubes fails, and which sentence of the proof is false for this pair?
3. Let $d > 1$ be squarefree with $d \not\equiv 3 \pmod 4$. Show that every integer solution of $x^2 + d = y^3$ that is not given by @eq:fcls-cubes-solution gives a class of order $3$ in $\operatorname{Cl}(\mathbb{Q}(\sqrt{-d}))$.
:::

::: exercise exr:fcls-zeta-11 {level=3}
Let $K = \mathbb{Q}(\zeta)$ with $\zeta = \zeta_{11}$. Its Minkowski bound is $58.96\ldots$.

1. Show that the primes of norm at most $58$ are $(1 - \zeta)$ and the ten primes over $23$.
2. Show that $1 + \zeta + \zeta^3$ has the norm $23$.
3. Show that $h_K = 1$.
:::

::: exercise exr:fcls-nagell {level=3 source=nagell1922}
Let $m \geq 2$, let $D = 2^{m+2} - 1$ be squarefree, and let $K = \mathbb{Q}(\sqrt{-D})$.

1. Show that $\alpha = \frac12(1 + \sqrt{-D})$ is an integer of $K$ of norm $2^m$, and that $(\alpha) = \mathfrak{p}^m$ for a prime $\mathfrak{p}$ over $2$.
2. Show that $[\mathfrak{p}]$ has the order $m$ in $\operatorname{Cl}(K)$.
3. Read off a lower bound for the class numbers of the fields for $m = 2, 3, 5$, and compare with the true values $2$, $3$, $5$.
:::

::: exercise exr:fcls-cohen-lenstra {level=4 source=cohenlenstra1984}
Cohen and Lenstra conjecture that for an odd prime $p$ the share of the imaginary quadratic fields with $p \mid h_K$, ordered by $\lvert d_K\rvert$, tends to
$$ c_p = 1 - \prod_{k=1}^\infty\Bigl( 1 - \frac{1}{p^k} \Bigr) . $$
No case of this is proved.

1. Show that $\frac1p < c_p < \frac{1}{p - 1}$, and compute $c_3$, $c_5$ and $c_7$ to three decimals.
2. Compute the true shares for $\lvert d_K\rvert < 10^3$ and $\lvert d_K\rvert < 10^4$, and compare.
3. The prime $2$ is left out for a reason. Show that for an imaginary quadratic field $K$ the number $h_K$ is even if at least two prime numbers divide $d_K$.
:::

::: exercise exr:fcls-compute {level=2 compute=true}
Write a program for @alg:fcls-class-group. Compute the class groups of all quadratic fields $\mathbb{Q}(\sqrt d)$ with squarefree $d$ and $\lvert d\rvert \leq 200$. Which of the groups are not cyclic? Check the orders in a second way.
:::

::: exercise exr:fcls-lean {level=2 lean=true}
Prove in Lean that the ideal $(2, 1 + \sqrt{-5})$ of $\mathbb{Z}[\sqrt{-5}]$ is not principal. In Mathlib the ring is `ℤ√(-5)`, an element is a pair of integers, and `Zsqrtd.norm_mul` says that the norm is multiplicative.

```lean
import Mathlib.NumberTheory.Zsqrtd.Basic
import Mathlib.RingTheory.PrincipalIdealDomain

example : ¬ (Ideal.span {(2 : ℤ√(-5)), ⟨1, 1⟩}).IsPrincipal := by
  sorry
```
:::
