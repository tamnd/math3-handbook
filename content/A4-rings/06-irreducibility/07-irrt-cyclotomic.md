---
title: Cyclotomic polynomials in T1
---

## Cyclotomic polynomials in T1 {#sec:irrt-cyclotomic-link link=T1}

This section links the chapter to the number theory volume, and the rest of the book does not depend on it. T1, Chapter 10 defines the [[cyclotomic-polynomial|cyclotomic polynomial]] $\Phi_n$ as the product of $x - \zeta$ over the primitive $n$th roots of unity $\zeta$ (@def:cheb-cyclotomic). It shows that $x^n - 1 = \prod_{d \mid n} \Phi_d$, and that $\Phi_n$ has integer coefficients. Then it uses the prime divisors of the values $\Phi_n(a)$ to prove that there are infinitely many primes $p \equiv 1 \pmod n$ (@thm:cheb-primes-one-mod-n). T1 never asks whether $\Phi_n$ is irreducible, and it does not need to.

This chapter proves irreducibility for $n = p$, by Eisenstein's criterion after the shift $x \mapsto x + 1$ (@prop:irrt-cyclotomic-prime). The same shift works for $n = p^k$, since $\Phi_{p^k}(x) = \Phi_p(x^{p^{k-1}})$ (@exr:irrt-phi9). For general $n$ the polynomial $\Phi_n$ is still irreducible over $\mathbb{Q}$, and the proof needs other tools. Eisenstein's criterion cannot do it when $n$ has two different odd prime factors. Then $\Phi_n$ is not a constant times $(x - a)^{\varphi(n)}$ modulo any prime, which a polynomial that becomes an Eisenstein polynomial after a shift must be (@sec:irrt-eisenstein). A5 proves the irreducibility of every $\Phi_n$.

The reduction modulo a prime gives a clean view of the T1 argument. Let $q$ be a prime that does not divide $n$, and let $e$ be the [[multiplicative-order|order]] of $q$ modulo $n$, the least $e \geq 1$ with $q^e \equiv 1 \pmod n$.

::: proposition prop:irrt-cyclotomic-mod-q (Cyclotomic polynomials modulo q)
Let $q$ be a prime with $q \nmid n$, and let $e$ be the order of $q$ modulo $n$. Then every irreducible factor of $\Phi_n$ modulo $q$ has degree $e$.
:::

::: proof
First, $x^n - 1$ has no square factor in $\mathbb{F}_q[x]$. Its derivative is $n x^{n-1}$ with $n \neq 0$ in $\mathbb{F}_q$, and only powers of $x$ divide it, while $x$ does not divide $x^n - 1$. So @lem:irrt-squarefree applies.

Let $g$ be a monic irreducible factor of $\Phi_n$ modulo $q$, of degree $d$, and let $\alpha$ be the class of $x$ in the field $K = \mathbb{F}_q[x]/(g)$. Then $\alpha^n = 1$. Suppose $\alpha^m = 1$ for a divisor $m < n$ of $n$. Then $g$ divides $x^m - 1$, which is the product of the $\Phi_c$ with $c \mid m$. So $g$ divides $\Phi_n$ and some $\Phi_c$ with $c \neq n$, and $g^2$ divides $x^n - 1$, which is impossible. So $\alpha$ has order exactly $n$ in the group $K^\times$ of $q^d - 1$ elements, and $n \mid q^d - 1$ by Lagrange. So $e \mid d$.

Conversely, $q^e \equiv 1 \pmod n$ and $\alpha^n = 1$ give $\alpha^{q^e} = \alpha$. So $g$ divides $x^{q^e} - x$, and $d \mid e$ by @prop:irrt-frobenius-product. So $d = e$.
:::

The tests of the package check the proposition for all $n \leq 30$ and primes $q < 50$ where the search is fast. For example, $\Phi_5 = x^4 + x^3 + x^2 + x + 1$ is irreducible modulo 2, since 2 has order 4 modulo 5. It is a product of two quadratics modulo 19, since $19 \equiv -1$ has order 2, and of four linear factors modulo 11, since $11 \equiv 1$.

Now the second half of T1's main step (@prop:cheb-cyclotomic-divisors) has a short proof. If $q \mid \Phi_n(a)$ and $q \nmid n$, then $\Phi_n$ has the root $a$ modulo $q$, so it has a factor of degree 1, and $e = 1$. That is, $q \equiv 1 \pmod n$. The proposition also explains @sec:irrt-x4-plus-1, since $x^4 + 1 = \Phi_8$. Every odd $q$ has $q^2 \equiv 1 \pmod 8$, so $e$ is 1 or 2, and $\Phi_8$ is never irreducible modulo $q$. The case $e = 1$ is $q \equiv 1 \pmod 8$, which matches @prop:irrt-x4-plus-1-roots. In general $\Phi_n$ is irreducible modulo $q$ exactly when $e = \varphi(n)$, that is, when $q$ is a primitive root modulo $n$. This can happen only when the group of units modulo $n$ is cyclic.

T1 also records that the coefficients of $\Phi_n$ are $0$ and $\pm 1$ for $n < 105$, and that $\Phi_{105}$ has the coefficient $-2$. @fig:irrt-cyclotomic-coeffs shows this. The tests of this chapter compute $\Phi_n$ again with the package `zpoly`, by exact division of $x^n - 1$ by the $\Phi_d$ with $d \mid n$, $d < n$, and they confirm both facts.

::: figure fig:irrt-cyclotomic-coeffs {fig=a4-irrt-cyclotomic-coeffs width=0.95}
The coefficients of cyclotomic polynomials. Left: the largest absolute value of a coefficient of $\Phi_n$ for $n = 1, \dots, 105$. It is 1 for every $n < 105$ and 2 for $n = 105 = 3 \cdot 5 \cdot 7$. Right: the 49 coefficients of $\Phi_{105}$, of degree 48, as columns. The two coefficients $-2$ sit at $x^7$ and $x^{41}$.
:::
