---
title: Fields with p^n elements
---

The fields $\mathbb{F}_p = \mathbb{Z}/p\mathbb{Z}$ are the finite fields of A2 and A4. This section shows that every finite field has a prime power of elements, and builds the first fields whose size is not prime.

## The size of a finite field

::: definition def:ffld-finite-field (Finite field)
A **finite field** is a field with finitely many elements. A finite field is also called a **Galois field**.
:::

::: lean def:ffld-finite-field
:::

A finite field $F$ cannot contain $\mathbb{Q}$, so its characteristic is a prime $p$, and its prime field is $\mathbb{F}_p$. Then $F$ is a vector space over $\mathbb{F}_p$ of some finite dimension $n$, and it has $p^n$ elements. This is @prop:fld-finite-field-size of A2. In the language of Chapter 1, $F/\mathbb{F}_p$ is a finite extension of degree $n$.

So no field has 6, 10 or 12 elements. The question is the converse: for which prime powers $q = p^n$ is there a field with $q$ elements, and how many? @sec:ffld-exist answers: exactly one for each $q$, up to isomorphism.

## Building a field from an irreducible polynomial

Let $f \in \mathbb{F}_p[x]$ be irreducible of degree $n$. By Chapter 1, the quotient $\mathbb{F}_p[x]/(f)$ is a field, and its elements are the classes of the polynomials of degree less than $n$. There are $p^n$ of them, one for each choice of the $n$ coefficients. A4 proved that irreducible polynomials of every degree exist (@cor:irrt-exists), so a field with $p^n$ elements exists for every $p$ and $n$. @sec:ffld-exist gives a second proof that needs no counting.

::: example ex:ffld-f4 (The field with four elements)
The only irreducible quadratic over $\mathbb{F}_2$ is $x^2 + x + 1$, since $x^2$, $x^2 + 1 = (x + 1)^2$ and $x^2 + x$ have roots. Let $\alpha$ be the class of $x$ in $\mathbb{F}_4 = \mathbb{F}_2[x]/(x^2 + x + 1)$. The elements are $0, 1, \alpha, \alpha + 1$, and $\alpha^2 = \alpha + 1$. So
$$ \alpha \cdot \alpha = \alpha + 1, \quad \alpha(\alpha + 1) = \alpha^2 + \alpha = 1, \quad (\alpha + 1)^2 = \alpha^2 + 1 = \alpha . $$
The group $\mathbb{F}_4^\times = \{1, \alpha, \alpha^2\}$ is cyclic of order 3, and $\alpha^2 = \alpha + 1 = \alpha^{-1}$.
:::

::: pitfall pit:ffld-not-zmod (The field with four elements is not the integers modulo 4)
The ring $\mathbb{Z}/4\mathbb{Z}$ also has four elements, but it is not a field: $2 \cdot 2 = 0$. In $\mathbb{F}_4$ we have $1 + 1 = 0$, so its additive group is $\mathbb{Z}/2 \times \mathbb{Z}/2$, while $\mathbb{Z}/4\mathbb{Z}$ has an element of additive order 4. For $n \geq 2$ the field $\mathbb{F}_{p^n}$ is never $\mathbb{Z}/p^n\mathbb{Z}$.
:::

::: example ex:ffld-f8 (The field with eight elements)
The cubic $x^3 + x + 1$ has no root in $\mathbb{F}_2$, so it is irreducible. In $\mathbb{F}_8 = \mathbb{F}_2[x]/(x^3 + x + 1)$ the class $\alpha$ of $x$ satisfies $\alpha^3 = \alpha + 1$. Its powers are
$$ \begin{array}{c|ccccccc} k & 0 & 1 & 2 & 3 & 4 & 5 & 6 \\ \hline \alpha^k & 1 & \alpha & \alpha^2 & \alpha + 1 & \alpha^2 + \alpha & \alpha^2 + \alpha + 1 & \alpha^2 + 1 \end{array} $$
and $\alpha^7 = \alpha^3 + \alpha = 1$. The seven powers are the seven nonzero elements. Products are now sums of exponents: $(\alpha + 1)(\alpha^2 + 1) = \alpha^3\alpha^6 = \alpha^9 = \alpha^2$. Inverses are differences: $(\alpha + 1)^{-1} = \alpha^{-3} = \alpha^4 = \alpha^2 + \alpha$. @fig:ffld-opening is the full multiplication table.
:::

## A field with nine elements

Over $\mathbb{F}_3$ the squares are $0$ and $1$, so $-1 = 2$ is not a square and $x^2 + 1$ is irreducible. The field $\mathbb{F}_9 = \mathbb{F}_3[x]/(x^2 + 1)$ is $\mathbb{F}_3[i]$ with $i^2 = -1$, an analogue of the complex numbers. Its elements are $a + bi$ with $a, b \in \mathbb{F}_3$.

::: example ex:ffld-f9 (The powers of 1 + i in the field with nine elements)
In $\mathbb{F}_9 = \mathbb{F}_3[i]$, let $g = 1 + i$. Then $g^2 = 1 + 2i + i^2 = 2i$ and $g^4 = (2i)^2 = 4i^2 = -4 = 2$. So $g^8 = 4 = 1$, and $g$ has order 8. Its powers are
$$ 1,\ 1 + i,\ 2i,\ 1 + 2i,\ 2,\ 2 + 2i,\ i,\ 2 + i , $$
all eight nonzero elements (@fig:ffld-f9). The element $i$ has order 4, so it does not give every nonzero element. The generator $g$ is a root of $x^2 + x + 2$, since $g^2 + g + 2 = 2i + 1 + i + 2 = 0$. So $\mathbb{F}_3[x]/(x^2 + x + 2)$ is the same field in other coordinates.
:::

::: figure fig:ffld-f9 {fig=a5-ffld-f9 width=0.6}
The nine elements $a + bi$ of $\mathbb{F}_9 = \mathbb{F}_3[i]$, with $a$ along the columns and $b$ along the rows. The arrows follow the powers $(1 + i)^k$ for $k = 0, \dots, 7$; they pass through every nonzero element and return to 1.
:::

In all three examples a single element generates the nonzero elements under multiplication. @sec:ffld-cyclic proves that this always happens.

::: check chk:ffld-order
1. Is there a field with 15 elements? With 25? With 27?
2. In $\mathbb{F}_8$ of @ex:ffld-f8, compute $(\alpha^2 + \alpha)(\alpha^2 + \alpha + 1)$ and $(\alpha^2 + 1)^{-1}$.
3. Show that $x^2 + 1$ is reducible over $\mathbb{F}_5$, so that $\mathbb{F}_5[x]/(x^2 + 1)$ is not a field.
:::
