---
title: A polynomial that factors modulo every prime
---

By @thm:irrt-mod-p, a monic polynomial that is irreducible modulo one prime is irreducible over $\mathbb{Q}$. One might hope for the converse: an irreducible polynomial should stay irreducible modulo some prime. This section shows that the hope fails already for $x^4 + 1$.

## The statement

The proof needs a fact about squares in $\mathbb{F}_p$.

::: lemma lem:irrt-squares (Products of nonsquares)
Let $p$ be an odd prime. If $a$ and $b$ in $\mathbb{F}_p$ are not zero and not squares, then $ab$ is a square.
:::

::: proof
The map $s(c) = c^2$ is a homomorphism from the group $\mathbb{F}_p^\times$ of nonzero elements to itself. Its kernel consists of the roots of $x^2 - 1$, which are $1$ and $-1$, and these differ since $p$ is odd. So the image $H$, the group of nonzero squares, has $(p - 1)/2$ elements, and it has index 2 in $\mathbb{F}_p^\times$. So $H$ has only one other coset, the set of nonsquares. Since $a$ and $b$ both lie in it, $b = ah$ for some $h \in H$. Then $ab = a^2 h$ is a product of two squares, and so a square.
:::

::: lean lem:irrt-squares
:::

::: proposition prop:irrt-x4-plus-1 (The polynomial $x^4 + 1$)
The polynomial $x^4 + 1$ is irreducible over $\mathbb{Q}$. For every prime $p$, its reduction modulo $p$ is reducible in $\mathbb{F}_p[x]$.
:::

The first part is a shift and Eisenstein's criterion. The second part uses @lem:irrt-squares.

::: proof
*Over $\mathbb{Q}$.* By the binomial theorem,
$$ (x + 1)^4 + 1 = x^4 + 4x^3 + 6x^2 + 4x + 2 . $$
This is an Eisenstein polynomial at 2: the prime 2 divides $4, 6, 4, 2$, the top coefficient is 1, and $4 \nmid 2$. So it is irreducible by @thm:irrt-eisenstein, and so is $x^4 + 1$ by @prop:irrt-shift.

*Modulo 2.* The Frobenius map gives $(x + 1)^4 = x^4 + 1$ in $\mathbb{F}_2[x]$.

*Modulo an odd prime $p$.* By @lem:irrt-squares, one of $-1$, $2$ and $-2$ is a square in $\mathbb{F}_p$. Indeed, if $-1$ and $2$ are both nonsquares, then their product $-2$ is a square. In each case we write down a factorization:

1. if $-1 = a^2$, then $x^4 + 1 = x^4 - a^2 = (x^2 - a)(x^2 + a)$;
2. if $2 = b^2$, then $x^4 + 1 = (x^2 + 1)^2 - 2x^2 = (x^2 + bx + 1)(x^2 - bx + 1)$;
3. if $-2 = c^2$, then $x^4 + 1 = (x^2 - 1)^2 + 2x^2 = (x^2 + cx - 1)(x^2 - cx - 1)$.

In each case $x^4 + 1$ is a product of two quadratics in $\mathbb{F}_p[x]$, so it is reducible.
:::

::: lean prop:irrt-x4-plus-1
:::

For example, modulo 3 we have $-1 \equiv 2$, and both are nonsquares, but $-2 \equiv 1 = 1^2$. So $c = 1$, and
$$ x^4 + 1 \equiv (x^2 + x - 1)(x^2 - x - 1) = (x^2 + x + 2)(x^2 + 2x + 2) \pmod 3 . $$
Modulo 5 we have $-1 \equiv 4 = 2^2$, and $x^4 + 1 \equiv (x^2 - 2)(x^2 + 2)$. Modulo 7 we have $2 \equiv 9 = 3^2$, and $x^4 + 1 \equiv (x^2 + 3x + 1)(x^2 - 3x + 1)$. The tests of the package factor $x^4 + 1$ modulo every prime below 100, and they confirm that it is never irreducible.

## When the factors are linear

For some primes the quadratics split further. Modulo 17, the element $2$ has $2^4 = 16 = -1$, so $2$ is a root of $x^4 + 1$, and
$$ x^4 + 1 \equiv (x - 2)(x - 8)(x - 9)(x - 15) \pmod{17} . $$
The roots are $2, 2^3, 2^5, 2^7$ modulo 17. The next proposition tells which primes behave like 17.

::: proposition prop:irrt-x4-plus-1-roots (Roots of $x^4 + 1$ modulo $p$)
Let $p$ be an odd prime. Then $x^4 + 1$ has a root in $\mathbb{F}_p$ exactly when $p \equiv 1 \pmod 8$, and then it is a product of four distinct linear factors.
:::

::: proof
Suppose $a^4 = -1$ in $\mathbb{F}_p$. Then $a^8 = 1$ and $a^4 \neq 1$, since $-1 \neq 1$ for odd $p$. So the order of $a$ divides 8 but not 4, and it is 8. By Lagrange the order divides $p - 1$, so $p \equiv 1 \pmod 8$.

Conversely, let $8 \mid p - 1$. The group $\mathbb{F}_p^\times$ is cyclic (@prop:fab-field-cyclic), so it has an element $a$ of order 8. Then $(a^4)^2 = 1$ and $a^4 \neq 1$, so $a^4 = -1$. The elements $a, a^3, a^5, a^7$ are distinct, and each is a root, since $(a^k)^4 = (a^4)^k = (-1)^k = -1$ for odd $k$. A polynomial of degree 4 with four distinct roots is the product of the four linear factors (@thm:pring-roots).
:::

For the other odd primes, @prop:irrt-x4-plus-1 gives two quadratics, and these have no root. So the factor degrees of $x^4 + 1$ modulo $p$ are $1, 1, 1, 1$ when $p = 2$ or $p \equiv 1 \pmod 8$, and $2, 2$ for all other primes. @fig:irrt-x4-plus-1 shows the two patterns for the primes below 50.

::: figure fig:irrt-x4-plus-1 {fig=a4-irrt-x4-plus-1 width=0.95}
The factorization of $x^4 + 1$ modulo the primes $p < 50$. Each prime is a box on a line, labelled with $p \bmod 8$. A box with four small squares means four linear factors, and a box with two long bars means two irreducible quadratics. The primes 2, 17 and 41 have four linear factors, where $2$ gives the root $1$ four times. The other primes have two quadratic factors. No prime leaves $x^4 + 1$ irreducible.
:::

## What the example teaches

The degree test of @prop:irrt-mod-p-degrees cannot prove that $x^4 + 1$ is irreducible. Every prime allows a factor of degree 2, and both patterns are consistent with a factorization into two quadratics over $\mathbb{Q}$. Eisenstein's criterion after a shift is needed.

The three factorizations of the proof also explain where the quadratics come from. Over $\mathbb{C}$ the roots of $x^4 + 1$ are $(\pm 1 \pm i)/\sqrt 2$. Grouping them in pairs in the three possible ways gives the three factorizations
$$ (x^2 - i)(x^2 + i) , \qquad (x^2 + \sqrt 2 x + 1)(x^2 - \sqrt 2 x + 1) , \qquad (x^2 + \sqrt{-2} x - 1)(x^2 - \sqrt{-2} x - 1) . $$
They need $\sqrt{-1}$, $\sqrt 2$ or $\sqrt{-2}$. None of these is rational, so $x^4 + 1$ is irreducible over $\mathbb{Q}$. But modulo every prime one of them exists. A5 proves a general form with Galois theory: a polynomial over $\mathbb{Q}$ whose Galois group contains no cycle through all the roots is reducible modulo every prime that does not divide its discriminant. For $x^4 + 1$ the Galois group has four elements and no element of order 4.

The same happens for $x^4 - 10x^2 + 1$, the polynomial with the root $\sqrt 2 + \sqrt 3$ (@exr:irrt-biquadratic). In contrast, $x^5 - x - 1$ is irreducible modulo 3, so for that polynomial one prime is enough.

::: check chk:irrt-x4-plus-1
1. Find the factorization of $x^4 + 1$ modulo 11 given by the proof.
2. Find the four roots of $x^4 + 1$ modulo 41.
3. Is $x^4 + 1$ divisible by $x^2 + 1$ modulo some prime?
4. Show that $x^4 + 64$ is reducible over $\mathbb{Q}$. Why does the same identity not factor $x^4 + 1$?
:::
