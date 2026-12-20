---
title: Basis expansions
---

The fuel economy falls fast with the horsepower for small engines and slowly for large ones. A straight line cannot follow this. A curve can, and many curves are linear models in disguise.

::: definition def:linm-basis-expansion (Basis expansion)
Let $h_1, \ldots, h_M$ be fixed functions of the predictors. A **basis expansion** models the response as $f(x) = \sum_{j=1}^{M} \beta_j h_j(x)$. Its design matrix has the entry $h_j(x_i)$ in row $i$ and column $j$, and the model is a linear regression model in $\beta$.
:::

The functions $h_j$ can be curved, but $f$ depends linearly on $\beta$. So the estimator, the hat matrix, the residuals and the tests of P2 all apply without change. The work is to choose a good basis, one that fits the data with few functions and gives a well conditioned design.

## Polynomials

The simplest basis is $1, x, x^2, \ldots, x^d$. Its design is the [[vandermonde-matrix|Vandermonde matrix]] of C1 (@def:itp-vandermonde), with $n$ rows and $d + 1$ columns. @fig:linm-polynomial fits the fuel economy against the horsepower by polynomials of degree 1, 2, 5 and 10.

::: figure fig:linm-polynomial {fig=c5-linm-polynomial width=0.85}
Polynomial fits of the fuel economy against the horsepower, of degree 1, 2, 5 and 10. The line misses the bend: it lies below the cars at both ends and above them in the middle. The other three curves stay within 1.5 miles per gallon of each other from 80 to 180 horsepower. At the ends, where there are few cars, they part: at 46 horsepower they give 38.1, 35.0 and 32.7 miles per gallon.
:::

The table gives the residual sum of squares, $R^2$ and the condition number of each design. The raw column uses the horsepower itself, from 46 to 230. The mapped column uses $t = (2\,\text{hp} - 276)/184$, which maps $[46, 230]$ onto $[-1, 1]$. The fitted values are the same for both designs, because the powers of $t$ and of hp span the same space.

| degree | RSS | $R^2$ | $\kappa_2$, raw | $\kappa_2$, mapped |
| --- | --- | --- | --- | --- |
| 1 | 9385.9 | 0.6060 | $3.22 \cdot 10^{2}$ | 2.77 |
| 2 | 7442.0 | 0.6876 | $1.29 \cdot 10^{5}$ | 5.60 |
| 3 | 7426.4 | 0.6882 | $5.53 \cdot 10^{7}$ | 10.9 |
| 4 | 7399.5 | 0.6893 | $2.73 \cdot 10^{10}$ | 27.4 |
| 5 | 7223.4 | 0.6967 | $1.32 \cdot 10^{13}$ | 56.7 |
| 6 | 7150.3 | 0.6998 | $6.86 \cdot 10^{15}$ | 140 |
| 7 | 7086.6 | 0.7025 | $3.88 \cdot 10^{18}$ | 311 |
| 8 | 7081.9 | 0.7027 | $2.30 \cdot 10^{21}$ | 783 |
| 9 | 7066.6 | 0.7033 | $1.26 \cdot 10^{24}$ | 1660 |
| 10 | 7059.7 | 0.7036 | $7.01 \cdot 10^{26}$ | 4098 |

The step from degree 1 to degree 2 removes a fifth of the residual sum of squares. The steps after it remove little. The raw condition numbers cannot come from a computation in double precision, since past $1/u$ the computed smallest singular value is noise. The package computes them from the exact Gram matrix in rational arithmetic, with the extreme eigenvalues found by power iteration in high precision. @fig:linm-condition plots both columns.

::: figure fig:linm-condition {fig=c5-linm-condition width=0.85}
The condition number of the polynomial design against the degree $d$, on a scale of powers of ten. The raw powers of the horsepower rise on a straight line, from 322 at $d = 1$ to $7.0 \cdot 10^{26}$ at $d = 10$, and pass $1/u = 2^{53} \approx 9.0 \cdot 10^{15}$ (dashed) between $d = 6$ and $d = 7$. With the horsepower mapped onto $[-1, 1]$, the condition number rises slowly, from 2.77 to about 4100.
:::

The raw condition number grows by a factor near 500 per degree, and the next proposition explains why.

::: proposition prop:linm-vandermonde (The condition of a Vandermonde design)
Let $V \in \mathbb{R}^{n \times (d + 1)}$ have the entries $v_{ij} = x_i^{\,j}$ for $j = 0, \ldots, d$, at $n \ge d + 1$ distinct points $x_i$.

1. If $\lvert x_i \rvert \ge m \ge 1$ for all $i$, then $\kappa_2(V) \ge m^d$.
2. If $x_i \in [-1, 1]$ for all $i$ and $d \ge 1$, then $\kappa_2(V) \ge 2^{d - 1}$.
:::

::: proof
The matrix $V$ has rank $d + 1$, since a nonzero polynomial of degree at most $d$ has at most $d$ roots. For every unit vector $z$, $\sigma_{\min} \le \lVert V z \rVert \le \sigma_{\max}$, and the same holds for $\lVert Vz \rVert/\lVert z \rVert$ for every $z \ne 0$.

1. The last column $V e_d$ has the entries $x_i^{\,d}$, so $\sigma_{\max} \ge \lVert V e_d \rVert \ge \sqrt{n}\, m^d$. The first column is $\mathbf{1}$, so $\sigma_{\min} \le \lVert V e_0 \rVert = \sqrt{n}$. Divide.
2. Let $z$ hold the coefficients of the [[chebyshev-polynomial|Chebyshev polynomial]] $T_d(t) = \sum_j z_j t^j$. Its leading coefficient is $z_d = 2^{d - 1}$, so $\lVert z \rVert \ge 2^{d - 1}$, and $\lvert T_d(t) \rvert \le 1$ on $[-1, 1]$. The vector $Vz$ has the entries $T_d(x_i)$, so $\lVert V z \rVert \le \sqrt{n}$. So $\sigma_{\min} \le \sqrt{n}/2^{d - 1}$, and $\sigma_{\max} \ge \lVert V e_0 \rVert = \sqrt{n}$. Divide.
:::

For the cars, $m = 46$ in part 1, so $\kappa_2 \ge 46^d$, which is $2.1 \cdot 10^{3}$ at $d = 2$ and $4.2 \cdot 10^{16}$ at $d = 10$. The true values are larger, since the columns $x^j$ for large $j$ are nearly parallel. The mapping of the predictor onto $[-1, 1]$ is the cure that @thm:linm-centring suggests: it centres and scales. Part 2 says that even then the monomials grow worse at least as fast as $2^{d - 1}$, which is 512 at $d = 10$. Orthogonal polynomials, as the Chebyshev or the Legendre polynomials, remove most of the rest.

The condition number is not the only trouble. A polynomial is one formula over the whole range, so a car at one end changes the curve at the other end. Only 20 of the 392 cars have 60 horsepower or less, and there the curves of @fig:linm-polynomial disagree by up to 5.4 miles per gallon. A better basis is local.

## Splines

Fix knots $a < \xi_1 < \cdots < \xi_K < b$ in the range of the predictor. A piecewise linear fit with a bend at each knot uses the functions $1$, $x$ and the hinges $(x - \xi_j)_+$, where $(t)_+ = \max(t, 0)$. The same idea with polynomial pieces gives splines.

::: definition def:linm-regression-spline (Regression spline)
Let $a < \xi_1 < \cdots < \xi_K < b$ be knots, put $\xi_0 = a$ and $\xi_{K+1} = b$, and let $k \ge 1$. A spline of degree $k$ with these knots is a function on $[a, b]$ that is a polynomial of degree at most $k$ on each interval $[\xi_j, \xi_{j+1}]$ and has $k - 1$ continuous derivatives at each knot. A **regression spline** is a spline fitted to data by least squares, with the knots fixed in advance.
:::

For $k = 3$ these are the [[cubic-spline|cubic splines]] of C1 (@def:itp-spline). C1 put a knot at each data point and made the spline pass through the data. A regression spline has few knots and smooths the data, and its coefficients come from a linear model.

::: proposition prop:linm-spline-dimension (The dimension of a spline space)
The splines of degree $k$ with the knots $\xi_1 < \cdots < \xi_K$ in $(a, b)$ form a vector space of dimension $k + 1 + K$. The functions
$$ 1, \ x, \ \ldots, \ x^k, \ (x - \xi_1)_+^k, \ \ldots, \ (x - \xi_K)_+^k $$ {#eq:linm-truncated-power}
are a basis, the truncated power basis.
:::

::: proof
Each function of @eq:linm-truncated-power is a spline. For $(x - \xi_j)_+^k$, the left piece is 0 and the right piece is $(x - \xi_j)^k$, and both have the derivatives $0$ of orders $0, \ldots, k - 1$ at $\xi_j$.

Let $s$ be a spline, and let $p_j$ be its polynomial on $[\xi_j, \xi_{j+1}]$. The polynomial $q = p_j - p_{j-1}$ has degree at most $k$, and $q$ and its first $k - 1$ derivatives vanish at $\xi_j$. By Taylor's formula at $\xi_j$, $q = c_j (x - \xi_j)^k$ with $c_j = q^{(k)}(\xi_j)/k!$. On $[\xi_j, \xi_{j+1}]$ the function $p_0 + \sum_{l=1}^{K} c_l (x - \xi_l)_+^k$ equals $p_0 + \sum_{l \le j} (p_l - p_{l-1}) = p_j$. So $s$ is in the span.

Suppose $\sum_{i=0}^{k} a_i x^i + \sum_{j=1}^{K} c_j (x - \xi_j)_+^k = 0$ on $[a, b]$. On $[a, \xi_1]$ the hinges vanish, so the polynomial vanishes on an interval and all $a_i = 0$. On $[\xi_1, \xi_2]$ we are left with $c_1 (x - \xi_1)^k = 0$, so $c_1 = 0$. Going on from knot to knot gives $c_j = 0$ for all $j$.
:::

A cubic spline with 3 knots so has 7 coefficients, as many as a polynomial of degree 6. But the truncated power basis is as badly conditioned as the monomials, because its functions are powers of large numbers. With the knots below, its design for the cars has $\kappa_2 = 1.0 \cdot 10^{9}$.

## The B-spline basis

The **B-spline basis** spans the same space with functions that are local, nonnegative and well conditioned. Repeat each end $k + 1$ times to get the knot sequence
$$ t_0 = \cdots = t_k = a < t_{k+1} = \xi_1 < \cdots < t_{k+K} = \xi_K < b = t_{k+K+1} = \cdots = t_{2k+K+1} . $$
The B-splines of degree 0 are the indicators $B_{j,0}(x) = 1$ for $t_j \le x < t_{j+1}$ and $0$ otherwise. Then for $d = 1, \ldots, k$,
$$ B_{j,d}(x) = \frac{x - t_j}{t_{j+d} - t_j}\, B_{j,d-1}(x) + \frac{t_{j+d+1} - x}{t_{j+d+1} - t_{j+1}}\, B_{j+1,d-1}(x) , $$ {#eq:linm-cox-de-boor}
where a term with a zero denominator is left out. This is the recursion of Cox and de Boor. It gives $K + k + 1$ functions $B_{0,k}, \ldots, B_{K+k,k}$ of degree $k$. They have these properties [@deboor1978]:

- each $B_{j,k}$ is a spline of degree $k$ with the knots $\xi_1, \ldots, \xi_K$;
- $B_{j,k} \ge 0$, and $B_{j,k}$ vanishes outside $[t_j, t_{j+k+1}]$, at most $k + 1$ intervals between knots;
- $\sum_j B_{j,k}(x) = 1$ for every $x$ in $[a, b]$.

So the $K + k + 1$ functions lie in the space of @prop:linm-spline-dimension, which has the same dimension. @exr:linm-bases-same shows that they are independent, so they are a basis. @fig:linm-spline-basis shows the cubic B-splines for the knots of the cars.

::: figure fig:linm-spline-basis {fig=c5-linm-spline-basis width=0.85}
The seven cubic B-splines on $[46, 230]$ with the interior knots 75, 93 and 125, the sample quartiles of the horsepower. Dashed lines mark the five distinct knots. The first function is 1 at the left end and the last is 1 at the right end. Each of the others rises from 0 and falls back to 0 over at most four intervals between knots. At every point the seven values add up to 1.
:::

::: algorithm alg:linm-bspline (B-splines by the recursion of Cox and de Boor)
**Input:** the degree $k$, a knot sequence $t_0 \le \cdots \le t_N$ with each end repeated $k + 1$ times, and a point $x$ in $[t_0, t_N]$.

1. For each $j < N$, set $B_j = 1$ if $t_j \le x < t_{j+1}$ and $B_j = 0$ otherwise. If $x = t_N$, set $B_j = 1$ for the last interval of positive length instead.
2. For $d = 1, \ldots, k$ and $j = 0, \ldots, N - d - 1$, replace $B_j$ by the right side of @eq:linm-cox-de-boor.
3. Return $B_0, \ldots, B_{N-k-1}$.

**Output:** the values $B_{j,k}(x)$ of the $N - k$ B-splines. The cost is $O(Nk)$.
:::

Step 2 can overwrite $B_j$ in place, because the new $B_j$ needs only the old $B_j$ and $B_{j+1}$.

```go file=examples/C5/linmodel/linmodel.go region=bspline
nb := len(t) - 1 // the B-splines of degree 0, one for each interval [t_j, t_(j+1))
B := make([]float64, nb)
last := len(t) - 1
for t[last-1] == t[last] {
    last--
}
for j := 0; j < nb; j++ {
    if (t[j] <= x && x < t[j+1]) || (x == t[len(t)-1] && j == last-1) {
        B[j] = 1
    }
}
for d := 1; d <= k; d++ { // B_(j,d) = w_(j,d) B_(j,d-1) + (1 - w_(j+1,d)) B_(j+1,d-1)
    for j := 0; j < nb-d; j++ {
        v := 0.0
        if t[j+d] > t[j] {
            v += (x - t[j]) / (t[j+d] - t[j]) * B[j]
        }
        if t[j+d+1] > t[j+1] {
            v += (t[j+d+1] - x) / (t[j+d+1] - t[j+1]) * B[j+1]
        }
        B[j] = v
    }
}
```

## A spline for the cars

Put the interior knots at the sample quartiles 75, 93 and 125 of the horsepower (@def:desc-sample-quantile), with $a = 46$ and $b = 230$. The design of the seven cubic B-splines has $\kappa_2 = 9.16$, against $1.0 \cdot 10^{9}$ for the truncated power basis. The two fits have the same fitted values to $3.5 \cdot 10^{-13}$, and the test `TestBSpline` checks this and the sum 1. @fig:linm-spline-fit shows the fit.

::: figure fig:linm-spline-fit {fig=c5-linm-spline-fit width=0.85}
The cubic regression spline of the fuel economy against the horsepower, with the knots 75, 93 and 125 (dashed). It has a top of 35.2 miles per gallon near 55 horsepower, falls fast to 21.8 at 100, then slowly to a bottom of 12.3 near 198, and ends at 14.4 at 230. The dashed straight line lies below the curve at both ends and above it in the middle.
:::

The spline has $\mathrm{RSS} = 7096.9$ and $R^2 = 0.702$ with 7 coefficients. The polynomial of degree 6, with 7 coefficients as well, has $\mathrm{RSS} = 7150.3$. The spline is a linear model, so the F test of P2 compares it with the models inside its space (@thm:nlm-f-test). The line is inside it, and
$$ F = \frac{(9385.9 - 7096.9)/5}{7096.9/385} = 24.8 $$
on $(5, 385)$ degrees of freedom, far above the 5 percent point 2.24. The quadratic is inside it too, and $F = 4.68$ on $(4, 385)$, against the 5 percent point 2.40. So the data ask for more than a parabola. The low end is still uncertain, with 20 cars below 60 horsepower, and the rise after 198 rests on the 11 cars with more horsepower.

::: check chk:linm-basis
1. How many coefficients has a cubic regression spline with 4 interior knots?
2. Why is a regression spline a linear model, though its curve is not a line?
3. Which B-splines of degree 3 can be nonzero at a point $x$ with $t_5 < x < t_6$?
:::
