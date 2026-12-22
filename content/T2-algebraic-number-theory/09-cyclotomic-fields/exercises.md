---
title: Exercises
---

::: exercise exr:cyfd-norm-seven {level=1}
Show that the norm of $1 - \zeta_7$ is $7$, and that $7$ is a unit times $(1 - \zeta_7)^6$.
:::

::: exercise exr:cyfd-disc-fifteen {level=1}
Show that the discriminant of $\mathbb{Q}(\zeta_{15})$ is $1265625$, once with @eq:cyfd-discriminant and once with @eq:nrmd-composite. Which primes ramify?
:::

::: exercise exr:cyfd-split-five {level=1}
How do $2$ and $11$ split in $\mathbb{Q}(\zeta_5)$? Give the norms of the primes over them, and a generator for each prime over $11$.
:::

::: exercise exr:cyfd-forty-nine {level=1}
Show that $1 + 2^7 \equiv 3^7 \pmod{49}$. What does this say about a proof of the first case for $p = 7$ by a congruence modulo $49$?
:::

::: exercise exr:cyfd-one-plus-zeta {level=2}
Let $n > 1$ be odd. Show that $1 + \zeta_n$ is a unit of $\mathbb{Z}[\zeta_n]$. Write it as a power of $\zeta_n$ times a real number. For which even $n$ is $1 + \zeta_n$ not a unit?
:::

::: exercise exr:cyfd-one-minus-zeta {level=2}
Let $n > 1$ be an integer that is not a power of a prime. Show that $1 - \zeta_n$ is a unit.
:::

::: exercise exr:cyfd-discriminant {level=2}
Prove @prop:cyfd-discriminant.

1. Let $q = p^k > 2$ and $m = \varphi(q)$. Use the equation $q\zeta_q^{q-1} = \Phi_q'(\zeta_q)(\zeta_q^{q/p} - 1)$ to show that the absolute value of the discriminant is $q^m/p^{q/p}$.
2. Prove the formula for all $n \geq 3$ by induction on the number of prime factors.
:::

::: exercise exr:cyfd-small-units {level=2}
For $x \in \mathbb{Z}[\zeta_5]$ let $T(x) = \sum_{a=1}^{4}\lvert\sigma_a(x)\rvert^2$. This measures the size of $x$ in all four embeddings together.

1. Show that $T(x) \geq 4$ for $x \neq 0$.
2. Find all units $u$ with $T(u) < 14$. How many are there?
:::

::: exercise exr:cyfd-eleven {level=2}
Let $x, y, z$ be integers.

1. Show that $x^5 + y^5 = z^5$ implies $11 \mid xyz$.
2. Show that $x^7 + y^7 = z^7$ implies $29 \mid xyz$.
:::

::: exercise exr:cyfd-b32 {level=2}
The numerator of $B_{32}$ is $-7709321041217$, and
$$ B_{14} = \tfrac76, \quad B_{16} = -\tfrac{3617}{510}, \quad B_{18} = \tfrac{43867}{798}, \quad B_{20} = -\tfrac{174611}{330} . $$

1. Show that $37$ is irregular.
2. Show that $17$, $19$ and $23$ are regular.
3. Why is $B_{36}$ not in the list for $p = 37$?
:::

::: exercise exr:cyfd-euclidean-five {level=3}
Prove @prop:cyfd-euclidean for $p = 5$. Let $x = \sum_{i=0}^{4}x_i\zeta_5^i$ with rational $x_i$, and let $T(x) = \sum_{a=1}^{4}\lvert\sigma_a(x)\rvert^2$.

1. Show that $T(x) = \sum_{i < j}(x_i - x_j)^2$.
2. Show that one can change the $x_i$ by integers so that all of them are in an interval of length $\frac45$.
3. Show that then $T(x) \leq \frac{96}{25}$ and $\lvert\operatorname{N}(x)\rvert < 1$, and complete the proof.
:::

::: exercise exr:cyfd-jacobi {level=3}
Prove @prop:cyfd-jacobi. For (c) and (d), multiply the two Gauss sums and collect the terms $\chi(s)\psi(t)\zeta_p^{s+t}$ with the same sum $s + t$.
:::

::: exercise exr:cyfd-quadratic-subfield {level=3}
Do not use Gauss sums in this exercise.

1. Let $p$ be an odd prime. Show that $\mathbb{Q}(\zeta_p)$ has exactly one quadratic subfield $E$. Use the ramified primes to show that $E = \mathbb{Q}(\sqrt{p^*})$ with $p^* = (-1)^{(p-1)/2}p$.
2. Find the three quadratic subfields of $\mathbb{Q}(\zeta_8)$ in the same way.
:::

::: exercise exr:cyfd-two-forms {level=3}
Use the ring $\mathbb{Z}[\omega]$ with $\omega = \zeta_3$.

1. Show that a prime $p$ has the form $x^2 + xy + y^2$ with integers $x, y$ exactly when $p = 3$ or $p \equiv 1 \pmod 3$.
2. Show that the same primes have the form $x^2 + 3y^2$. One of the three associates $\alpha$, $\omega\alpha$, $\omega^2\alpha$ is in $\mathbb{Z}[\sqrt{-3}]$.
:::

::: exercise exr:cyfd-infinitely-many {level=3}
Prove @thm:cyfd-infinite. You can use Kummer's criterion and two theorems, all without proof.

- *Von Staudt and Clausen.* For even $n \geq 2$ the denominator of $B_n$ is the product of the primes $p$ with $p - 1 \mid n$.
- *Kummer's congruences.* Let $p \geq 5$ be a prime, and let $m, n \geq 2$ be even with $m \equiv n \not\equiv 0 \pmod{p - 1}$. Then $p$ does not divide the denominators of $\frac{B_m}{m}$ and $\frac{B_n}{n}$, and $\frac{B_m}{m} \equiv \frac{B_n}{n} \pmod p$.

1. Use N5, @eq:gz-zeta-even to show that $\left\lvert \frac{B_n}{n} \right\rvert$ goes to infinity for even $n \to \infty$.
2. Let $p_1, \dots, p_s$ be irregular primes. Choose a multiple $n$ of $2(p_1 - 1) \cdots (p_s - 1)$ with $\left\lvert \frac{B_n}{n} \right\rvert > 1$, and find an irregular prime that is not in the list.
:::

::: exercise exr:cyfd-class-number-one {level=4 source=masleymontgomery1976}
Masley and Montgomery proved that for $n \not\equiv 2 \pmod 4$ the ring $\mathbb{Z}[\zeta_n]$ has unique factorization exactly for $n = 1$ and these $29$ values:
$$ \begin{gathered} 3, 4, 5, 7, 8, 9, 11, 12, 13, 15, 16, 17, 19, 20, 21, 24, 25, 27, 28, 32, \\ 33, 35, 36, 40, 44, 45, 48, 60, 84 . \end{gathered} $$

1. Let $23 \mid n$ and $3 \nmid \varphi(n)$. Show with the method of @prop:cyfd-twenty-three that $\mathbb{Z}[\zeta_n]$ has no unique factorization.
2. Show that $\mathbb{Z}[\zeta_{47}]$ has no unique factorization. Use $\mathbb{Q}(\sqrt{-47})$ and the number $\frac{9 + \sqrt{-47}}{2}$.
3. Why does the method say nothing about $\mathbb{Z}[\zeta_{31}]$?
4. Read the article [@masleymontgomery1976], and find out which estimates leave only finitely many $n$.
:::

::: exercise exr:cyfd-compute-irregular {level=2 compute=true}
Compute all irregular primes below $1000$ with the indices $k$. How many are there, and which of them have more than one index? Compare the shares of the primes with $0$, $1$, $2$ and $3$ indices with the Poisson distribution of mean $\frac12$.
:::

::: exercise exr:cyfd-lean {level=2 lean=true}
Prove in Lean that $x^3 + y^3 = z^3$ has no solution in integers with $3 \nmid xyz$. Work in `ZMod 9`, where `decide` can check the cube of each class.

```lean
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

theorem first_case_three (x y z : ℤ) (h : ¬ (3 : ℤ) ∣ x * y * z) :
    x ^ 3 + y ^ 3 ≠ z ^ 3 := by
  sorry
```
:::
