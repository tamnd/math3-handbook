---
title: The dimension of an affine algebra
---

Chapter 1 defined the dimension of a ring by chains of prime ideals. A5 defined the transcendence degree of a field extension by counting independent elements. For an affine domain the two numbers agree. In this section $A$ is an affine domain over a field $k$, and $K$ is its field of fractions. If $A = k[a_1, \dots, a_n]$, then $K = k(a_1, \dots, a_n)$. By A5, @thm:aclo-degree-invariant, some of the $a_i$ form a transcendence basis of $K$ over $k$. So $d = \operatorname{trdeg}_k K$ is at most $n$.

## Two lemmas

The first lemma compares $A$ with a quotient. It gives the upper bound for the length of chains.

::: lemma lem:nlst-dimension-drop (The transcendence degree drops)
Let $A$ be an affine domain over $k$ and $\mathfrak{p} \neq (0)$ a prime ideal of $A$. The field of fractions of $A/\mathfrak{p}$ has a smaller transcendence degree over $k$ than the field of fractions of $A$.
:::

::: proof
Let $d$ and $e$ be the transcendence degrees for $A$ and for $A/\mathfrak{p}$. Choose $g_1, \dots, g_e \in A$ whose classes modulo $\mathfrak{p}$ form a transcendence basis for $A/\mathfrak{p}$. A polynomial relation between $g_1, \dots, g_e$ in $A$ gives the same relation between their classes. So $g_1, \dots, g_e$ are algebraically independent over $k$, and $e \leq d$.

Suppose that $e = d$. Then $g_1, \dots, g_d$ form a transcendence basis of $K$ over $k$. Take $h \in \mathfrak{p}$ with $h \neq 0$. It is algebraic over $k(g_1, \dots, g_d)$. After clearing denominators there is a relation
$$ c_0 + c_1 h + \dots + c_s h^s = 0 , \qquad c_i \in k[g_1, \dots, g_d] , $$
with $c_s \neq 0$. Choose one with $s$ as small as possible. Then $s \geq 1$. Also $c_0 \neq 0$, since otherwise we could divide by $h$ in the domain $A$. Modulo $\mathfrak{p}$ the relation says that the class of $c_0$ is $0$. But $c_0$ is a nonzero polynomial in $g_1, \dots, g_d$, and their classes are algebraically independent, a contradiction. So $e < d$.
:::

The second lemma says that the degree drops by exactly one when no prime is skipped. Here normalization and going down do the work.

::: lemma lem:nlst-height-one (Primes of height one)
Let $A$ be an affine domain over $k$ whose field of fractions has transcendence degree $d$ over $k$. Let $\mathfrak{p}$ be a prime ideal of height $1$. Then the field of fractions of $A/\mathfrak{p}$ has transcendence degree $d - 1$ over $k$.
:::

::: proof
By @prop:nlst-finite-field-normalization, $A$ is finite over a polynomial ring $P = k[y_1, \dots, y_r]$. Since $K$ is algebraic over $k(y_1, \dots, y_r)$, we have $r = d$. Put $\mathfrak{q} = \mathfrak{p} \cap P$.

We first show that $\mathfrak{q}$ has height $1$. If $\mathfrak{q} = (0)$, then $(0)$ and $\mathfrak{p}$ both lie over $(0)$, which @prop:intx-incomparability forbids. Suppose there is a prime $\mathfrak{q}'$ of $P$ with $(0) \subsetneq \mathfrak{q}' \subsetneq \mathfrak{q}$. The ring $P$ is a unique factorization domain (A4, @cor:pring-z-ufd), so it is integrally closed, by @prop:intx-ufd-normal. By @thm:intx-going-down there is a prime $\mathfrak{p}' \subsetneq \mathfrak{p}$ of $A$ with $\mathfrak{p}' \cap P = \mathfrak{q}'$. Then $\mathfrak{p}' \neq (0)$, which contradicts that $\mathfrak{p}$ has height $1$.

The prime $\mathfrak{q}$ contains a nonzero polynomial, hence one of its irreducible factors $f$. The ideal $(f)$ is a nonzero prime inside $\mathfrak{q}$, so $\mathfrak{q} = (f)$. The polynomial $f$ is not constant. Say that $y_d$ occurs in it. A nonzero multiple of $f$ has positive degree in $y_d$, so no nonzero polynomial in $y_1, \dots, y_{d-1}$ lies in $(f)$. Thus the classes of $y_1, \dots, y_{d-1}$ in $P/\mathfrak{q}$ are algebraically independent. The transcendence degree for $P/\mathfrak{q}$ is at least $d - 1$, and by @lem:nlst-dimension-drop it is less than $d$. Finally, $A/\mathfrak{p}$ is integral over $P/\mathfrak{q}$, so its field of fractions is algebraic over that of $P/\mathfrak{q}$ and has the same transcendence degree.
:::

## The theorem

A chain of prime ideals is maximal if no prime can be added to it, inside or at an end. In a domain a maximal chain starts with $(0)$ and ends with a maximal ideal.

::: theorem thm:nlst-dimension (Dimension of an affine domain)
Let $A$ be an affine domain over a field $k$ with field of fractions $K$. Then
$$ \dim A = \operatorname{trdeg}_k K , $$
and every maximal chain of prime ideals of $A$ has this length.
:::

::: proof
Let $d = \operatorname{trdeg}_k K$, and let $\mathfrak{p}_0 \subsetneq \mathfrak{p}_1 \subsetneq \dots \subsetneq \mathfrak{p}_m$ be a chain of primes of $A$. By @lem:nlst-dimension-drop, applied to the affine domains $A/\mathfrak{p}_i$, the transcendence degrees for $A/\mathfrak{p}_0, \dots, A/\mathfrak{p}_m$ decrease strictly. They are integers between $0$ and $d$. So $m \leq d$. In particular every chain can be extended to a maximal one.

Let the chain be maximal. We show $m = d$ by induction on $d$. If $d = 0$, then $A$ is algebraic, hence integral, over the field $k$. So $A$ is a field by @prop:intx-field, and $m = 0$. Let $d \geq 1$. We have $\mathfrak{p}_0 = (0)$. If $m = 0$, then $(0)$ is a maximal ideal and $A$ is a field. By @thm:nlst-zariski it is a finite extension of $k$, so $d = 0$, a contradiction. So $m \geq 1$, and $\mathfrak{p}_1$ has height $1$, since no prime lies strictly between $(0)$ and $\mathfrak{p}_1$. By @lem:nlst-height-one the affine domain $A/\mathfrak{p}_1$ has transcendence degree $d - 1$. The primes $\mathfrak{p}_1/\mathfrak{p}_1 \subsetneq \dots \subsetneq \mathfrak{p}_m/\mathfrak{p}_1$ form a maximal chain in it. By induction $m - 1 = d - 1$.
:::

This keeps the promise of A5, where the dimension of a variety was announced as a transcendence degree. For an irreducible variety $X$ over an algebraically closed field, $\dim k[X]$ is the transcendence degree of the field of fractions of $k[X]$, the largest number of algebraically independent functions on $X$.

::: corollary cor:nlst-polynomial-dimension (Dimension of a polynomial ring)
Let $k$ be a field and $P = k[x_1, \dots, x_n]$.

1. $\dim P = n$, and every maximal ideal of $P$ has height $n$.
2. The primes of height $1$ in $P$ are the ideals $(f)$ with $f$ irreducible, and $\dim P/(f) = n - 1$ for such $f$.
3. If an affine algebra $A \neq 0$ over $k$ is finite over a polynomial ring $k[y_1, \dots, y_d]$, then $\dim A = d$. In particular $d$ depends on $A$ only, and $\dim A \leq n$ if $A$ is generated by $n$ elements.
:::

::: proof
1. The field $k(x_1, \dots, x_n)$ has the transcendence basis $x_1, \dots, x_n$. A chain of primes from $(0)$ to a maximal ideal $\mathfrak{m}$, of the largest possible length, is a maximal chain of $P$, so its length is $n$.
2. Let $\mathfrak{p}$ have height $1$. It contains an irreducible polynomial $f$, and $(0) \subsetneq (f) \subseteq \mathfrak{p}$ with $(f)$ prime. So $\mathfrak{p} = (f)$. Conversely, let $f$ be irreducible, and let $\mathfrak{q}$ be a prime with $(0) \neq \mathfrak{q} \subseteq (f)$. Then $\mathfrak{q}$ contains an irreducible $g$, and $f$ divides $g$. So $(g) = (f)$ and $\mathfrak{q} = (f)$. The dimension of $P/(f)$ follows from @lem:nlst-height-one and the theorem.
3. By @cor:intx-dimension, $\dim A = \dim k[y_1, \dots, y_d]$, which is $d$ by part 1. By @prop:nlst-finite-field-normalization some such $d$ is at most $n$.
:::

::: figure fig:nlst-chain {fig=a7-nlst-chain width=0.8}
A maximal chain of primes in $k[x, y, z]$ and the varieties that belong to it. The primes $(0) \subsetneq (z) \subsetneq (y, z) \subsetneq (x, y, z)$ grow, and the varieties shrink from the space to a plane, a line and a point. The chain has length $3$.
:::

Chapter 1 could only show that $\dim k[x_1, \dots, x_n] \geq n$, by the chain of @eq:prsp-poly-chain, which @fig:nlst-chain draws for $n = 3$.

::: example ex:nlst-plane-primes (All primes of $k[x, y]$)
By the corollary a prime of $k[x, y]$ has height $0$, $1$ or $2$. Those of height $0$ and $1$ are $(0)$ and the ideals $(f)$ with $f$ irreducible. A prime of height $2$ is maximal, since $\dim k[x, y] = 2$. If $k$ is algebraically closed, it is $(x - a, y - b)$ for a point $(a, b)$. So @fig:prsp-spec-plane shows all points of $\operatorname{Spec} k[x, y]$, as Chapter 1 claimed. They are the plane, the irreducible curves and the closed points.
:::

## Chains between two primes

::: proposition prop:nlst-catenary (Chains in an affine domain)
Let $A$ be an affine domain over a field.

1. For every prime ideal $\mathfrak{p}$ of $A$,
$$ \operatorname{ht}\mathfrak{p} + \dim A/\mathfrak{p} = \dim A . $$ {#eq:nlst-height-dim}
2. Let $\mathfrak{p} \subseteq \mathfrak{q}$ be primes. Every chain of primes from $\mathfrak{p}$ to $\mathfrak{q}$ to which no prime can be added has the length $\dim A/\mathfrak{p} - \dim A/\mathfrak{q}$.
:::

::: proof
We prove part 2 first. Let $s$ be the length of such a chain from $\mathfrak{p}$ to $\mathfrak{q}$. Continue it by a chain from $\mathfrak{q}$ to a maximal ideal, again with no room for another prime. Modulo $\mathfrak{q}$ the added part is a maximal chain of $A/\mathfrak{q}$, so by @thm:nlst-dimension its length is $\dim A/\mathfrak{q}$. Modulo $\mathfrak{p}$ the whole chain is a maximal chain of $A/\mathfrak{p}$, of length $\dim A/\mathfrak{p}$. So $s = \dim A/\mathfrak{p} - \dim A/\mathfrak{q}$.

For part 1, take a chain from $(0)$ to $\mathfrak{p}$ of length $\operatorname{ht}\mathfrak{p}$. No prime can be added to it, so part 2 gives $\operatorname{ht}\mathfrak{p} = \dim A - \dim A/\mathfrak{p}$.
:::

A ring in which all such chains between two given primes have the same finite length is called *catenary*. The proposition sharpens @eq:prsp-height-dim, which gave only the inequality $\operatorname{ht}\mathfrak{p} + \dim A/\mathfrak{p} \leq \dim A$.

The domain condition matters. Let $A = k[x, y, z]/(xy, xz)$, the ring of the plane $x = 0$ together with the line $y = z = 0$. Chapter 1 found its minimal primes $(x)$ and $(y, z)$. The quotients by them are $k[y, z]$ and $k[x]$, of dimensions $2$ and $1$. So $\dim A = 2$. The maximal ideal $\mathfrak{m} = (x - 1, y, z)$ contains only the minimal prime $(y, z)$, and it has height $1$. So $\operatorname{ht}\mathfrak{m} + \dim A/\mathfrak{m} = 1 < 2$, and $A$ has maximal chains of the lengths $1$ and $2$ (@exr:nlst-plane-line).

For an ideal $I$ of any affine algebra $A$, a chain of primes of $A/I$ is a chain of primes of $A$, so $\dim A/I \leq \dim A$. For the dimension $0$, part 3 of the corollary gives a simple answer. An affine algebra $A \neq 0$ has dimension $0$ exactly when it is a finite algebra over $k$. This links the affine algebras to the Artinian rings of Chapter 3.

::: check chk:nlst-dimension
1. What is the dimension of $k[x, y, z]/(xz - y^2)$? Name a maximal chain of primes in it that starts with $(0)$ and contains the class of $(x, y)$.
2. Let $X \subseteq \mathbb{C}^3$ be an irreducible variety with $\dim \mathbb{C}[X] = 0$. What is $X$?
3. Let $A$ be an affine domain of dimension $5$ and $\mathfrak{p}$ a prime of height $2$. How long is a maximal chain of primes of $A/\mathfrak{p}$?
:::
