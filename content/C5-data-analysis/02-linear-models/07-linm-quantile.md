---
title: Quantile regression
---

Least squares fits the mean of $y$ at each $x$. A buyer who fears a bad car wants the fuel economy that 90 percent of the cars of a given weight reach, a quantile of $y$ at each $x$. This section fits it by a loss whose minimizer is a quantile and the linear programs of C4 Chapter 5.

## The check loss

The median minimizes $\sum_i \lvert y_i - q \rvert$ (@prop:desc-median-minimizes). To reach the other quantiles we tilt the absolute value.

::: definition def:linm-check-loss (Check loss)
Let $0 < \tau < 1$. The **check loss** at the level $\tau$ is
$$ \rho_\tau(u) = u \bigl( \tau - \mathbf{1}[u < 0] \bigr) = \begin{cases} \tau u , & u \ge 0 , \\ (\tau - 1) u , & u < 0 . \end{cases} $$ {#eq:linm-check}
It is also called the pinball loss.
:::

For $\tau = 1/2$ it is $\lvert u \rvert / 2$. With $u^+ = \max(u, 0)$ and $u^- = \max(-u, 0)$, $\rho_\tau(u) = \tau u^+ + (1 - \tau) u^-$: a point above the fit costs $\tau$ per unit and a point below costs $1 - \tau$.

::: theorem thm:linm-quantile-minimizer (Quantiles minimize the check loss)
Let $y_1, \ldots, y_n$ be real, with the order statistics $y_{(1)} \le \cdots \le y_{(n)}$, let $0 < \tau < 1$, and let $f(q) = \sum_i \rho_\tau(y_i - q)$.
1. A number $q$ minimizes $f$ if and only if $\#\{i : y_i < q\} \le n\tau \le \#\{i : y_i \le q\}$.
2. The [[sample-quantile|sample quantile]] $y_{(\lceil n\tau \rceil)}$ (@def:desc-sample-quantile) minimizes $f$. If $n\tau$ is not an integer, it is the only minimizer. If $n\tau = k$ is an integer, the minimizers are the interval $[y_{(k)}, y_{(k+1)}]$.
:::

::: proof
1. Each term $q \mapsto \rho_\tau(y_i - q)$ is convex and piecewise linear, with the slope $-\tau$ for $q < y_i$ and $1 - \tau$ for $q > y_i$. So $f$ is convex, and it has one-sided derivatives everywhere. When $q$ moves to the right, the terms with $y_i \le q$ grow at the rate $1 - \tau$ and the terms with $y_i > q$ fall at the rate $\tau$. So
$$ f'_+(q) = (1 - \tau)\, \#\{y_i \le q\} - \tau\, \#\{y_i > q\} = \#\{y_i \le q\} - n\tau , $$
and in the same way $f'_-(q) = \#\{y_i < q\} - n\tau$. A convex function of one variable has a minimum at $q$ if and only if $f'_-(q) \le 0 \le f'_+(q)$, which is the condition of item 1. In the words of C4 Chapter 2, $0$ is a [[subgradient]] of $f$ at $q$.
2. Let $k = \lceil n\tau \rceil$ and $q = y_{(k)}$. At most $k - 1 < n\tau$ values are below $q$, and at least $k \ge n\tau$ values are at most $q$, so item 1 holds. If two points $q < q'$ minimize, then $f$ is constant on $[q, q']$, so $f'_+(r) = 0$ for some $r$ between them, and $n\tau = \#\{y_i \le r\}$ is an integer. If $n\tau = k$, item 1 holds exactly for the $q$ with at most $k$ values below and at least $k$ values at most $q$, which is $[y_{(k)}, y_{(k+1)}]$.
:::

For the 392 cars, the sample quantiles of the fuel economy at the levels 0.1, 0.5 and 0.9 are 14.0, 22.5 and 34.2 miles per gallon. For $\tau = 1/2$, $n\tau = 196$, so every $q$ from $y_{(196)} = 22.5$ to $y_{(197)} = 23.0$ minimizes.

## Regression quantiles

Replace the constant $q$ by a linear function $x_i^{\mathsf T} \beta$. The minimizer of
$$ F_\tau(\beta) = \sum_{i=1}^{n} \rho_\tau(y_i - x_i^{\mathsf T} \beta) $$ {#eq:linm-quantile-objective}
is the regression quantile at the level $\tau$, and to fit it is **quantile regression** [@koenker1978]. For $\tau = 1/2$ it is least absolute deviations. The objective is convex and piecewise linear, which makes it a linear program.

::: theorem thm:linm-quantile-lp (Quantile regression is a linear program)
Let $X$ be $n \times p$ of rank $p$, let $y \in \mathbb{R}^n$, and let $0 < \tau < 1$.
1. The minimum of $F_\tau$ equals the minimum of the [[linear-program|linear program]]
$$ \min_{\beta, u, v}\ \tau\, \mathbf{1}^{\mathsf T} u + (1 - \tau)\, \mathbf{1}^{\mathsf T} v \quad \text{subject to} \quad X\beta + u - v = y ,\ u \ge 0 ,\ v \ge 0 , $$ {#eq:linm-quantile-lp}
with $\beta$ free. A vector $\beta$ minimizes $F_\tau$ if and only if $(\beta, r^+, r^-)$ solves @eq:linm-quantile-lp, where $r = y - X\beta$ and the parts are taken entrywise.
2. $F_\tau$ has a minimizer $\beta$ for which $y_i = x_i^{\mathsf T} \beta$ holds for $p$ indices $i$ whose rows $x_i$ are linearly independent.
:::

::: proof
1. Let $(\beta, u, v)$ be feasible and $r = y - X\beta$. Then $u = r + v \ge r$ and $u \ge 0$, so $u \ge r^+$. In the same way $v \ge r^-$. So the objective is at least $\tau \mathbf{1}^{\mathsf T} r^+ + (1 - \tau) \mathbf{1}^{\mathsf T} r^- = F_\tau(\beta)$, with equality for $u = r^+$ and $v = r^-$, which are feasible. So the program has the optimal value $\min_\beta F_\tau(\beta)$, and its solutions are the triples $(\beta, r^+, r^-)$ with $\beta$ a minimizer of $F_\tau$.
2. A minimizer exists: with $m = \min(\tau, 1 - \tau)$, $F_\tau(\beta) \ge m (\lVert X\beta \rVert_1 - \lVert y \rVert_1)$, which tends to $\infty$ with $\lVert \beta \rVert$ since $X$ has rank $p$.

Let $\beta$ be a minimizer, $r = y - X\beta$ and $Z = \{i : r_i = 0\}$. Suppose the rows $x_i$ with $i \in Z$ do not span $\mathbb{R}^p$. Take $\delta \ne 0$ orthogonal to all of them. Since $X\delta \ne 0$, some $i \notin Z$ has $x_i^{\mathsf T} \delta \ne 0$. Along $\beta + t\delta$ the residuals are $r_i - t\, x_i^{\mathsf T} \delta$. Those in $Z$ stay 0, and the others keep their signs until one reaches 0, at the $t^*$ of least size. Between a small negative multiple of $t^*$ and $t^*$, $F_\tau(\beta + t\delta)$ is affine in $t$ with a minimum at the interior point 0, so it is constant. So $\beta + t^*\delta$ is a minimizer with one more zero residual, at a row outside the span of the old ones. After at most $p$ such steps the rows in $Z$ span $\mathbb{R}^p$.
:::

So an optimal fit passes through $p$ data points, as a median passes through a data value. For a line, one of the $\binom{n}{2}$ lines through two points is optimal, a slow but exact check. In the standard form of @def:lpsx-standard-form the basic feasible solutions are, up to degeneracy, these fits, and @thm:lpsx-fundamental says that one of them is optimal.

If $X$ has a column of ones, move the intercept of an optimal $\beta$ up and down. As in the proof of @thm:linm-quantile-minimizer, the one-sided derivatives $\#\{r_i \le 0\} - n\tau \ge 0$ and $\#\{r_i < 0\} - n\tau \le 0$ give
$$ \#\{i : y_i < x_i^{\mathsf T} \beta\} \ \le\ n\tau\ \le\ \#\{i : y_i \le x_i^{\mathsf T} \beta\} . $$ {#eq:linm-quantile-count}
About a fraction $\tau$ of the points lie below the fit.

By the [[lp-duality-theorem|duality theorem]] (@thm:lpsx-duality), @eq:linm-quantile-lp has a dual with the same optimal value, which @exr:linm-quantile-dual derives from @def:lpsx-dual:
$$ \max_{d}\ y^{\mathsf T} d \quad \text{subject to} \quad X^{\mathsf T} d = 0 ,\quad \tau - 1 \le d_i \le \tau . $$ {#eq:linm-quantile-dual}
With $a = d + (1 - \tau) \mathbf{1}$, the constraints read $X^{\mathsf T} a = (1 - \tau) X^{\mathsf T} \mathbf{1}$ and $0 \le a_i \le 1$. By complementary slackness (@prop:lpsx-complementary-slackness), $a_i$ is 1 for a point above the fit and 0 for a point below. As functions of $\tau$ these are the regression rank scores, and for $X = \mathbf{1}$ they carry the ranks of the $y_i$.

::: algorithm alg:linm-quantile (Quantile regression by the simplex method)
**Input:** $X$ of rank $p$, $y$, and a level $\tau$ in $(0, 1)$.

1. Write $\beta = \beta^+ - \beta^-$ with $\beta^\pm \ge 0$. Then @eq:linm-quantile-lp is in standard form with the variables $(\beta^+, \beta^-, u, v) \ge 0$, the $n \times (2p + 2n)$ matrix $A = [X, -X, I, -I]$, the right side $y$ and the cost $(0, 0, \tau \mathbf{1}, (1 - \tau) \mathbf{1})$.
2. Fit least squares and shift its residuals by their $\tau$-quantile. Take the rows in the order of increasing size of the shifted residuals. Keep a row if its part orthogonal to the rows kept so far is more than $0.1$ of its length, until $p$ rows are kept.
3. Let $\beta$ be the fit through the kept rows. The first basis has the column of $\beta_j^+$ or $\beta_j^-$ for each $j$, by the sign of $\beta_j$, and for each other row the column of $u_i$ or $v_i$, by the sign of $y_i - x_i^{\mathsf T} \beta$. It is feasible, and its matrix is invertible because the kept rows are independent.
4. Run the revised simplex method (@alg:lpsx-revised) with Dantzig's rule from this basis.

**Output:** $\beta = \beta^+ - \beta^-$, the rows on the fit, the dual $a = d + (1 - \tau) \mathbf{1}$ and the number of pivots.
:::

The first basis costs one least squares fit and starts near the optimum. The Go code builds the program of step 1 and then calls `simplex.Revised` from `examples/C4/simplex`.

```go file=examples/C5/linmodel/linmodel.go region=quantile-lp
A := make([][]float64, n) // [X  -X  I  -I]
for i := range A {
    A[i] = make([]float64, 2*p+2*n)
    for j := 0; j < p; j++ {
        A[i][j], A[i][p+j] = X.At(i, j), -X.At(i, j)
    }
    A[i][2*p+i], A[i][2*p+n+i] = 1, -1
}
cost := make([]float64, 2*p+2*n)
for i := 0; i < n; i++ {
    cost[2*p+i], cost[2*p+n+i] = tau, 1-tau
}
```

Each pivot of the dense method costs work with an $n \times n$ basis, fine for 392 cars. For large $n$, interior point methods are faster.

## The cars

For the fuel economy on the weight in 1000 pounds, the three levels give these fits, drawn in @fig:linm-quantile.

| $\tau$ | line | $F_\tau$ | pivots | cars on the line | below |
| --- | --- | --- | --- | --- | --- |
| 0.1 | $35.951 - 5.825\, x$ | 244.273 | 26 | Ford Pinto (sw), Plymouth Volare Premier V8 | 38 |
| 0.5 | $44.103 - 7.105\, x$ | 636.552 | 23 | Plymouth Fury Gran Sedan, Subaru DL | 195 |
| 0.9 | $55.456 - 8.858\, x$ | 328.227 | 19 | Ford Country, Peugeot 504 | 352 |

The search over all 76,636 pairs of cars finds the same three lines, each the only optimal pair. The counts satisfy @eq:linm-quantile-count: $38 \le 39.2 \le 40$, $195 \le 196 \le 197$ and $352 \le 352.8 \le 354$. The test `TestQuantile` checks the dual constraints and that the dual value equals $F_\tau$, and `TestQuantileConstant` checks that $X = \mathbf{1}$ gives the sample quantile.

::: figure fig:linm-quantile {fig=c5-linm-quantile width=0.85}
The regression quantile lines of the fuel economy in the weight for $\tau = 0.1$, $0.5$ and $0.9$, with 38, 195 and 352 of the 392 cars below them. The lines spread apart on the left and come together on the right. The top line is 13.4 miles per gallon above the lowest at 2000 pounds and 4.3 above it at 5000 pounds.
:::

The lines are not parallel. This is the growing spread of @sec:linm-diagnostics, seen without a model for the variance: light cars differ much more in fuel economy than heavy ones.

The median line is less steep than the least squares line $46.217 - 7.647\, x$: at 2000 pounds it gives 29.89 miles per gallon against 30.92. The light cars with large positive residuals pull the mean up, and 209 cars lie below the least squares line.

This chapter has left out generalized linear models, such as the logistic model of Chapter 5, and smoothing splines. It has also left out additive models, mixed models, standard errors that allow a changing spread, and quantile lines that cross.

::: check chk:linm-quantile
1. Compute $\rho_{0.9}(2)$ and $\rho_{0.9}(-2)$.
2. For the data 1, 2, 3, 4, 5 and $\tau = 0.3$, find all minimizers of $\sum_i \rho_\tau(y_i - q)$.
3. A quantile line through 100 points with $\tau = 0.25$ has 3 points on it. How many points can lie below it?
:::
