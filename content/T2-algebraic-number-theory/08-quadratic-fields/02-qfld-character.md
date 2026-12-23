---
title: Discriminants and characters
---

A **quadratic field** is a number field $K$ of degree $2$. It is $\mathbb{Q}(\sqrt m)$ for exactly one squarefree integer $m \neq 0, 1$. It is a **real quadratic field** when $m > 0$ and an **imaginary quadratic field** when $m < 0$. In this section one integer names the field, and one function of $p$ tells how the primes split.

## The discriminant names the field

By @ex:nfld-quadratic the integers of $\mathbb{Q}(\sqrt m)$ have the basis $1, \omega$ with $\omega = \sqrt m$ for $m \equiv 2, 3 \pmod 4$, and $\omega = (1 + \sqrt m)/2$ for $m \equiv 1 \pmod 4$. So the discriminant is
$$ d = \begin{cases} 4m & \text{if } m \equiv 2, 3 \pmod 4, \\ m & \text{if } m \equiv 1 \pmod 4. \end{cases} $$ {#eq:qfld-disc}

::: definition def:qfld-fundamental (Fundamental discriminant)
A **fundamental discriminant** is the discriminant of a quadratic field. So it is an integer $d \neq 1$ of one of two kinds: $d \equiv 1 \pmod 4$ is squarefree, or $d = 4m$ with $m$ squarefree and $m \equiv 2, 3 \pmod 4$.
:::

::: lean def:qfld-fundamental
:::

In both cases $K = \mathbb{Q}(\sqrt d)$, so $d$ determines $K$. We also have
$$ \mathcal{O}_K = \Bigl\{ \frac{x + y\sqrt d}{2} : x, y \in \mathbb{Z},\ x - dy \text{ even} \Bigr\} , \qquad \operatorname{N}\Bigl(\frac{x + y\sqrt d}{2}\Bigr) = \frac{x^2 - dy^2}{4} . $$ {#eq:qfld-integers}
The fundamental discriminants nearest to $0$ are $-3, -4, -7, -8, -11$ below, and $5, 8, 12, 13, 17$ above. The numbers $-12$ and $-16$ are not on the list. They are discriminants of the smaller rings $\mathbb{Z}[\sqrt{-3}]$ and $\mathbb{Z}[2i]$.

Fundamental discriminants factor. The *prime discriminants* are $-4$, $8$, $-8$, and $q^* = (-1)^{(q-1)/2}q$ for each odd prime $q$, so that $q^* \equiv 1 \pmod 4$.

::: lemma lem:qfld-prime-discriminants (Prime discriminants) {lean="none: Mathlib has no factorization of a fundamental discriminant into prime discriminants"}
Let $t$ be the number of primes that divide the fundamental discriminant $d$. Then $d = d_1 \cdots d_t$ with prime discriminants $d_i$ that are pairwise coprime, and this factorization is unique up to order.
:::

::: proof
The factor for an odd prime $q \mid d$ must be $q^*$. Let $e$ be the product of these $q^*$, so $e \equiv 1 \pmod 4$. If $d$ is odd, then $d = \pm e$, and both are $1$ modulo $4$, so $d = e$. If $d = 4m$ with $m \equiv 3 \pmod 4$, then $m = \pm e$, so $m = -e$ and $d = -4e$. If $d = 4m$ with $m$ even, then $m = \pm 2e$ and $d = \pm 8e$. So exactly one factor for the prime $2$ fits.
:::

For example $-20 = (-4) \cdot 5$, $-56 = (-7) \cdot 8$, $-84 = (-4)(-3)(-7)$ and $40 = 5 \cdot 8$.

## The character

By @prop:ramk-quadratic a prime $p$ is ramified in $K$ when $p \mid d$, and otherwise it splits or is inert. We say that $p$ *splits* when $p\mathcal{O}_K = \mathfrak{p}\mathfrak{p}'$ with $\mathfrak{p} \neq \mathfrak{p}'$.

::: definition def:qfld-character (Character of a quadratic field)
The **character of a quadratic field** with discriminant $d$ is the function $\chi_d$ on the positive integers with $\chi_d(1) = 1$ and $\chi_d(nn') = \chi_d(n)\chi_d(n')$ that has for primes $p$ the values
$$ \chi_d(p) = \begin{cases} 1 & \text{if } p \text{ splits in } K, \\ -1 & \text{if } p \text{ is inert}, \\ 0 & \text{if } p \text{ is ramified}. \end{cases} $$
It is also called the **Kronecker symbol** of $d$.
:::

::: lean def:qfld-character
:::

The definition looks at one prime after the other. Reciprocity turns it into a table. For the prime discriminants we define functions $\nu$ on the positive integers $n$ by Jacobi symbols:
$$ \nu_{q^*}(n) = \left(\frac{n}{q}\right), \qquad \nu_{-4}(n) = \left(\frac{-1}{n}\right), \quad \nu_8(n) = \left(\frac{2}{n}\right), \quad \nu_{-8}(n) = \left(\frac{-2}{n}\right) , $$ {#eq:qfld-prime-characters}
where the last three are for odd $n$, and are $0$ for even $n$. Each of them is multiplicative. By @prop:rcp-jacobi-rules, $\nu_{q^*}(n)$ depends on $n$ modulo $q$. The value $\nu_{-4}(n)$ is $1$ for $n \equiv 1$ and $-1$ for $n \equiv 3 \pmod 4$. The function $\nu_8$ is $1$ on the classes $1, 7$ modulo $8$, and $\nu_{-8}$ is $1$ on the classes $1, 3$. On the other odd classes they are $-1$.

::: theorem thm:qfld-character (The character is periodic) {lean="none: the theorem is stated through prime discriminants, which Mathlib does not have"}
Let $d = d_1 \cdots d_t$ be a fundamental discriminant with its prime discriminants. Then for all $n \geq 1$
$$ \chi_d(n) = \nu_{d_1}(n) \cdots \nu_{d_t}(n) . $$ {#eq:qfld-character-product}
So $\chi_d(n)$ depends only on $n$ modulo $\lvert d \rvert$, and it is $0$ exactly when $\gcd(n, d) > 1$. For positive $n$ and $n'$ with $n + n' \equiv 0 \pmod{\lvert d \rvert}$ we have $\chi_d(n') = \chi_d(n)$ if $d > 0$, and $\chi_d(n') = -\chi_d(n)$ if $d < 0$.
:::

::: proof
Both sides of @eq:qfld-character-product are multiplicative and are $1$ at $n = 1$. So it is enough to take a prime $n = p$. If $p \mid d$, then both sides are $0$.

Let $p \nmid d$ be odd. Then $p$ splits exactly when $d$ is a square modulo $p$. So $\chi_d(p)$ is the Legendre symbol $\left(\frac dp\right) = \prod_i \left(\frac{d_i}{p}\right)$. For $d_i = -4, 8, -8$ the factor is $\left(\frac{-1}{p}\right)$, $\left(\frac{2}{p}\right)$ or $\left(\frac{-2}{p}\right)$, because $4$ is a square. For $d_i = q^*$ we use @thm:rcp-jacobi-reciprocity and $\left(\frac{-1}{p}\right) = (-1)^{(p-1)/2}$:
$$ \left(\frac{q^*}{p}\right) = \left(\frac{-1}{p}\right)^{(q-1)/2}\left(\frac qp\right) = (-1)^{\frac{p-1}{2} \cdot \frac{q-1}{2}}\left(\frac qp\right) = \left(\frac pq\right) . $$
In every case the factor is $\nu_{d_i}(p)$.

Let $p = 2$ and let $d$ be odd. Then $2$ splits for $d \equiv 1 \pmod 8$ and is inert for $d \equiv 5 \pmod 8$. In the first case $\lvert d \rvert \equiv \pm 1 \pmod 8$, and in the second case $\lvert d \rvert \equiv \pm 3 \pmod 8$. So $\chi_d(2)$ is the Jacobi symbol $\left(\frac{2}{\lvert d \rvert}\right) = \prod_{q \mid d}\left(\frac 2q\right) = \prod_i \nu_{d_i}(2)$. This proves @eq:qfld-character-product.

The function $\nu_{d_i}(n)$ depends on $n$ modulo $\lvert d_i \rvert$ and is $0$ exactly when $\gcd(n, d_i) > 1$, so the second claim follows. For the last claim let $n + n'$ be a multiple of $\lvert d \rvert$. Then $\nu_{q^*}(n') = \left(\frac{-1}{q}\right)\nu_{q^*}(n)$, and the sign is the sign of $q^*$. From the tables modulo $4$ and $8$, the sign is $-1$ for $\nu_{-4}$ and $\nu_{-8}$ and $1$ for $\nu_8$. So it is always the sign of $d_i$, and the product of these signs is the sign of $d$.
:::

From now on we write $\chi_{d_i}$ for $\nu_{d_i}$. This agrees with @def:qfld-character, since for $t = 1$ the theorem says that $\chi_{d_1} = \nu_{d_1}$. So $\chi_d = \chi_{d_1} \cdots \chi_{d_t}$.

::: example ex:qfld-chi-23 (The field $\mathbb{Q}(\sqrt{-23})$)
Here $\chi_{-23}(n) = \left(\frac{n}{23}\right)$. The value is $1$ on the squares modulo $23$, which are the classes $1, 2, 3, 4, 6, 8, 9, 12, 13, 16, 18$. So $2$, $3$ and $13$ split, $5$ and $7$ are inert, and $23$ is ramified. The prime $47 \equiv 1$ splits, and the prime $1009 = 43 \cdot 23 + 20$ is inert. In @fig:qfld-character the points $n$ and $23 - n$ have opposite signs, because $d < 0$.
:::

::: figure fig:qfld-character {fig=t2-qfld-character width=0.62}
The values of $\chi_{-23}$ on the residues modulo $23$, from $0$ at the top clockwise. A filled point has the value $1$, a hollow point the value $-1$, and the cross at $0$ the value $0$. The dotted lines join $n$ and $23 - n$ for $n = 1, 2, 3$.
:::

::: pitfall pit:qfld-kronecker (The prime 2)
For odd $p$ one can decide the splitting by the question "is $d$ a square modulo $p$?". For $p = 2$ this question is useless, because every integer is a square modulo $2$. The prime $2$ splits when $d$ is $1$ modulo $8$. For $d = -23 \equiv 1 \pmod 8$ it splits, and for $d = -19 \equiv 5 \pmod 8$ it is inert.
:::

::: check chk:qfld-character
1. Which of $-24$, $-28$, $-36$, $21$, $45$ and $60$ are fundamental discriminants? Name the fields.
2. Write $-24$, $60$ and $-104$ as products of prime discriminants.
3. How do $2$, $3$ and $11$ split in $\mathbb{Q}(\sqrt{10})$? For which residues modulo $40$ does a prime split there?
:::
