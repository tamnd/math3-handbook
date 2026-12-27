---
title: Polynomial congruences and Lagrange's theorem
---

Over the real numbers, a polynomial of degree $d$ has at most $d$ roots. Modulo a prime the same bound holds, and this simple fact has strong consequences. Modulo a composite number it fails.

::: definition def:zn-polynomial-congruence (Polynomial congruence)
Let $n \geq 2$ and let $f(x) = c_d x^d + \dots + c_1 x + c_0$ have integer coefficients. A **polynomial congruence** is a congruence $f(x) \equiv 0 \pmod n$. Its roots modulo $n$ are the classes $x$ of $\mathbb{Z}/n\mathbb{Z}$ with $f(x) = 0$. The degree of $f$ modulo $n$ is the largest $k$ with $n \nmid c_k$.
:::

::: lean def:zn-polynomial-congruence
:::

The degree modulo $n$ can be smaller than the degree: $6x^2 + x + 1$ has degree 1 modulo 3 and modulo 2. If $f(a) \equiv 0$ and $a \equiv a'$, then $f(a') \equiv 0$ by @prop:pc-congruence-arithmetic, so roots are classes, and we count them in $\mathbb{Z}/n\mathbb{Z}$.

## At most d roots modulo a prime

::: theorem thm:zn-lagrange (Lagrange's theorem on polynomial congruences)
Let $p$ be a prime and let $f$ have integer coefficients and degree $d \geq 0$ modulo $p$. Then $f(x) \equiv 0 \pmod p$ has at most $d$ roots modulo $p$.
:::

::: proof
Drop the terms whose coefficients are multiples of $p$. This changes no value of $f$ modulo $p$, so we may take $p \nmid c_d$. We use induction on $d$. For $d = 0$, $f = c_0$ with $p \nmid c_0$ has no root. Let $d \geq 1$, and let $a$ be a root; if there is none, we are done. Long division by $x - a$ gives
$$ f(x) = (x - a) g(x) + f(a) , $$
where $g$ has integer coefficients and the leading coefficient $c_d$, so $g$ has degree $d - 1$ modulo $p$. Let $b$ be any root. Then $(b - a) g(b) \equiv f(b) - f(a) \equiv 0 \pmod p$. There are no zero divisors modulo $p$, so $b \equiv a$ or $g(b) \equiv 0$. By induction $g$ has at most $d - 1$ roots, and so $f$ has at most $d$.
:::

::: lean thm:zn-lagrange
:::

This is **Lagrange's theorem on polynomial congruences**. The proof used one fact about $p$: a product of two nonzero classes is not 0. That fails for composite $n$, and so does the theorem. Modulo 8 the congruence $x^2 \equiv 1$ has four roots, 1, 3, 5 and 7, since $(x - 1)(x + 1)$ is a product of two even numbers, one of them a multiple of 4. @fig:zn-squares-mod-8 compares this with $p = 7$.

::: figure fig:zn-squares-mod-8 {fig=t1-zn-squares-mod-8 width=0.9}
The squares $x^2$ for all classes $x$. (a) Modulo 7, only 1 and 6 square to 1 (blue), as @thm:zn-lagrange allows for degree 2. (b) Modulo 8, the four classes 1, 3, 5 and 7 square to 1.
:::

Fermat's theorem says that each of the $p - 1$ classes $1, \dots, p - 1$ is a root of $x^{p-1} - 1$. Lagrange's theorem then gives the factorization of this polynomial modulo $p$.

::: proposition prop:zn-fermat-factor (Factoring $x^{p-1} - 1$)
Let $p$ be a prime. Each coefficient of the polynomial
$$ h(x) = x^{p-1} - 1 - (x - 1)(x - 2) \cdots (x - (p - 1)) $$
is a multiple of $p$.
:::

::: proof
The terms $x^{p-1}$ cancel, so $h$ has degree at most $p - 2$. Each $k$ with $1 \leq k \leq p - 1$ is a root of $h$ modulo $p$, since $k^{p-1} \equiv 1$ (@thm:fermat-little) and the product has the factor $k - k = 0$. If some coefficient of $h$ were not a multiple of $p$, then $h$ would have a degree at most $p - 2$ modulo $p$ and $p - 1$ roots, against @thm:zn-lagrange.
:::

## Wilson's theorem

Compare the constant terms in @prop:zn-fermat-factor: $-1 \equiv (-1)^{p-1} (p - 1)! \pmod p$. For odd $p$, $(-1)^{p-1} = 1$, and for $p = 2$ both sides are odd. This gives **Wilson's theorem**, together with its converse.

::: theorem thm:zn-wilson (Wilson's theorem)
An integer $n \geq 2$ is prime if and only if $(n - 1)! \equiv -1 \pmod n$.
:::

::: proof
For a prime $n$ the theorem follows from @prop:zn-fermat-factor, as above. Here is a second proof, which @fig:zn-wilson-pairs shows for $p = 13$. Pair each unit modulo $p$ with its inverse. A unit is its own inverse when $a^2 \equiv 1$, that is, when $p \mid (a - 1)(a + 1)$, so only for $a \equiv 1$ and $a \equiv -1$. The other units fall into pairs with product 1. So the product of all units $1, \dots, p - 1$ is $1 \cdot (-1) = -1$.

For the converse, let $n$ be composite, $n = ab$ with $1 < a < n$. Then $a \leq n - 1$, so $a$ divides $(n - 1)!$. If $(n - 1)! \equiv -1 \pmod n$, then $a$ would also divide $(n - 1)! + 1$, and so $a \mid 1$. This is false, so $(n - 1)! \not\equiv -1$.
:::

::: lean thm:zn-wilson
:::

::: figure fig:zn-wilson-pairs {fig=t1-zn-wilson-pairs width=0.45}
The units modulo 13 on a clock, each pair of inverses joined by a chord: $2 \cdot 7$, $3 \cdot 9$, $4 \cdot 10$, $5 \cdot 8$ and $6 \cdot 11$ are $1$ modulo 13. Only 1 and 12 (orange rings) are their own inverses. So $12! \equiv 1 \cdot 12 \equiv -1 \pmod{13}$.
:::

Wilson's theorem is a test for primes, but a slow one. Computing $(n - 1)!$ modulo $n$ takes $n - 2$ multiplications, far more than trial division needs. Chapter 11 gives tests that need about a thousand multiplications for each trial on an integer with a hundred digits.

::: example ex:zn-wilson-composite (The converse for $n = 9$)
$8! = 40320 = 4480 \cdot 9$, so $8! \equiv 0 \pmod 9$, not $-1$. In fact $(n - 1)! \equiv 0 \pmod n$ for every composite $n$ other than 4, and $3! = 6 \equiv 2 \pmod 4$.
:::

::: check chk:zn-lagrange
1. How many roots has $x^2 + x \equiv 0$ modulo 7, and modulo 6?
2. Find $16! \bmod 17$ and $15! \bmod 17$.
3. Why does $x^3 \equiv x \pmod 6$ hold for all six classes, although the degree is 3?
:::
