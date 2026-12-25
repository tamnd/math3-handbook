---
title: Exercises
---

::: exercise exr:ffc-log-f8 {level=1}
Let $g^3 = g + 1$ in $\mathbb{F}_8$. Write the logarithm of each nonzero element in a table. Use it to find $(g^2 + 1)(g^2 + g)$ and the inverse of $g + 1$.
:::

::: exercise exr:ffc-cosets-nine {level=1}
Find the cyclotomic cosets of 2 modulo 9 and the factorization of $x^9 - 1$ over $\mathbb{F}_2$. In which least field does $x^9 - 1$ split into linear factors?
:::

::: exercise exr:ffc-trace-f4 {level=1}
Find the trace over $\mathbb{F}_2$ of each element of $\mathbb{F}_4$, and of each element of $\mathbb{F}_8$ in the notation of @exr:ffc-log-f8.
:::

::: exercise exr:ffc-primitive-three {level=1}
Find all primitive polynomials of degree 2 over $\mathbb{F}_3$ with @alg:ffc-primitive-test.
:::

::: exercise exr:ffc-primitive-mersenne {level=2}
Let $2^m - 1$ be prime. Prove that every irreducible polynomial of degree $m$ over $\mathbb{F}_2$ is primitive. Show by the two counts for $m = 11$ that it is not enough that $m$ is prime.
:::

::: exercise exr:ffc-coset-count {level=2}
Let $\gcd(n, q) = 1$. Prove that the number of cyclotomic cosets of $q$ modulo $n$ is the sum of $\varphi(d)/e_d$ over all $d$ that divide $n$. Here $e_d$ is the order of $q$ modulo $d$. How many irreducible factors has $x^{63} - 1$ over $\mathbb{F}_2$?
:::

::: exercise exr:ffc-trace-kernel {level=2}
Let $\operatorname{Tr}$ be the trace from $\mathbb{F}_{q^m}$ to $\mathbb{F}_q$. Prove that $\operatorname{Tr}(a) = 0$ exactly when $a = b^q - b$ for some $b \in \mathbb{F}_{q^m}$. Deduce that $x^2 + x + c$ has a root in $\mathbb{F}_{2^m}$ exactly when $c$ has trace 0 over $\mathbb{F}_2$.
:::

::: exercise exr:ffc-reciprocal {level=2}
Let $f$ be monic of degree $m \ge 1$ over $\mathbb{F}_q$ with $f(0) \ne 0$. Prove that $f^{*} = x^m f(1/x)/f(0)$ is primitive exactly when $f$ is. Which recurrence has the sequence $u$ of @eq:ffc-recurrence when it is read backward? Prove that for $m \ge 3$ the number of primitive polynomials of degree $m$ over $\mathbb{F}_2$ is even.
:::

::: exercise exr:ffc-fourier-product {level=2}
Let $U$ and $V$ be the transforms of $u$ and $v$ in $F^n$. Prove that the word with the letters $u_i v_i$ has the transform with the entries $\frac{1}{n} \sum_{k=0}^{n-1} U_k V_{j-k}$. What is the transform of $V$?
:::

::: exercise exr:ffc-m-sequence {level=2}
Let $f$ be primitive of degree $m$ over $\mathbb{F}_2$, and let the sequence $u$ satisfy @eq:ffc-recurrence and not be 0. Prove that in one period of length $2^m - 1$ the letter 1 occurs $2^{m-1}$ times.
:::

::: exercise exr:ffc-repeated-roots {level=3}
Let $q$ be a power of the prime $p$, and let $n = p^a n'$ where $p$ does not divide $n'$. Find the factorization of $x^n - 1$ over $\mathbb{F}_q$ and the number of its monic divisors. Apply the result to $n = 14$ and $q = 2$.
:::

::: exercise exr:ffc-dual-power-basis {level=3}
Let $\alpha \in \mathbb{F}_{q^m}$ have the minimal polynomial $f$ of degree $m$ over $\mathbb{F}_q$, and let $f(x)/(x - \alpha) = b_0 + b_1 x + \dots + b_{m-1} x^{m-1}$. Prove that the trace dual basis of $1, \alpha, \dots, \alpha^{m-1}$ consists of the elements $b_i/f'(\alpha)$. Check this for $\mathbb{F}_4$.
:::

::: exercise exr:ffc-idempotents {level=3}
Let $n$ be odd. Prove that the number of words $v \in \mathbb{F}_2^n$ with $v * v = v$ is $2^s$, where $s$ is the number of cyclotomic cosets of 2 modulo $n$. Find these words for $n = 7$.
:::

::: exercise exr:ffc-zech-large {level=4 source=lidl1997}
Let $g$ generate $\mathbb{F}_q^\times$ for $q = 2^m$, and let $i \ne 0$ modulo $q - 1$.

1. Prove that $Z(Z(i)) = i$, $Z(2i) = 2Z(i)$ and $Z(-i) = Z(i) - i$.
2. Let $q = 32$ and $g^5 = g^2 + 1$. Show that $Z(1) = 18$, and that this one value determines the whole table. Find $Z(3)$.
3. The three rules join the residues $i \ne 0$ into classes, and one value for each class is enough. Count the classes by program for $q = 64$, $256$ and $2^{11}$.
:::

::: exercise exr:ffc-degree-eight {level=2 compute=true}
List the 30 irreducible polynomials of degree 8 over $\mathbb{F}_2$ with the order of $x$ modulo each. Which orders occur, and how often?
:::

::: exercise exr:ffc-lean-pow-card {level=2 lean=true}
In Lean 4 with Mathlib, prove that every element $a$ of a finite field with $q$ elements satisfies $a^q = a$. Use `FiniteField.pow_card`. Then prove it again from `FiniteField.pow_card_sub_one_eq_one`, with a separate case for $a = 0$.
:::
