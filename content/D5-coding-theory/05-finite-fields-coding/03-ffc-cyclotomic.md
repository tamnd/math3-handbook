---
title: Cyclotomic cosets and the factors of x^n - 1
---

In Chapter 6 a code that is closed under rotation belongs to a divisor of $x^n - 1$ over $\mathbb{F}_q$. So we need the irreducible factors and their roots.

In this section $n \ge 1$ and $\gcd(n, q) = 1$. Otherwise the roots are not distinct: if $q$ is a power of $p$ and $n = p n'$, then $x^n - 1 = (x^{n'} - 1)^p$. @exr:ffc-repeated-roots treats this case.

## Cosets

::: definition def:ffc-cyclotomic-coset (Cyclotomic coset)
Let $\gcd(n, q) = 1$. The **cyclotomic coset** of $q$ modulo $n$ that contains $s$ is the set
$$ K_s = \{ s, qs, q^2 s, \dots \} \subseteq \mathbb{Z}/n\mathbb{Z} . $$
:::

::: lean def:ffc-cyclotomic-coset
:::

Many books write $C_s$, but in this volume $C$ is a code. Multiplication by $q$ is a permutation of $\mathbb{Z}/n\mathbb{Z}$, and the cosets are its cycles. So they partition $\mathbb{Z}/n\mathbb{Z}$. They are not the cosets of a subgroup.

::: algorithm alg:ffc-cosets (Cyclotomic cosets)
1. input: $q$ and $n$ with $\gcd(n, q) = 1$
2. for $s = 0, \dots, n - 1$, if $s$ is not marked:
3. | $i \leftarrow s$, $K \leftarrow$ the empty list
4. | while $i$ is not marked: mark $i$, append $i$ to $K$, $i \leftarrow q i \bmod n$
5. | output $K$
:::

::: lean alg:ffc-cosets
:::

::: example ex:ffc-cosets (Cosets of 2 modulo 15 and 23)
Modulo 15 there are five cosets of 2, and modulo 23 there are three, $\{0\}$, $K_1$ and $K_5$ (@fig:ffc-cosets).
:::

::: figure fig:ffc-cosets {fig=d5-ffc-cosets width=1}
The residues modulo 15 (left) and modulo 23 (right) on a circle. Each closed path follows the multiplication by 2, so it is one cyclotomic coset.
:::

## The roots of $x^n - 1$

The order of $q$ modulo $n$ is the least $m \ge 1$ with $q^m \equiv 1 \pmod n$. For $n = 1$ it is 1.

::: proposition prop:ffc-xn-splits (Where the polynomial splits) {lean="none: needs an element of order n in the extension field and the subfields of a finite field for the order of q modulo n; the proof is long"}
Let $\gcd(n, q) = 1$, and let $m$ be the order of $q$ modulo $n$. For $k \ge 1$, $x^n - 1$ is a product of linear factors over $\mathbb{F}_{q^k}$ exactly when $m$ divides $k$. In that case $\mathbb{F}_{q^k}$ has an element $\alpha$ of order $n$, and
$$ x^n - 1 = \prod_{i=0}^{n-1} (x - \alpha^i) . $$ {#eq:ffc-xn-linear}
:::

::: proof
The order $m$ divides $k$ exactly when $n$ divides $q^k - 1$. In that case let $g$ be a generator of $\mathbb{F}_{q^k}^\times$. Then $\alpha = g^{(q^k - 1)/n}$ has order $n$. The $n$ powers of $\alpha$ are distinct roots of $x^n - 1$, so @thm:pring-roots gives the product.

Conversely, let $x^n - 1$ split over $\mathbb{F}_{q^k}$. Its derivative $n x^{n-1}$ has only the root 0, or no root for $n = 1$, because $n \ne 0$ in the field. So the roots of $x^n - 1$ are simple (@thm:sepn-multiple-root), and there are $n$ of them. They form a subgroup of $\mathbb{F}_{q^k}^\times$, so $n$ divides $q^k - 1$.
:::

## One factor for each coset

Fix an element $\alpha$ of order $n$ in $\mathbb{F}_{q^m}$, and let $M_s$ be the minimal polynomial of $\alpha^s$ over $\mathbb{F}_q$.

::: proposition prop:ffc-coset-degree (The degree is the size of the coset) {lean="none: needs the minimal polynomials of the powers of an element of order n and their conjugates under the Frobenius map; the proof is long"}
The roots of $M_s$ are the $\alpha^i$ with $i \in K_s$, each once. So $\deg M_s = |K_s|$. This number is the order of $q$ modulo $n/\gcd(n, s)$, and it divides $m$.
:::

::: proof
The conjugates of $\alpha^s$ over $\mathbb{F}_q$ are $\alpha^{s}, \alpha^{qs}, \alpha^{q^2 s}, \dots$. Since $\alpha$ has order $n$, two of them are equal exactly when the exponents agree modulo $n$. So the first claim is @eq:ffc-minpoly. The size of $K_s$ is the least $d \ge 1$ with $s(q^d - 1) \equiv 0 \pmod n$. This congruence says that $n/\gcd(n, s)$ divides $q^d - 1$. It holds for $d = m$, so the least $d$ divides $m$.
:::

::: theorem thm:ffc-xn-factor (The factorization of x^n - 1) {lean="none: rests on prop:ffc-coset-degree"}
Let $S$ contain one element of each cyclotomic coset of $q$ modulo $n$. Then
$$ x^n - 1 = \prod_{s \in S} M_s , $$
and the $M_s$ are distinct monic irreducible polynomials over $\mathbb{F}_q$. So the number of irreducible factors is the number of cosets.
:::

::: proof
The cosets partition the exponents $0, \dots, n - 1$. Group the linear factors of @eq:ffc-xn-linear by cosets. By @prop:ffc-coset-degree the factors of one coset $K_s$ have the product $M_s$. Minimal polynomials are irreducible, and different cosets give polynomials without a common root.
:::

A5 factored the cyclotomic polynomial $\Phi_n$ modulo a prime $q$ into $\varphi(n)/e$ factors of degree $e$, the order of $q$ modulo $n$ (@thm:cycl-mod-q). The theorem here also gives the roots of each factor, and codes need them.

::: example ex:ffc-xn (Three factorizations)
1. Modulo 7 the cosets of 2 are $\{0\}$, $\{1, 2, 4\}$ and $\{3, 6, 5\}$. If $\alpha^3 = \alpha + 1$ in $\mathbb{F}_8$, then $M_1 = x^3 + x + 1$ and $M_3 = x^3 + x^2 + 1$. So $x^7 - 1 = (x + 1)(x^3 + x + 1)(x^3 + x^2 + 1)$ over $\mathbb{F}_2$.
2. The order of 2 modulo 23 is 11. Over $\mathbb{F}_2$, $x^{23} - 1$ is the product of $x + 1$, $x^{11} + x^9 + x^7 + x^6 + x^5 + x + 1$ and $x^{11} + x^{10} + x^6 + x^5 + x^4 + x^2 + 1$.
3. Modulo 11 the cosets of 3 are $\{0\}$, $\{1, 3, 9, 5, 4\}$ and $\{2, 6, 7, 10, 8\}$. Over $\mathbb{F}_3$, $x^{11} - 1$ is the product of $x - 1$, $x^5 + x^4 - x^3 + x^2 - 1$ and $x^5 - x^3 + x^2 - x - 1$.
:::

The lengths 23 and 11 are those of the two Golay codes. Chapter 6 builds these codes from the factors of degree 11 and 5.

::: check chk:ffc-cyclotomic
1. Find the degrees of the irreducible factors of $x^5 - 1$ over $\mathbb{F}_2$, over $\mathbb{F}_4$ and over $\mathbb{F}_{11}$.
2. For which $n$ coprime to $q$ are all cyclotomic cosets of $q$ modulo $n$ of size 1?
:::
