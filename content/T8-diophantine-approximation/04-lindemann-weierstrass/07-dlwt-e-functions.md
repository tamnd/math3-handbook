---
title: Functions like the exponential
---

What did the proof use of the exponential function? In $\sum z^n/n!$ the factorials are the denominators, and the numerators are integers that do not grow. Also, the derivative of $e^z$ gives no new function. In 1929 Siegel described a large class of functions with these properties [@siegel1929]. For a number field $K$ and $a \in K$ let $\operatorname{house}(a)$ be the largest absolute value of a conjugate of $a$ (@def:nfld-house).

::: definition def:dlwt-e-function ($E$-function)
Let $K$ be a number field and $a_n \in K$ for $n \geq 0$. The series $f(z) = \sum_{n \geq 0}a_n\frac{z^n}{n!}$ is an **E-function** if the following conditions hold.

1. $f$ satisfies a linear differential equation $q_mf^{(m)} + \dots + q_1f' + q_0f = 0$ with polynomials $q_j$ over $\overline{\mathbb{Q}}$ that are not all zero.
2. For each $\varepsilon > 0$ we have $\operatorname{house}(a_n) \leq n^{\varepsilon n}$ for all large $n$.
3. For each $\varepsilon > 0$ and all large $n$ there is an integer $d$ with $1 \leq d \leq n^{\varepsilon n}$ such that $da_0, \dots, da_n$ are algebraic integers.
:::

Condition 2 with $\varepsilon = \frac12$ shows that the series converges for all $z \in \mathbb{C}$. Each bound $C^n$ is allowed in conditions 2 and 3, because $C \leq n^\varepsilon$ for large $n$.

::: example ex:dlwt-bessel (The exponential function and a Bessel function)
For algebraic $\alpha$ the function $e^{\alpha z}$ is an $E$-function: $a_n = \alpha^n$, and $d = l^n$ is a common denominator if $l\alpha$ is an algebraic integer. The Bessel function
$$ J_0(z) = \sum_{k=0}^\infty\frac{(-1)^k}{(k!)^2}\Bigl(\frac z2\Bigr)^{2k} = \sum_{k=0}^\infty(-1)^k\,4^{-k}\binom{2k}{k}\,\frac{z^{2k}}{(2k)!} $$
is an $E$-function. The numbers $4^{-k}\binom{2k}{k}$ lie between $0$ and $1$, and $4^k$ is a common denominator up to the index $2k$. The equation is $zJ_0'' + J_0' + zJ_0 = 0$. The series $\sum_{n \geq 1}z^n/n = \sum_{n \geq 1}(n-1)!\,z^n/n!$ is not an $E$-function, because its $a_n$ grow too fast.
:::

::: theorem thm:dlwt-siegel-shidlovskii (Siegel and Shidlovskii, stated) {lean="none: far from Mathlib; T22 proves the theorem"}
Let $f_1, \dots, f_n$ be $E$-functions with $f_i' = \sum_{j=1}^nq_{ij}f_j$ for $1 \leq i \leq n$, where the $q_{ij}$ are rational functions over $\overline{\mathbb{Q}}$. Suppose that $f_1, \dots, f_n$ are algebraically independent over the field $\mathbb{C}(z)$ of rational functions. Let $\alpha \neq 0$ be an algebraic number that is not a pole of any $q_{ij}$. Then the numbers $f_1(\alpha), \dots, f_n(\alpha)$ are algebraically independent over $\mathbb{Q}$.
:::

This is the **Siegel-Shidlovskii theorem**. Proofs are in [@shidlovskii1989] and in [@baker1975b, Chapter 11], and T22 gives one. So a question on numbers becomes a question on functions, and that is often easier.

Take algebraic numbers $\alpha_i$ that are linearly independent over $\mathbb{Q}$. Then the functions $e^{\alpha_1z}, \dots, e^{\alpha_nz}$ are algebraically independent over $\mathbb{C}(z)$, and the theorem at the point $1$ gives @thm:dlwt-independence again. For $f_1 = J_0$ and $f_2 = J_0'$ the system is $f_1' = f_2$ and $f_2' = -f_1 - f_2/z$, with a pole at $0$ only. Siegel proved that these two functions are algebraically independent. So $J_0(1) = 0.76519\ldots$ is transcendental, and all zeros of $J_0$ are transcendental.

## Where the method stops

The number $e^\pi$ is the value of $e^z$ at the point $\pi$, which is not algebraic. It is also the value of $e^{\pi z}$ at the point $1$, but the coefficients $\pi^n$ of this function lie in no number field. For $2^{\sqrt2}$, the value of $e^{z\log2}$ at $\sqrt2$, we have the same choice between a bad point and bad coefficients. In both cases the numbers $F_i(\alpha_k)$ are not algebraic, and the lower bound in step 3 of the plan of @sec:dlwt-opening fails for them.

Chapter 5 uses another fact: the two functions $2^z$ and $2^{\sqrt2z}$ would have algebraic values at all points $a + b\sqrt2$ with integers $a$ and $b$, if $2^{\sqrt2}$ were algebraic. This needs an auxiliary function that nobody can write down.

::: check chk:dlwt-e-functions
1. Show that $\cos z$ is an $E$-function.
2. Compute $a_4$ for $J_0$.
3. Why does the theorem exclude $\alpha = 0$?
:::
