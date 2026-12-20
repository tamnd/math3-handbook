---
title: Several variables
---

The circle $x^2 + y^2 = 1$, the curve $y^2 = x^3$ and the plane $x + y + z = 0$ are given by polynomials in two or three variables. This section builds the rings of such polynomials from the ring of polynomials in one variable, and it shows the first big difference from $F[x]$: an ideal that needs two generators.

## Polynomials in two variables

Let $R$ be a commutative ring. The ring $R[x]$ is again a commutative ring, so it has its own polynomial ring. The **polynomial ring in several variables** is built in this way:
$$ R[x, y] = (R[x])[y] , \qquad R[x_1, \dots, x_n] = (R[x_1, \dots, x_{n-1}])[x_n] . $$
An element of $R[x, y]$ is a polynomial in $y$ whose coefficients are polynomials in $x$. Multiply out, and it is a finite sum
$$ f = \sum_{i, j} a_{ij} x^i y^j , \qquad a_{ij} \in R , $$
with unique coefficients $a_{ij}$. The products $x^i y^j$ are the monomials. The total degree of $x^i y^j$ is $i + j$, and the total degree of $f \neq 0$ is the largest total degree of a monomial with $a_{ij} \neq 0$. For example, $x^3 y + 2xy^2 - 5$ has total degree $4$. @fig:pring-monomials draws the monomials as points of the plane.

We could also build $(R[y])[x]$, with polynomials in $x$ whose coefficients are polynomials in $y$. The two rings are the same set of finite sums $\sum a_{ij} x^i y^j$ with the same operations, so the order of the variables does not matter. In the language of @prop:pring-universal, the homomorphism $(R[x])[y] \to (R[y])[x]$ that is the identity on $R$ and sends $x$ to $x$ and $y$ to $y$ has an inverse of the same kind.

::: figure fig:pring-monomials {fig=a4-pring-monomials width=0.6}
The monomials $x^i y^j$ in two variables as the points $(i, j)$ of the plane. The monomials of total degree at most $4$ fill a triangle of $15$ points. The points on each slanting line have the same total degree, from $0$ at the corner to $4$ on the long side.
:::

@fig:pring-monomials shows the monomials as points of the plane. There are $d + 1$ monomials of total degree exactly $d$ in two variables, and $\binom{d + 2}{2}$ of total degree at most $d$. In $n$ variables the monomials are the points of $\{0, 1, 2, \dots\}^n$.

The universal property passes to several variables, one variable at a time. A homomorphism $\varphi : R \to S$ to a commutative ring and elements $s_1, \dots, s_n$ of $S$ give exactly one homomorphism $R[x_1, \dots, x_n] \to S$ that extends $\varphi$ and sends $x_i$ to $s_i$. Evaluation at a point $(c_1, \dots, c_n)$ of $R^n$ is the case $S = R$.

## Domains and units

::: proposition prop:pring-several-domain (Several variables over a domain)
Let $R$ be a domain. Then $R[x_1, \dots, x_n]$ is a domain, and its units are the units of $R$.
:::

::: proof
By induction on $n$. The case $n = 1$ is @prop:pring-degree and @prop:pring-units. The ring $R[x_1, \dots, x_n]$ is the polynomial ring in $x_n$ over $R[x_1, \dots, x_{n-1}]$, which is a domain with the units of $R$, by induction. The case $n = 1$ applied to this ring gives the claim.
:::

::: lean prop:pring-several-domain
:::

Over a domain the total degree of a product is the sum of the total degrees. Write $f = f_d + (\text{terms of lower total degree})$, where $f_d$ is the sum of the terms of total degree $d = \deg f$, and the same for $g$ with $g_e$. The terms of total degree $d + e$ in $fg$ are $f_d g_e$, and $f_d g_e \neq 0$ since $R[x, y]$ is a domain.

## An ideal that is not principal

In $F[x]$ every ideal is principal (@cor:ufd-polynomial-field). One more variable is enough to lose this.

::: proposition prop:pring-not-principal (The ideal (x, y) is not principal)
Let $F$ be a field. The ideal $(x, y)$ of $F[x, y]$ is the set of the polynomials with constant term $0$. It is maximal, and it is not principal.
:::

::: proof
Every element $xg + yh$ of $(x, y)$ has constant term $0$. Conversely, in a polynomial with constant term $0$, every monomial has $x$ or $y$ as a factor. So it lies in $(x, y)$. This set is the kernel of evaluation at $(0, 0)$, which is onto $F$. So $F[x, y]/(x, y) \cong F$ is a field, and $(x, y)$ is maximal by @thm:rquo-prime-maximal.

Let $(x, y) = (h)$. Then $h$ divides $x$, say $x = hk$. The total degrees give $\deg h + \deg k = 1$. If $\deg h = 0$, then $h$ is a nonzero constant, so it is a unit, and $(h) = F[x, y]$. But $1$ has constant term $1$, so $1 \notin (x, y)$. If $\deg h = 1$, then $k$ is a nonzero constant and $h = k^{-1}x$. Then $h$ divides $y$, say $y = k^{-1}x \, l$. Put $x = 0$: this gives $y = 0$ in $F[y]$, which is false. So no such $h$ exists.
:::

::: lean prop:pring-not-principal
:::

@fig:pring-not-principal shows the ideal $(x, y)$ in the picture of monomials. Every point except the corner $(0, 0)$ is a monomial of the ideal. The multiples of $x$ fill the columns to the right of the axis $i = 0$, the multiples of $y$ fill the rows above the axis $j = 0$, and the two sets together cover the rest. The principal ideal $(x)$ holds only the monomials of one shifted copy of the quadrant, and so does $(y)$. Neither copy covers both axes.

::: figure fig:pring-not-principal {fig=a4-pring-not-principal width=0.85}
Left: the monomials of the ideal $(x, y)$ in $F[x, y]$, all points except the corner. The multiples of $x$ have $i \geq 1$, the multiples of $y$ have $j \geq 1$, and the two shaded regions overlap in the quadrant $i, j \geq 1$. Right: the monomials of the principal ideal $(x)$, one shifted quadrant, which misses the points $(0, j)$.
:::

The same proof shows that $(2, x)$ is not principal in $\mathbb{Z}[x]$ (@exr:pring-two-x). Here the prime $2$ plays the part of the second variable. Both $F[x, y]$ and $\mathbb{Z}[x]$ are domains of the same kind: they are not PIDs, but @sec:pring-ufd shows that they are UFDs.

::: example ex:pring-several (Ideals and quotients in two variables)
1. The ideal $(y - x^2)$ of $\mathbb{R}[x, y]$ is the kernel of the map $\mathbb{R}[x, y] \to \mathbb{R}[x]$ that is the identity on $\mathbb{R}[x]$ and sends $y$ to $x^2$. To see this, divide by $y - x^2$ as a monic polynomial in $y$ over $\mathbb{R}[x]$ (@thm:pring-division). The remainder is a polynomial in $x$, and it is zero when $f(x, x^2) = 0$. So $\mathbb{R}[x, y]/(y - x^2) \cong \mathbb{R}[x]$. Geometrically, the polynomial functions on the parabola $y = x^2$ are the polynomials in $x$.
2. The ideal $(x - a, y - b)$ is the kernel of evaluation at $(a, b)$, by the same division twice. So it is maximal. These are the points of the plane, read as ideals.
:::

::: check chk:pring-several
1. Write $(x + y)^3 - (x - y)^3$ as a sum of monomials, and give its total degree.
2. How many monomials of total degree exactly $3$ are there in three variables?
3. Is $x^2 + xy$ in the ideal $(x, y)$? Is $1 + xy$?
:::
