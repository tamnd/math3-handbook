---
title: Robust regression
---

Least squares gives each car a pull in proportion to its residual, so a typing error that turns 18 miles per gallon into 180 moves the line far.

## Breakdown

::: definition def:linm-breakdown-point (Breakdown point)
Let $T$ map a data set $Z$ of $n$ points to a vector $T(Z)$ in $\mathbb{R}^p$. For $1 \le m \le n$, let $Z_m$ be any data set got from $Z$ by replacing $m$ of its points with arbitrary points. The **breakdown point** of $T$ at $Z$ is
$$ \varepsilon^*(T, Z) = \min \Bigl\{ \frac{m}{n} : \sup_{Z_m} \lVert T(Z_m) - T(Z) \rVert = \infty \Bigr\} . $$
If $T(Z_m)$ is not defined for some $Z_m$, the supremum is taken as $\infty$.
:::

::: lean def:linm-breakdown-point
:::

For a regression a point is a pair $(x_i, y_i)$.

::: theorem thm:linm-breakdown (The breakdown of least squares and of the median) {lean="none: this library has the breakdown point of least squares, but not that of the median"}
1. Let $X$ have rank $p$ and a column of ones. The least squares estimator has $\varepsilon^* = 1/n$ at every data set. If $y_i$ is replaced by $y_i + t$, then $\hat\beta$ changes by $t\,(X^{\mathsf T} X)^{-1} x_i$.
2. The sample median of $n$ numbers has $\varepsilon^* = \lceil n/2 \rceil / n$ at every data set.
:::

::: proof
1. The estimator $\hat\beta = (X^{\mathsf T} X)^{-1} X^{\mathsf T} y$ is linear in $y$, and $y + t e_i$ adds $t x_i$ to $X^{\mathsf T} y$. The row $x_i$ has the entry 1 of the intercept, so the change $t (X^{\mathsf T} X)^{-1} x_i$ is $t$ times a fixed nonzero vector. One replaced point is enough.
2. @exr:linm-breakdown-median asks for the proof, a count of the points on each side of the median.
:::

For the cars, a typing error of 162 in the fuel economy of the first car, a Chevrolet Chevelle Malibu, moves the slope of @eq:linm-line by 0.30. We want a fit closer to the median that keeps most of the efficiency of the mean.

## The Huber loss

P. J. Huber proposed in 1964 a loss that is quadratic for small residuals and linear for large ones [@huber1964].

::: definition def:linm-huber (Huber loss)
Let $c > 0$. The **Huber loss** with the cut-off $c$ is
$$ \rho_c(r) = \begin{cases} \frac12 r^2 , & \lvert r \rvert \le c , \\ c \lvert r \rvert - \frac12 c^2 , & \lvert r \rvert > c . \end{cases} $$ {#eq:linm-huber}
Its derivative is $\psi_c(r) = \max(-c, \min(c, r))$.
:::

::: lean def:linm-huber
:::

@fig:linm-huber compares it with the squared and the absolute loss.

::: figure fig:linm-huber {fig=c5-linm-huber width=0.85}
Three losses of a residual $r$: the squared loss $r^2/2$, the absolute loss $\lvert r \rvert$ (dashed), and the Huber loss $\rho_1$ with $c = 1$. The Huber loss follows the parabola between the dashed lines at $\pm 1$ and outside them is a straight line parallel to the absolute loss, half a unit below it.
:::

::: proposition prop:linm-huber-convex (The Huber loss is convex)
The function $\rho_c$ is [[convex-function|convex]] and continuously differentiable, with the derivative $\psi_c$, which is nondecreasing and bounded by $c$. For every $X$ and $y$, the function $F(\beta) = \sum_i \rho_c(y_i - x_i^{\mathsf T} \beta)$ is convex, and $\beta$ minimizes $F$ if and only if
$$ \sum_{i=1}^{n} \psi_c(y_i - x_i^{\mathsf T} \beta)\, x_i = 0 . $$ {#eq:linm-huber-equations}
:::

::: lean prop:linm-huber-convex
:::

@exr:linm-huber-convex asks for the proof.

::: definition def:linm-m-estimator (M-estimator)
Let $\rho : \mathbb{R} \to [0, \infty)$ be even, with $\rho(0) = 0$, and nondecreasing on $[0, \infty)$, and let $s > 0$ be a scale. An **M-estimator** of $\beta$ is a minimizer of $\sum_i \rho\bigl( (y_i - x_i^{\mathsf T} \beta)/s \bigr)$.
:::

::: lean def:linm-m-estimator
:::

The loss $r^2/2$ gives least squares, $\lvert r \rvert$ gives least absolute deviations, and $\rho_k$ gives Huber's estimator. The M stands for maximum likelihood type, since $\rho = -\log f$ gives the maximum likelihood estimator for an error density $f$.

The scale $s$ must not itself be pulled by the outliers, so we take $s = 1.4826 \cdot \operatorname{MAD}$ of the least squares residuals (@def:desc-mad). Since $\rho_k(r/s) = \rho_{ks}(r)/s^2$, we work with $\rho_c$ and $c = ks$, with the usual $k = 1.345$. For normal errors and a location parameter, the [[asymptotic-relative-efficiency|asymptotic relative efficiency]] of Huber's estimator against the mean is
$$ \frac{(2\Phi(k) - 1)^2}{2\Phi(k) - 1 - 2k\varphi(k) + 2k^2 (1 - \Phi(k))} , $$
which is $(E\, \psi_k'(Z))^2 / E\, \psi_k(Z)^2$ for a standard normal $Z$. For $k = 1.345$ it is 0.950.

## Iteratively reweighted least squares

Write $w(r) = \psi_c(r)/r = \min(1, c/\lvert r \rvert)$, with $w(0) = 1$. Then @eq:linm-huber-equations reads $\sum_i w(r_i)\, r_i\, x_i = 0$, the normal equations of [[weighted-least-squares|weighted least squares]] with weights that depend on $\beta$.

::: definition def:linm-irls (Iteratively reweighted least squares)
Let $\rho$ be a loss with the derivative $\psi$, and let $w(r) = \psi(r)/r$, extended to $r = 0$ by continuity, be positive. Start from $\beta^0$, for example the least squares fit. **Iteratively reweighted least squares**, or IRLS, repeats for $t = 0, 1, \ldots$: compute the residuals $r_i^t = y_i - x_i^{\mathsf T} \beta^t$ and the weights $w_i = w(r_i^t)$, and let $\beta^{t+1}$ minimize $\sum_i w_i (y_i - x_i^{\mathsf T} \beta)^2$.
:::

::: lean def:linm-irls
:::

A fixed point satisfies $\sum_i \psi(r_i)\, x_i = 0$, so for the Huber loss it minimizes $F$ by @prop:linm-huber-convex.

::: theorem thm:linm-irls-descent (IRLS lowers the Huber objective)
Let $X$ have rank $p$, let $F(\beta) = \sum_i \rho_c(y_i - x_i^{\mathsf T} \beta)$, and let $\beta^{t+1}$ be one step of IRLS from $\beta^t$ with $w(r) = \min(1, c/\lvert r \rvert)$. Then $F(\beta^{t+1}) \le F(\beta^t)$, with equality only if $\beta^{t+1} = \beta^t$.
:::

::: proof
Let $g(u) = \rho_c(\sqrt{u})$ for $u \ge 0$. Its derivative is $1/2$ on $[0, c^2]$ and $c/(2\sqrt{u})$ on $(c^2, \infty)$, which is continuous and nonincreasing, so $g$ is concave and lies below its tangent lines: $g(u) \le g(u_0) + g'(u_0)(u - u_0)$. With $u = r^2$, $u_0 = r_0^2$ and $g'(r_0^2) = \frac12 w(r_0)$, this reads
$$ \rho_c(r) \le \rho_c(r_0) + \tfrac12 w(r_0) (r^2 - r_0^2) \qquad \text{for all } r , $$ {#eq:linm-majorizer}
with equality at $r = r_0$.

Put $r_0 = r_i^t$ and $r = y_i - x_i^{\mathsf T} \beta$, and add over $i$. The sum of the right sides is a function $G(\beta)$ with $F \le G$ everywhere and $F(\beta^t) = G(\beta^t)$. Up to a constant, $G(\beta)$ is $\frac12 \sum_i w_i (y_i - x_i^{\mathsf T} \beta)^2$, so $\beta^{t+1}$ minimizes $G$. Then
$$ F(\beta^{t+1}) \le G(\beta^{t+1}) \le G(\beta^t) = F(\beta^t) . $$
All $w_i > 0$ and $X$ has rank $p$, so $G$ is strictly convex and $\beta^{t+1}$ is its only minimizer. If $F(\beta^{t+1}) = F(\beta^t)$, then $G(\beta^t) = G(\beta^{t+1})$, so $\beta^t$ also minimizes $G$, and $\beta^t = \beta^{t+1}$.
:::

::: lean thm:linm-irls-descent
:::

The function $G$ is a quadratic majorizer of $F$, and @exr:linm-irls-general extends the proof to every loss with a concave $g$.

::: algorithm alg:linm-irls (Huber regression by IRLS)
**Input:** $X$ of rank $p$, $y$, the cut-off $k$ (1.345 by default), a tolerance and a largest number of steps.

1. Fit $\beta$ by least squares (@alg:linm-qr-fit), and let $s$ be $1.4826$ times the MAD of its residuals. Set $c = ks$.
2. Compute $r_i = y_i - x_i^{\mathsf T} \beta$ and $w_i = \min(1, c/\lvert r_i \rvert)$.
3. Scale row $i$ of $X$ and $y_i$ by $\sqrt{w_i}$, and fit $\beta$ by @alg:linm-qr-fit on the scaled data.
4. If $F(\beta)$ fell by less than the tolerance times its value, stop. Otherwise go to step 2.

**Output:** $\beta$, the weights and the values of $F$. Each step costs one QR factorization.
:::

```go file=examples/C5/linmodel/linmodel.go region=irls-step
f := X.MulVec(beta)
Xw, yw := mat.New(n, p), make([]float64, n)
for i := 0; i < n; i++ {
    w := 1.0
    if r := math.Abs(y[i] - f[i]); r > c {
        w = c / r // the weight psi(r)/r of the quadratic majorizer
    }
    sw := math.Sqrt(w)
    for j := 0; j < p; j++ {
        Xw.Set(i, j, sw*X.At(i, j))
    }
    yw[i] = sw * y[i]
}
beta = FitQR(Xw, yw).Beta
```

## Two examples

The first data, in @fig:linm-robust, are simulated by a linear congruential generator with the fixed seed 2026. They are 35 points near the line $y = 2 + 0.5x$, with $x$ uniform on $[0, 10]$ and normal errors of standard deviation 0.5, and five outliers near $y = 0$ at $x = 7.5, 8, 8.5, 9, 9.5$.

::: figure fig:linm-robust {fig=c5-linm-robust width=0.85}
Simulated data: 35 points near the line $y = 2 + 0.5x$ (grey) and five outliers near $y = 0$ (hollow). The least squares line $2.43 + 0.283\, x$ (dashed) is pulled down toward the outliers and lies below most grey points on the right. The Huber line $1.90 + 0.470\, x$ (accent) stays with the grey points.
:::

The least squares residuals give $s = 1.051$ and $c = 1.413$. IRLS reaches the Huber line in 7 steps, and the objective falls from 51.622 to 43.303, 42.985 and 42.983 in the first three. The five outliers end with weights between 0.21 and 0.25, and all 35 good points keep the weight 1.

For the fuel economy in the weight of the cars, $c = 4.908$, and IRLS gives $45.016 - 7.354\, x$ in 9 steps, against $46.217 - 7.647\, x$ for least squares. The change is small, as the Cook's distances predicted. Of the 88 cars with an IRLS weight $w_i$ below 1, 12 have a weight below 0.5, the lowest being the Mazda GLC with 0.287 and the VW Dasher diesel with 0.316.

## Least trimmed squares

The Huber estimator does not bound the pull of a row $x_i$ far from the others, so in regression its breakdown point is still $1/n$. Least trimmed squares [@rousseeuw1984] minimizes the sum of the $h$ smallest squared residuals, with $h$ near $n/2$, and resists half of the data. Its objective is not convex.

::: check chk:linm-robust
1. Compute $\rho_2(1)$, $\rho_2(5)$ and $\psi_2(5)$.
2. Why must the scale $s$ come from the MAD and not from the standard deviation of the least squares residuals?
3. In IRLS for the Huber loss, which points get the weight 1?
:::
