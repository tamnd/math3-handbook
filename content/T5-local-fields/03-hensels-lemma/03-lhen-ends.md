---
title: The coefficients at the two ends
---

A polynomial over a complete field that is large in the middle must split. This is a direct consequence of @thm:lhen-factorization, and Chapter 5 builds the extension of absolute values on it.

::: corollary cor:lhen-ends (The largest coefficient is at an end) {lean="none: the proof needs Hensel's lemma for factorizations, which Mathlib does not have"}
Let $K$ be complete, and let $f(x) = a_nx^n + \dots + a_1x + a_0 \in K[x]$ be irreducible of degree $n \geq 1$.

1. $\lVert f \rVert = \max(\lvert a_0 \rvert, \lvert a_n \rvert)$.
2. If $a_n = 1$ and $a_0 \in \mathcal{O}$, then $f(x) \in \mathcal{O}[x]$.
:::

::: proof
1. We divide $f(x)$ by a coefficient with the largest absolute value and assume $\lVert f \rVert = 1$. Suppose that $\lvert a_0 \rvert < 1$ and $\lvert a_n \rvert < 1$. Let $r$ be the smallest index with $\lvert a_r \rvert = 1$. Then $0 < r < n$, and
$$ \bar f = x^r \cdot (\bar a_nx^{n - r} + \dots + \bar a_{r + 1}x + \bar a_r) , \qquad \bar a_r \neq 0 . $$ {#eq:lhen-ends}
The two factors are coprime, because $0$ is not a root of the second. By @thm:lhen-factorization, $f(x)$ has a factor of degree $r$ in $K[x]$. This contradicts the irreducibility.
2. By part 1 all coefficients satisfy $\lvert a_i \rvert \leq \max(\lvert a_0 \rvert, 1) = 1$.
:::

@fig:lhen-ends compares the sizes of the coefficients in the two cases.

::: figure fig:lhen-ends {fig=t5-lhen-ends width=0.95}
The orders of the coefficients of two polynomials over $\mathbb{Q}_3$, with small order drawn high. Left: $x^4 + 3x^3 + 9x^2 + 3x + 3$ is irreducible, and no coefficient is higher than the larger of the two ends. Right: $3x^4 + 9x^3 + x^2 + 3x + 9$ is higher in the middle, so it splits.
:::

The left polynomial is irreducible by the argument of Eisenstein. Its reduction is $x^4$. If it were a product of two monic factors of smaller degree, both would lie in $\mathbb{Z}_3[x]$ by the multiplicative Gauss norm. Both would reduce to powers of $x$, and the constant term would be divisible by $9$. But it is $3$. The converse of the corollary is false: $x^2 - 1$ has the largest coefficients at the ends and splits.

::: example ex:lhen-middle (A quadratic polynomial that is large in the middle)
Let $f(x) = 5x^2 + x + 5$. Over $\mathbb{Q}$ it is irreducible, because its discriminant $-99$ is negative. Over $\mathbb{Q}_5$ the middle coefficient is the largest, so $f(x)$ has a root $\xi \in \mathbb{Q}_5$. The product of the two roots is $1$ and their sum is $-\frac15$. So one root has the absolute value $5$ and the other $\frac15$. Indeed $-99 \equiv 1 \pmod 5$ is a square in $\mathbb{Z}_5$. Part 1 of @cor:lhen-ends fails for $\mathbb{Q}$ with the $5$-adic absolute value, so the corollary needs a hypothesis such as completeness.
:::

In general let $f(x) = ax^2 + bx + c$ with $\lvert b \rvert > \max(\lvert a \rvert, \lvert c \rvert)$ and $ac \neq 0$. The corollary says that $f(x)$ splits over $K$. The two roots have the absolute values $\lvert c/b \rvert$ and $\lvert b/a \rvert$, which are different. This holds for a residue field of characteristic $2$ too, where a square root of $b^2 - 4ac$ is not a good way to see it. The Newton polygon of Chapter 5 extends this rule to every degree.

::: pitfall pit:lhen-ends-monic (Integral is more than an integral constant term)
Part 2 needs an irreducible polynomial. The polynomial $(x - \frac15)(x - 5) = x^2 - \frac{26}{5}x + 1$ is monic with the constant term $1$, and it is not in $\mathbb{Z}_5[x]$.
:::

::: check chk:lhen-ends
1. Show without a discriminant that $7x^2 + 3x + 14$ has two different roots in $\mathbb{Q}_7$. What are their absolute values?
2. Let $f(x)$ be monic and irreducible over a complete field $K$, and let one coefficient have absolute value greater than $1$. What do you know about $f(0)$?
3. Is $x^3 + \frac13x + 3$ irreducible over $\mathbb{Q}_3$?
:::
