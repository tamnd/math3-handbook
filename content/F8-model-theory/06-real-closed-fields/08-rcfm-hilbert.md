---
title: Hilbert's seventeenth problem
---

A polynomial that is a sum of squares of polynomials is never negative. The converse is false in two variables, and Hilbert asked in his seventeenth problem if squares of rational functions are enough. Artin answered yes in 1927. With Tarski's theorem the answer takes a few lines.

## The answer of Artin

::: theorem thm:rcfm-hilbert (Artin)
Let $R$ be a real closed field, and let $f \in R[x_1, \dots, x_n]$ satisfy $f(a) \geq 0$ for all $a \in R^n$. Then $f$ is a sum of squares in the field $R(x_1, \dots, x_n)$ of rational functions. If $R = \mathbb{R}$ and $f$ has rational coefficients, then $f$ is a sum of squares in $\mathbb{Q}(x_1, \dots, x_n)$.
:::

::: proof
Let $K = R(x_1, \dots, x_n)$. It has characteristic $0$. By @cor:rcfm-positive it suffices to show $f \geq 0$ in each order of $K$. Suppose that some order $<$ of $K$ has $f < 0$. On $R$ it is the unique order of $R$ (@cor:rcfm-intermediate). Let $S$ be a real closure of $(K, <)$ (@thm:rcfm-real-closure). Then $R \subseteq S$ as ordered fields, and the elements $x_1, \dots, x_n$ of $S$ satisfy $f(x_1, \dots, x_n) < 0$. So the formula $\exists y_1 \dots \exists y_n \, f(y_1, \dots, y_n) < 0$, with the coefficients of $f$ as parameters, holds in $S$. By part 2 of @cor:rcfm-decidable we have $R \preccurlyeq S$, so it holds in $R$. This contradicts the hypothesis.

For the second statement take $K = \mathbb{Q}(x_1, \dots, x_n)$ and an order with $f < 0$. On $\mathbb{Q}$ it is the usual order, since $\mathbb{Q}$ has only one order. Multiply $f$ by a positive integer so that its coefficients are integers. Then $\exists y \, f(y) < 0$ is a sentence of $\mathcal{L}_{\mathrm{or}}$ that holds in a real closure of $(K, <)$. By part 1 of @cor:rcfm-decidable it holds in $\mathbb{R}$, which is again a contradiction.
:::

The question that the theorem answers is **Hilbert's seventeenth problem**: is each real polynomial that is nonnegative on $\mathbb{R}^n$ a sum of squares of rational functions? The proof gives no formula for the squares. It uses Zorn's lemma twice, once for the order and once for the real closure. The theorem fails for an ordered field with more than one order. In $\mathbb{Q}(\sqrt{2})$ with the usual order, the constant $\sqrt{2}$ is positive, but it is not a sum of squares, because it is negative in the other order.

## A polynomial that is not a sum of squares

::: proposition prop:rcfm-motzkin (The polynomial of Motzkin)
Let $M = x^4 y^2 + x^2 y^4 - 3 x^2 y^2 + 1$. Then $M(a, b) \geq 0$ for all $a, b$ in a real closed field, but $M$ is not a sum of squares in $\mathbb{R}[x, y]$.
:::

::: proof
We have the identity
$$ M \cdot (x^2 + y^2)^2 = x^2 y^2 (x^2 + y^2 + 1)(x^2 + y^2 - 2)^2 + (x^2 - y^2)^2 , $$
which we checked by expanding both sides with a program. The right side is $\geq 0$ everywhere. So $M(a, b) \geq 0$ if $(a, b) \neq (0, 0)$, and $M(0, 0) = 1$.

Suppose that $M = \sum_i g_i^2$ with $g_i \in \mathbb{R}[x, y]$. Let $d$ be the largest degree of the $g_i$. The part of degree $2d$ of $\sum_i g_i^2$ is the sum of the squares of the parts of degree $d$ of the $g_i$. A sum of squares of real polynomials is $0$ only if each of them is $0$, so this part is not $0$, and $2d \leq 6$. So each $g_i$ has degree at most $3$. Put $y = 0$. Then $\sum_i g_i(x, 0)^2 = M(x, 0) = 1$, and the same argument shows that each $g_i(x, 0)$ is a constant. So no $g_i$ contains a monomial $x^k$ with $k \geq 1$, and in the same way none contains $y^k$ with $k \geq 1$. The remaining monomials of degree at most $3$ are $1$, $xy$, $x^2 y$ and $x y^2$. So
$$ g_i = a_i + xy \, h_i , \qquad h_i = b_i + c_i x + d_i y . $$
In $g_i^2 = a_i^2 + 2 a_i \, xy \, h_i + x^2 y^2 h_i^2$ the monomial $x^2 y^2$ occurs only in the last term, with the coefficient $b_i^2$. So the coefficient of $x^2 y^2$ in $\sum_i g_i^2$ is $\sum_i b_i^2 \geq 0$. In $M$ it is $-3$.
:::

The identity also writes $M$ as a sum of four squares of rational functions:
$$ M = \left( \frac{x^2 y \, (x^2 + y^2 - 2)}{x^2 + y^2} \right)^2 + \left( \frac{x y^2 \, (x^2 + y^2 - 2)}{x^2 + y^2} \right)^2 + \left( \frac{x y \, (x^2 + y^2 - 2)}{x^2 + y^2} \right)^2 + \left( \frac{x^2 - y^2}{x^2 + y^2} \right)^2 . $$
This agrees with @thm:rcfm-hilbert, and the denominator vanishes only at the origin.

@fig:rcfm-motzkin shows the graph of $M$.

::: figure fig:rcfm-motzkin {fig=f8-rcfm-motzkin width=0.7}
The graph of the Motzkin polynomial $M(x, y)$ over the square $-1.5 \leq x, y \leq 1.5$, computed on a grid. It touches the plane $z = 0$ at the four points $(\pm 1, \pm 1)$, and $M(0, 0) = 1$. Dots mark the point $(0, 0, 1)$ and three of the four zeros. The zero $(1, -1)$ is hidden behind the front corner. The surface is cut off at the height $z = 2.5$, so the steep parts near the corners of the square are left out.
:::

## The number of squares

How many squares are needed? Pfister found a bound that depends only on the number of variables.

::: theorem thm:rcfm-pfister (Pfister)
Let $f \in \mathbb{R}[x_1, \dots, x_n]$ satisfy $f(a) \geq 0$ for all $a \in \mathbb{R}^n$. Then $f$ is a sum of at most $2^n$ squares in $\mathbb{R}(x_1, \dots, x_n)$.
:::

We state it without proof [@pfister1967]. The proof uses the theory of quadratic forms. For the polynomial of Motzkin, $n = 2$ and the bound is $4$, the number of squares above.

The planned volume C32 finds sums of squares of polynomials by semidefinite programs. That method can not write $M$ itself as a sum of squares of polynomials. But it can do this for $(x^2 + y^2)^2 M$, as the identity shows. The planned volume F18 studies larger structures on $\mathbb{R}$, such as the field with the exponential function. Chapter 13 gives the geometry of the definable sets of this chapter in a more general setting, the o-minimal structures.

::: check chk:rcfm-hilbert

1. Write $x^2 - 2xy + 2y^2$ and $x^4 + 1$ as sums of squares of polynomials over $\mathbb{R}$.
2. Show that $M(1, 1) = 0$, and that $(1, 1)$ is a point where $M$ has its smallest value.
3. Where does the proof of @thm:rcfm-hilbert use that $R$ is real closed, and not only an ordered field?
:::
