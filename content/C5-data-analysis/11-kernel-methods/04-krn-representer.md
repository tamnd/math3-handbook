---
title: The representer theorem
---

The RKHS of the Gaussian kernel has infinite dimension. A fit in it still needs only $n$ numbers for $n$ data points, because the part of a function orthogonal to the data cannot help. This is the **representer theorem**.

## The theorem

Let $k$ be a positive definite kernel on $\mathcal{X}$ with the RKHS $\mathcal{H} = \mathcal{H}_k$, and let $x_1, \dots, x_n \in \mathcal{X}$ be the data points. A fit chooses $f \in \mathcal{H}$ to minimize
$$ J(f) = L\big(f(x_1), \dots, f(x_n)\big) + \Omega\big(\lVert f \rVert_{\mathcal{H}}\big) , $$ {#eq:krn-penalized}
where the loss $L \colon \mathbb{R}^n \to \mathbb{R}$ measures the fit to the data, which may include labels or responses, and $\Omega$ is a nondecreasing function on $[0, \infty)$.

::: theorem thm:krn-representer (Representer theorem)
Let $S$ be the span of $k(\cdot, x_1), \dots, k(\cdot, x_n)$ in $\mathcal{H}$.

1. For each $f \in \mathcal{H}$ there is $f_S \in S$ with $f_S(x_i) = f(x_i)$ for all $i$ and $J(f_S) \le J(f)$. So if $J$ has a minimizer, it has one of the form $f = \sum_{i = 1}^n \alpha_i k(\cdot, x_i)$.
2. If $\Omega$ is strictly increasing, then every minimizer of $J$ lies in $S$.

Both parts hold also when the loss is $L(f(x_1) + \beta, \dots, f(x_n) + \beta)$ and the minimum is over $f$ and an offset $\beta \in \mathbb{R}$.
:::

::: proof
The subspace $S$ has finite dimension, so it has an orthonormal basis, and each $f \in \mathcal{H}$ has an orthogonal projection $f_S$ on $S$ (@def:orthogonal-projection, @prop:orth-projection-formula). The difference $f - f_S$ is orthogonal to each $k(\cdot, x_i)$, so by the reproducing property $f(x_i) - f_S(x_i) = \langle f - f_S, k(\cdot, x_i) \rangle_{\mathcal{H}} = 0$. The loss term is the same for $f$ and $f_S$. By Pythagoras (@prop:orth-pythagoras), $\lVert f \rVert^2 = \lVert f_S \rVert^2 + \lVert f - f_S \rVert^2 \ge \lVert f_S \rVert^2$, so $\Omega(\lVert f_S \rVert) \le \Omega(\lVert f \rVert)$. This proves part 1. If $f \notin S$, then $\lVert f - f_S \rVert > 0$ and $\lVert f_S \rVert < \lVert f \rVert$. For a strictly increasing $\Omega$ this gives $J(f_S) < J(f)$, so $f$ is not a minimizer. The offset $\beta$ enters only the loss, and the argument holds for each fixed $\beta$.
:::

On $S$ the problem has $n$ unknowns. For $f = \sum_i \alpha_i k(\cdot, x_i)$ the reproducing property gives
$$ f(x_j) = \sum_i \alpha_i k(x_j, x_i) = (K \alpha)_j , \qquad \lVert f \rVert_{\mathcal{H}}^2 = \sum_{i, l} \alpha_i \alpha_l \, k(x_i, x_l) = \alpha^{\mathsf T} K \alpha , $$ {#eq:krn-finite}
with the Gram matrix $K$ of the data. The fit needs $K$ and nothing else.

## Kernel ridge regression

Let the data be pairs $(x_i, y_i)$ with $y_i \in \mathbb{R}$. **Kernel ridge regression** with the penalty $\lambda > 0$ minimizes
$$ J(f) = \sum_{i = 1}^n \big(y_i - f(x_i)\big)^2 + \lambda \lVert f \rVert_{\mathcal{H}}^2 $$ {#eq:krn-ridge}
over $f \in \mathcal{H}$. Here $\Omega(t) = \lambda t^2$ is strictly increasing.

::: proposition prop:krn-ridge (Kernel ridge regression in closed form)
The problem @eq:krn-ridge has exactly one minimizer, $\hat f = \sum_{i = 1}^n \alpha_i k(\cdot, x_i)$ with $\alpha = (K + \lambda I)^{-1} y$. Its fitted values are $K (K + \lambda I)^{-1} y$.
:::

::: proof
The matrix $K + \lambda I$ is positive definite, since $K$ is positive semidefinite, so it is invertible. By part 2 of @thm:krn-representer every minimizer lies in $S$, and by @eq:krn-finite the objective on $S$ is $J(\alpha) = \lVert y - K \alpha \rVert^2 + \lambda \alpha^{\mathsf T} K \alpha$. Let $\alpha^* = (K + \lambda I)^{-1} y$ and $r \in \mathbb{R}^n$. Expanding, and using $K (y - K \alpha^*) = \lambda K \alpha^*$,
$$ J(\alpha^* + r) = J(\alpha^*) - 2 r^{\mathsf T} K \big(y - (K + \lambda I) \alpha^*\big) + r^{\mathsf T} (K^2 + \lambda K) r = J(\alpha^*) + r^{\mathsf T} (K^2 + \lambda K) r \ge J(\alpha^*) . $$
So $\hat f$ is a minimizer. If $r^{\mathsf T} (K^2 + \lambda K) r = 0$, then $\lVert K r \rVert^2 = 0$ and $r^{\mathsf T} K r = 0$, so $\sum_i r_i k(\cdot, x_i)$ has norm 0 by @eq:krn-finite, and the function does not change. So the minimizer in $\mathcal{H}$ is unique. The fitted values are $K \alpha^*$.
:::

With the linear kernel on $\mathbb{R}^p$, $K = X X^{\mathsf T}$ and $\hat f(x) = x^{\mathsf T} X^{\mathsf T} (X X^{\mathsf T} + \lambda I)^{-1} y$. By an identity of @exr:krn-ridge-linear it equals $x^{\mathsf T} (X^{\mathsf T} X + \lambda I)^{-1} X^{\mathsf T} y$, the fit of [[ridge-regression|ridge regression]], which C3 calls Tikhonov regularization. The first form solves a system of size $n$, the second one of size $p$.

In practice we fit the deviations $y_i - \bar y$ and add $\bar y$ back, so that far from the data the Gaussian fit tends to the mean and not to 0.

::: algorithm alg:krn-ridge (Kernel ridge regression)
Input: the Gram matrix $K$, the responses $y$, the penalty $\lambda > 0$.
1. $m \leftarrow \bar y$
2. $L \leftarrow$ the Cholesky factor of $K + \lambda I$, with $K + \lambda I = L L^{\mathsf T}$
3. solve $L z = y - m \mathbf{1}$, then $L^{\mathsf T} \alpha = z$
4. return $\alpha$ and $m$; the fit at $x$ is $m + \sum_i \alpha_i k(x, x_i)$
:::

The function `Ridge` of the package `kernel` follows the algorithm. The factor costs about $n^3 / 3$ operations and the matrix $n^2$ numbers. This is the main cost of exact kernel methods, and @sec:krn-random-features reduces it.

## Fuel use against horsepower

Chapter 2 fitted the miles per gallon of the 392 cars of Auto MPG that have a horsepower [@quinlan1993]. A line left the residual sum of squares 9385.9, and a cubic regression spline with knots at 75, 93 and 125 horsepower left 7096.9 (@fig:linm-spline-fit). @fig:krn-ridge fits the same data by @alg:krn-ridge with the Gaussian kernel, the penalty $\lambda = 1$ and three widths, in units of horsepower. The mean is $\bar y = 23.446$.

::: figure fig:krn-ridge {fig=c5-krn-ridge width=0.95}
Gaussian kernel ridge fits of miles per gallon against horsepower for the 392 cars, with $\lambda = 1$. Width 2: the curve follows the cars closely and wiggles. Width 20 (dashed): the curve falls from 33.2 at 46 horsepower to 12.5 near 206 and rises to 15.9 at 230. Width 100: a gentle bend from 35.3 to 12.9 near 187, ending at 14.4.
:::

| width $\sigma$ | residual sum of squares | test mean squared error |
| --- | --- | --- |
| 2 | 6013.3 | 23.82 |
| 20 | 7057.8 | 20.67 |
| 100 | 7568.3 | 22.23 |

The residual sum of squares falls as the width shrinks, since a narrow bump can follow each group of cars with the same horsepower. To judge the widths fairly, we split the cars at random (seed 20261101) into 294 for fitting and 98 for testing, and refit on the 294. The test error is least for the width 20, whose fit resembles the spline of Chapter 2. Chapter 6 of this volume chooses such parameters by cross-validation.

The spline itself is a kernel method. Kimeldorf and Wahba showed that the function $f$ on $[a, b]$ that minimizes $\sum_i (y_i - f(x_i))^2 + \lambda \int_a^b f''(t)^2 \, dt$ is a natural cubic spline with knots at the data [@kimeldorf1971]. The penalty is the squared norm of an RKHS, up to an unpenalized line. Such a fit is called a smoothing spline.

::: check chk:krn-representer
1. Let $n = 1$, $k(x_1, x_1) = 1$ and $y_1 = 3$. Find the kernel ridge fit $\hat f(x_1)$ for $\lambda = 1$ and for $\lambda = 2$.
2. Why does @thm:krn-representer fail to give a unique minimizer when $\Omega$ is constant?
3. For the Gaussian kernel, what does the fit $m + \sum_i \alpha_i k(x, x_i)$ tend to as $x$ moves far from all data points?
:::
