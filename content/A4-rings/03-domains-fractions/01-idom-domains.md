---
title: Integral domains
---

In $\mathbb{Z}$, if $3a = 3b$ then $a = b$: we may cancel the factor $3$. In $\mathbb{Z}/6$ we may not, since $3 \cdot 1 = 3 \cdot 3 = 3 \cdot 5 = 3$. The reason is the zero divisor: $3 \cdot 2 = 0$ in $\mathbb{Z}/6$. This section names the rings where cancellation works.

## Domains

::: definition def:idom-domain (Integral domain)
An **integral domain** is a commutative ring $R$ with $1 \neq 0$ that has no zero divisors. So for all $a$ and $b$ in $R$, if $ab = 0$ then $a = 0$ or $b = 0$.
:::

::: lean def:idom-domain
:::

We often say domain for short, as Chapter 2 did. The condition $1 \neq 0$ rules out the zero ring, in the same way as the number $1$ is not a prime. Equivalently, by @thm:rquo-prime-maximal, a commutative ring $R$ is a domain exactly when its ideal $(0)$ is a [[prime-ideal|prime ideal]].

::: example ex:idom-domains (Domains and rings that are not domains)
1. The ring $\mathbb{Z}$ is a domain: a product of two nonzero integers is nonzero.
2. Every field $F$ is a domain. If $ab = 0$ and $a \neq 0$, then $b = a^{-1}ab = a^{-1}0 = 0$.
3. A subring of a domain is a domain. A zero divisor of the subring would be a zero divisor of the larger ring. So every subring of a field is a domain, for example $\mathbb{Z}[i]$ in $\mathbb{C}$ and $\mathbb{Z}[\sqrt 2]$ in $\mathbb{R}$.
4. The ring $\mathbb{Z}/6$ is not a domain, since $2 \cdot 3 = 0$. The ring $\mathbb{Z} \times \mathbb{Z}$ is not a domain, since $(1, 0)(0, 1) = (0, 0)$.
5. The ring $C[0, 1]$ of continuous functions is not a domain. Let $f$ be $0$ on $[0, \tfrac12]$ and $g$ be $0$ on $[\tfrac12, 1]$, with $f(1) = g(0) = 1$, both piecewise linear. Then $fg = 0$.
6. The matrix ring $M_2(\mathbb{R})$ is not a domain. It is not commutative, and it has zero divisors such as $E_{12}E_{12} = 0$.
:::

The polynomial rings give a large family of domains. Let $R$ be a domain, and let $f = a_m x^m + \dots + a_0$ and $g = b_n x^n + \dots + b_0$ be nonzero polynomials in $R[x]$ with $a_m \neq 0$ and $b_n \neq 0$. The term of highest degree of $fg$ is $a_m b_n x^{m + n}$, and $a_m b_n \neq 0$. So $fg \neq 0$, and
$$ \deg(fg) = \deg f + \deg g . $$
So $R[x]$ is a domain when $R$ is a domain. In particular, $\mathbb{Z}[x]$ and $F[x]$ for a field $F$ are domains. Over a ring with zero divisors the degree rule fails: in $(\mathbb{Z}/4)[x]$, $(2x + 1)^2 = 4x^2 + 4x + 1 = 1$.

## Cancellation

::: proposition prop:idom-cancellation (Cancellation)
Let $R$ be a commutative ring with $1 \neq 0$. Then $R$ is a domain exactly when cancellation holds in $R$: for all $a$, $b$ and $c$ in $R$ with $c \neq 0$, if $ac = bc$ then $a = b$.
:::

::: proof
Let $R$ be a domain, and let $ac = bc$ with $c \neq 0$. Then $(a - b)c = 0$, so $a - b = 0$, and $a = b$. Conversely, let cancellation hold, and let $ab = 0$ with $a \neq 0$. Then $ba = 0 \cdot a$, and cancellation of $a$ gives $b = 0$.
:::

::: lean prop:idom-cancellation
:::

In other words, $R$ is a domain exactly when the map $x \mapsto cx$ from $R$ to $R$ is one to one for each $c \neq 0$. @fig:idom-cancellation shows this map for $c = 3$ in $\mathbb{Z}/6$ and in $\mathbb{Z}/7$.

::: figure fig:idom-cancellation {fig=a4-idom-cancellation width=0.85}
The map $x \mapsto 3x$, from the upper row to the lower row. Left: in $\mathbb{Z}/6$ the map is three to one. The arrows from $1$, $3$ and $5$ all end at $3$, so the factor $3$ cannot be cancelled, and four elements below get no arrow. Right: in $\mathbb{Z}/7$ the map is a permutation.
:::

::: proposition prop:idom-zn-domain (When Z/n is a domain)
Let $n \geq 2$. The ring $\mathbb{Z}/n$ is a domain exactly when $n$ is prime.
:::

::: proof
If $n = ab$ with $1 < a, b < n$, then $a \neq 0$ and $b \neq 0$ in $\mathbb{Z}/n$, but $ab = 0$. So $\mathbb{Z}/n$ is not a domain. Let $n = p$ be prime, and let $ab = 0$ in $\mathbb{Z}/p$. Then $p$ divides the integer $ab$, so $p$ divides $a$ or $b$ by Euclid's lemma (@thm:euclid-lemma). So $a = 0$ or $b = 0$ in $\mathbb{Z}/p$.
:::

::: lean prop:idom-zn-domain
:::

Chapter 2 proved more: $\mathbb{Z}/p$ is a field (@cor:rquo-zn-field). The next theorem explains why this must be so. A finite domain has no room for elements without an inverse.

::: theorem thm:idom-finite-domain-field (A finite domain is a field)
Every finite integral domain is a field.
:::

::: proof
Let $R$ be a finite domain, and let $a \neq 0$ in $R$. The map $x \mapsto ax$ from $R$ to $R$ is one to one by @prop:idom-cancellation. A one to one map from a finite set to itself is onto. So there is an $x$ with $ax = 1$, and $xa = 1$ too, since $R$ is commutative. So every nonzero element is a unit, and $R$ is a field.
:::

::: lean thm:idom-finite-domain-field
:::

This is @exr:rng-finite-domain of Chapter 1. The proof does not find the inverse: it shows only that the inverse exists. In $\mathbb{Z}/7$ the map $x \mapsto 3x$ of @fig:idom-cancellation hits $1$ at $x = 5$, so $3^{-1} = 5$. The word "finite" is needed: $\mathbb{Z}$ and $F[x]$ are infinite domains that are not fields.

::: example ex:idom-finite-domains (Finite domains)
1. Every finite subring of a field is a field. For example, the set $\{0, 1, \alpha, 1 + \alpha\}$ with $\alpha^2 = \alpha + 1$ in a field where $1 + 1 = 0$ is closed under sums and products, so it is a field with four elements, the field $\mathbb{F}_4$ of @ex:rquo-f4.
2. Let $P$ be a prime ideal of a finite commutative ring $R$. Then $R/P$ is a finite domain by @thm:rquo-prime-maximal, so it is a field, and $P$ is maximal. So in a finite commutative ring, the prime ideals and the maximal ideals are the same.
3. The ring $\mathbb{Z}[i]/(3)$ has $9$ elements. Chapter 2 identified it with the field $\mathbb{F}_9$ (@ex:rquo-f9). @thm:idom-finite-domain-field gives a second proof that it is a field, once we know that it has no zero divisors.
:::

## Roots of polynomials

In a domain, a polynomial has no more roots than its degree. In other rings it can have more: in $\mathbb{Z}/8$, the polynomial $x^2 - 1$ has the four roots $1, 3, 5, 7$, since $3^2 = 9$, $5^2 = 25$ and $7^2 = 49$ are all $1$ modulo $8$.

::: proposition prop:idom-roots (Roots in a domain)
Let $R$ be a domain, and let $f \in R[x]$ be a nonzero polynomial of degree $n$. Then $f$ has at most $n$ roots in $R$.
:::

::: proof
First, for each $r$ in $R$ there is a $q$ in $R[x]$ with $f(x) = (x - r)q(x) + f(r)$. Indeed $f(x) - f(r)$ is a sum of terms $a_k(x^k - r^k)$, and $x^k - r^k = (x - r)(x^{k-1} + x^{k-2}r + \dots + r^{k-1})$. We prove the claim by induction on $n$. For $n = 0$, $f$ is a nonzero constant, with no root. Let $n \geq 1$, and let $r$ be a root. Then $f = (x - r)q$, and $\deg q = n - 1$ by the degree rule. If $s \neq r$ is another root, then $(s - r)q(s) = 0$ with $s - r \neq 0$, so $q(s) = 0$. By induction $q$ has at most $n - 1$ roots, so $f$ has at most $n$.
:::

::: lean prop:idom-roots
:::

@sec:idom-frobenius uses this to find the elements that the Frobenius map fixes.

::: check chk:idom-domains
1. Which of these rings are domains: $\mathbb{Z}/9$, $\mathbb{Z}/11$, $\mathbb{Z}[x]/(x^2)$ and $\mathbb{Q} \times \mathbb{Q}$?
2. Find $a$, $b$ and $c \neq 0$ in $\mathbb{Z}/12$ with $ac = bc$ and $a \neq b$.
3. Use the map $x \mapsto 4x$ to find the inverse of $4$ in $\mathbb{Z}/11$.
4. Find the roots of $x^2 + x$ in $\mathbb{Z}/6$. Why does this not contradict @prop:idom-roots?
:::
