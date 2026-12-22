---
title: Going down
---

Going up started from a prime $\mathfrak{q}$ and moved to larger primes, through the quotient $B/\mathfrak{q}$. Going down moves to smaller primes, and no quotient helps. It also needs more hypotheses: @exr:intx-going-down-fails gives an integral extension of domains where it fails, because the base ring is not integrally closed. The proof below works over an integrally closed base. It uses the conjugates of an element over the field of fractions, through the minimal polynomials of A5.

## Integral over an ideal

The first step sharpens @thm:intx-integral-criteria. An element of $\mathfrak{p}B$ is integral, and its equation can be chosen with all lower coefficients in $\mathfrak{p}$.

::: lemma lem:intx-ideal-integral (Elements of an extended ideal)
Let $A \subseteq B$ be an integral extension, $I$ an ideal of $A$, and $y \in IB$. Then
$$ y^n + a_1 y^{n-1} + \dots + a_n = 0 $$ {#eq:intx-ideal-equation}
for some $n \ge 1$ and $a_1, \dots, a_n \in I$.
:::

::: proof
Write $y = c_1 b_1 + \dots + c_m b_m$ with $c_l \in I$ and $b_l \in B$. By part 2 of @prop:intx-tower, $M = A[b_1, \dots, b_m]$ is a finite $A$-module, and $yM \subseteq IM$. @lem:intx-determinant-trick, for multiplication by $y$, gives $a_1, \dots, a_n \in I$ with $(y^n + a_1 y^{n-1} + \dots + a_n) M = 0$. Since $1 \in M$, this is @eq:intx-ideal-equation.
:::

::: lean lem:intx-ideal-integral
:::

::: lemma lem:intx-minpoly-ideal (Minimal polynomials over a prime)
Let $A$ be an integrally closed domain with field of fractions $K$, let $\mathfrak{p}$ be a prime of $A$, and let $L$ be a field that contains $K$. If $y \in L$ satisfies @eq:intx-ideal-equation with all $a_i \in \mathfrak{p}$, then its minimal polynomial over $K$ is
$$ m_y = x^r + u_1 x^{r-1} + \dots + u_r \quad \text{with } u_1, \dots, u_r \in \mathfrak{p} . $$
:::

::: proof
By @lem:intx-minpoly, $m_y$ lies in $A[x]$. Let $y_1, \dots, y_r$ be its roots in a splitting field over $L$, the conjugates of $y$ over $K$. Since $m_y$ divides the polynomial of @eq:intx-ideal-equation, each $y_j$ satisfies @eq:intx-ideal-equation. By part 2 of @prop:intx-tower, $C = A[y_1, \dots, y_r]$ is a finite $A$-module. Each $y_j^n = -(a_1 y_j^{n-1} + \dots + a_n)$ lies in $\mathfrak{p}C$, so $y_j$ lies in the radical of $\mathfrak{p}C$. Each $u_i$ is, up to sign, a polynomial in the $y_j$ with integer coefficients and no constant term. So $u_i$ lies in the radical too, and $c = u_i^t \in \mathfrak{p}C$ for some $t$. By @lem:intx-ideal-integral for $A \subseteq C$, $c^N = -(e_1 c^{N-1} + \dots + e_N)$ with $e_j \in \mathfrak{p}$. Since $c \in A$, the right side lies in $\mathfrak{p}$. So $c^N \in \mathfrak{p}$, and $u_i \in \mathfrak{p}$ since $\mathfrak{p}$ is prime.
:::

::: lean lem:intx-minpoly-ideal
:::

## The theorem

::: theorem thm:intx-going-down (Going down)
Let $A \subseteq B$ be an integral extension of domains with $A$ integrally closed. Let $\mathfrak{p}' \subseteq \mathfrak{p}$ be primes of $A$ and $\mathfrak{q}$ a prime of $B$ over $\mathfrak{p}$. Then there is a prime $\mathfrak{q}' \subseteq \mathfrak{q}$ of $B$ over $\mathfrak{p}'$.
:::

::: proof
Let $K$ and $L$ be the fields of fractions of $A$ and $B$, so $K \subseteq L$. The set
$$ U = \{ as : a \in A \setminus \mathfrak{p}', \ s \in B \setminus \mathfrak{q} \} $$
is a multiplicative set of $B$ that does not contain $0$.

First we show that $\mathfrak{p}'B \cap U$ is empty. Suppose that $y = as \in \mathfrak{p}'B$ with $a \notin \mathfrak{p}'$ and $s \notin \mathfrak{q}$. By @lem:intx-ideal-integral and @lem:intx-minpoly-ideal, $m_y = x^r + u_1 x^{r-1} + \dots + u_r$ with all $u_i \in \mathfrak{p}'$. Now $s = y/a$ with $a \in K$ nonzero, so
$$ m_s(x) = a^{-r} m_y(ax) = x^r + v_1 x^{r-1} + \dots + v_r , \qquad v_i = u_i/a^i . $$
This monic polynomial is irreducible over $K$, since $m_y$ is, so it is the minimal polynomial of $s$. The element $s \in B$ is integral over $A$, so $v_i \in A$ by @lem:intx-minpoly. Then $a^i v_i = u_i \in \mathfrak{p}'$ and $a \notin \mathfrak{p}'$ give $v_i \in \mathfrak{p}'$. So $s^r = -(v_1 s^{r-1} + \dots + v_r)$ lies in $\mathfrak{p}'B \subseteq \mathfrak{p}B \subseteq \mathfrak{q}$, and $s \in \mathfrak{q}$, a contradiction.

So $U^{-1}(\mathfrak{p}'B)$ is a proper ideal of $U^{-1}B$, and it lies in a maximal ideal $\mathfrak{n}$. By @thm:lclz-prime-correspondence, the preimage $\mathfrak{q}'$ of $\mathfrak{n}$ in $B$ is a prime that contains $\mathfrak{p}'B$ and misses $U$. Since $\mathfrak{q}'$ misses $B \setminus \mathfrak{q}$, we get $\mathfrak{q}' \subseteq \mathfrak{q}$. Since it misses $A \setminus \mathfrak{p}'$, we get $\mathfrak{q}' \cap A \subseteq \mathfrak{p}'$. And $\mathfrak{p}' \subseteq \mathfrak{p}'B \cap A \subseteq \mathfrak{q}' \cap A$. So $\mathfrak{q}' \cap A = \mathfrak{p}'$.
:::

::: lean thm:intx-going-down
:::

As with going up, the theorem lifts a whole chain, now from the top down (@fig:intx-going-down). In $\mathbb{Z}[x] \subseteq \mathbb{Z}[i][x]$ the base $\mathbb{Z}[x]$ is a unique factorization domain, so it is integrally closed by @prop:intx-ufd-normal. Start from $(x, 2 + i)$ over $(x, 5)$, and go down along $(5) \subset (x, 5)$. Both $(2 + i)$ and $(2 - i)$ lie over $(5)$, since $\mathbb{Z}[i][x]/(2 \pm i) \cong \mathbb{F}_5[x]$. Only $(2 + i)$ lies inside $(x, 2 + i)$, since $2 - i$ is not a multiple of $2 + i$ in $\mathbb{Z}[i]$. So the theorem has to pick among the primes over $\mathfrak{p}'$, and the proof does so by the set $U$.

::: figure fig:intx-going-down {fig=a7-intx-going-down width=0.8}
Going down in $\mathbb{Z}[x] \subseteq \mathbb{Z}[i][x]$. The chain $(0) \subset (5) \subset (x, 5)$ is lifted from the top prime $(x, 2 + i)$ downward. The prime $(2 - i)$ also lies over $(5)$, but it is not inside $(x, 2 + i)$, so it is crossed out.
:::

## When going down fails

Without an integrally closed base, a prime of $B$ can sit over $\mathfrak{p}$ with no prime below it over $\mathfrak{p}'$. The standard example glues two lines of the plane. Let $B = k[x, y]$ and let $A$ be the ring of the $f \in B$ with $f(0, y) = f(1, y)$. Then $x$ is a root of $T^2 - T - (x^2 - x)$ with $x^2 - x \in A$, so $B = A[x]$ is integral over $A$. Its spectrum is the plane with the line $x = 0$ glued to the line $x = 1$ (@fig:intx-counterexample). The origin and the point $(1, 0)$ become one point of $\operatorname{Spec} A$. The line $x + y = 1$ passes through $(1, 0)$ but not through the origin. Over the glued point, it has a branch only at $(1, 0)$. So going down from $(x - 1, y)$ to the prime of this line works, while from $(x, y)$ it fails. @exr:intx-going-down-fails proves this.

::: figure fig:intx-counterexample {fig=a7-intx-counterexample width=0.7}
Going down fails for $A \subseteq k[x, y]$, where $A$ glues the line $x = 0$ to the line $x = 1$. The origin $\mathfrak{q} = (x, y)$ and the point $(1, 0)$ lie over the same prime of $A$. The line $x + y = 1$ gives a smaller prime of $A$. The only prime of $k[x, y]$ over it is $(x + y - 1)$, whose line passes through $(1, 0)$ and misses the origin.
:::

The base ring $A$ is not integrally closed: $x = (x^3 - x^2)/(x^2 - x)$ lies in its field of fractions and is integral, but $x \notin A$.

The ring $B$ must be a domain too. Let $A = k[x]$ and $B = k[x, y]/(xy, y^2 - y) \cong k[x] \times k$. The prime $(x, y - 1)$ lies over $(x)$ and contains no other prime, so no prime over $(0)$ lies below it.

@fig:intx-map collects the results of this section and the three before it. Finite algebras are integral, and integral extensions have lying over, going up and incomparability. Going down needs more.

::: figure fig:intx-map {fig=a7-intx-map width=0.9}
The results of the chapter so far. A finite algebra is integral, and an integral algebra that is finitely generated is finite. Integral extensions have lying over, going up and incomparability, so they keep the dimension. Going down also needs an integrally closed base and a domain on top.
:::

::: check chk:intx-going-down
1. Find the primes of $\mathbb{Z}[i][x]$ over $(5)$ that lie inside $(x - 2, 2 - i)$.
2. In the proof, why does $U$ not contain $0$?
3. Is $\mathbb{Z} \subseteq \mathbb{Z}[\sqrt{-3}]$ covered by @thm:intx-going-down? Check going down for it directly.
:::
