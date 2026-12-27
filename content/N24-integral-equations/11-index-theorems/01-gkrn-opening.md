---
title: A curve and a number
---

Let $a(z) = z^2 + \frac12 z$ on the unit circle $\mathbb{T}$. The Toeplitz operator $T(a)$ of @sec:tplz-toeplitz multiplies the functions of the Hardy space $H^2$ by $a$. Its matrix has the entry 1 on the second diagonal below the main diagonal, the entry $\frac12$ on the first one, and 0 at all other places. For a number $\lambda$ we ask two questions about the operator $T(a) - \lambda = T(a - \lambda)$. How many independent null vectors does it have? How many independent conditions must $g$ satisfy if $(T(a) - \lambda) f = g$ has a solution? A picture answers both questions.

## Null vectors in three regions

As $z$ goes once around the circle, $a(z)$ runs along the closed curve of @fig:gkrn-regions. The curve goes twice around 0. It goes once around each point of an outer band, and not at all around the points outside.

::: figure fig:gkrn-regions {fig=n24-gkrn-regions width=0.62}
The curve $a(\mathbb{T})$ for $a(z) = z^2 + \frac12 z$. The large numbers 2, 1 and 0 say how often the curve goes around the points of a region. The five dots are the values of $\lambda$ in @ex:gkrn-opening.
:::

::: example ex:gkrn-opening (Null vectors for z² + z/2)
*No null vector.* If $(a - \lambda) f = 0$ with $f \in H^2$, then $f = 0$ almost everywhere, because the polynomial $a - \lambda$ has at most two zeros. So $T(a) - \lambda$ has no null vector, for each $\lambda$.

*The conditions.* Let $\lambda$ be a point that is not on the curve. Then $|a - \lambda| \ge \delta > 0$ on $\mathbb{T}$. So $\lVert (a - \lambda) f \rVert_2 \ge \delta \lVert f \rVert_2$, and the range of $T(a) - \lambda$ is closed. By @prop:hilb-perp-perp it consists of all $g$ that are orthogonal to the null vectors of the adjoint operator $T(\overline{a} - \overline{\lambda})$ (@eq:tplz-adjoint). So the number of independent conditions is the number of independent null vectors of the adjoint operator. On the coefficients $g_0, g_1, \dots$ this operator acts by
$$ g_j \; \longmapsto \; -\overline{\lambda} \, g_j + \tfrac12 g_{j+1} + g_{j+2} . $$ {#eq:gkrn-opening-adjoint}
If $w$ is a zero of $a - \lambda$ with $|w| < 1$, then $g_j = \overline{w}^{\,j}$ is a null vector, because the right side is $\overline{w}^{\,j} \, \overline{(a(w) - \lambda)} = 0$. It belongs to the function
$$ k_w(z) = \sum_{j \ge 0} \overline{w}^{\,j} z^j = \frac{1}{1 - \overline{w} z} . $$ {#eq:gkrn-opening-kernel}
A zero with $|w| > 1$ gives a sequence that grows, and this is not in $\ell^2$. All solutions of the difference equation $\frac12 g_{j+1} + g_{j+2} = \overline{\lambda} g_j$ are combinations of the two powers. If $w_1 = w_2 = w$, the second solution is $j \overline{w}^{\,j-1}$. So the number of null vectors of the adjoint operator is the number of zeros of $z^2 + \frac12 z - \lambda$ in the open unit disc.

*Five points.* A program compares this with the turns of the curve.

| $\lambda$ | zeros of $a - \lambda$ | turns of the curve | null vectors of $T(a) - \lambda$ | null vectors of the adjoint |
| --- | --- | --- | --- | --- |
| $0$ | $0$ and $-0.5$ | 2 | 0 | 2 |
| $-\frac12$ | $-0.25 \pm 0.6614i$ | 2 | 0 | 2 |
| $i$ | $0.4795 + 0.6854i$ and $-0.9795 - 0.6854i$ | 1 | 0 | 1 |
| $1$ | $0.7808$ and $-1.2808$ | 1 | 0 | 1 |
| $2$ | $1.1861$ and $-1.6861$ | 0 | 0 | 0 |

The last three columns come from the functions `Winding` and `Nullity` of `examples/N24/index`.
:::

In each row the number of null vectors minus the number of conditions is *minus* the number of turns. For a polynomial the reason is the argument principle (@thm:argp-argument-principle). The number of turns around $\lambda$ is the number of zeros of $a - \lambda$ in the disc. For a general continuous symbol there are no zeros in a disc to count, because the symbol lives only on the circle. The curve still has turns. This chapter shows that they give the same difference.

## How a program counts null vectors

A null vector is an infinite sequence, and a program sees only finitely many entries. Let $M$ be the matrix with the first $n$ columns of $T(a) - \lambda$. All entries below row $n + 2$ are 0 in these columns, so we keep $n + 2$ rows. Then $\lVert M x \rVert$ is the norm of $(T(a) - \lambda) f$ for the polynomial $f$ with the coefficients $x$, without an error. A null vector with small late coefficients gives, after a cut, a vector $x$ with $\lVert Mx \rVert < \varepsilon \lVert x \rVert$.

So the program counts the dimension of the largest space on which $\lVert Mx \rVert < \varepsilon \lVert x \rVert$ for $x \ne 0$. This is the number of negative eigenvalues of $M^* M - \varepsilon^2 I$. Elimination without row exchanges writes this matrix as $L D L^*$ with a diagonal matrix $D$. Since $L$ is invertible, the count is the number of negative entries of $D$, the pivots.

```go file=examples/N24/index/index.go region=pivots
count := 0
for c := range g {
    g[c][c] -= complex(tol*tol, 0)
}
for c := range g {
    if real(g[c][c]) < 0 {
        count++
    }
    for i := c + 1; i < len(g); i++ {
        f := g[i][c] / g[c][c]
        for j := c; j < len(g); j++ {
            g[i][j] -= f * g[c][j]
        }
    }
}
return count
```

Here `g` is the matrix $M^* M$ and `tol` is $\varepsilon$. The table was made with $n = 60$ and $\varepsilon = 10^{-3}$.

Is the count correct? Let $d$ be the dimension of the null space $N$, and let $\lVert (T(a) - \lambda) f \rVert \ge \delta \lVert f \rVert$ for all $f$ orthogonal to $N$. If $\varepsilon \le \delta$, a space of dimension $d + 1$ contains such an $f \ne 0$, so the count is at most $d$. For large $n$ the cut null vectors span a space of dimension $d$ with small $\lVert Mx \rVert$, and the count is $d$. A number $\delta > 0$ exists exactly when the range is closed. On the curve itself there is no such $\delta$, and the count depends on $\varepsilon$ and $n$.

## Signs

The difference in the table is the index of N7. For a Fredholm operator $A$ it is
$$ \operatorname{ind} A = \dim \ker A - \operatorname{codim} \operatorname{ran} A $$ {#eq:gkrn-index}
(@def:fred-operator, @def:fred-index). The volume has three families of operators with an index, and each one has a formula with a winding number. Two formulas have a minus sign and one has a plus sign.

::: remark rem:gkrn-signs (Three formulas and their signs)
Curves run in the positive direction, $\omega$ runs from $-\infty$ to $\infty$, and wind is the winding number around 0 (@def:rhpr-index).

| operator | index | example |
| --- | --- | --- |
| $T(a)$ on $H^2$ | $-\operatorname{wind} a$ | $T(z)$ is the right shift, with the index $-1$ |
| $W_\sigma$ on $L^2(0, \infty)$ | $-\operatorname{wind} \sigma$ | $\sigma = \frac{\omega - i}{\omega + i}$ gives the index $-1$ |
| $aI + bS$ on $L^2(\Gamma)$ | $+\operatorname{wind} \frac{a - b}{a + b}$ | $a = 1 + t$, $b = 1 - t$ gives $\frac{a-b}{a+b} = t$ and the index $1$ |

The rule behind all three signs is one fact. The operator that multiplies the powers $1, z, z^2, \dots$ by $z$ loses the constant functions, so its index is $-1$. In the third row the quotient has the coefficient of the *other* half in the numerator, the half with the negative powers. With $\frac{a+b}{a-b}$ the sign would be minus as well.
:::

In this chapter the letter $S$ is the singular Cauchy operator, as in Chapters 6 to 8. The right shift is written $T(z)$, and the left shift is $T(z^{-1})$ (@ex:tplz-shifts).

The next section replaces the two numbers in @eq:gkrn-index by one property: the operator has an inverse up to compact operators. @sec:gkrn-commute shows that Toeplitz operators with continuous symbols multiply like their symbols, up to compact operators. @sec:gkrn-gohberg-krein joins the two parts and proves the formula in the first row. The other rows are in @sec:gkrn-half-line and @sec:gkrn-noether.

::: check chk:gkrn-opening
1. Find the turns of the curve $a(\mathbb{T})$ around $\lambda = -\frac34$, and the zeros of $a - \lambda$ in the unit disc.
2. The point $\lambda = \frac12$ is $a(-1)$. The sequence $(-1)^j$ satisfies the difference equation of the adjoint operator. Why is it not a null vector in $H^2$?
3. Let $a^*(z) = \overline{a(z)}$. How many null vectors and how many conditions does $T(a^*)$ have?
:::
