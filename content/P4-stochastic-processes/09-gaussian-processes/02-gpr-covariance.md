---
title: Covariance functions
---

Recall from P3 that $(X_t)_{t \in T}$ is a [[gaussian-process]] when each vector $(X_{t_1}, \ldots, X_{t_n})$ is a Gaussian vector (@def:brown-gaussian-process). The index set $T$ can be any nonempty set. Such a process is centered when all its means are $0$.

::: definition def:gpr-covariance-function (Covariance function)
Let $T$ be a nonempty set. A function $K \colon T \times T \to \mathbb{R}$ is a **covariance function** on $T$ if $K(s, t) = K(t, s)$ for all $s, t \in T$, and
$$ \sum_{i=1}^{n} \sum_{j=1}^{n} a_i a_j K(t_i, t_j) \ge 0 $$ {#eq:gpr-psd}
for all $n \ge 1$, all $t_1, \ldots, t_n \in T$ and all real $a_1, \ldots, a_n$.
:::

::: lean def:gpr-covariance-function
:::

In other words, each matrix $(K(t_i, t_j))$ is symmetric and positive semidefinite.

::: theorem thm:gpr-existence (Covariance functions and Gaussian processes)
Let $T$ be a nonempty set.

1. If $(X_t)_{t \in T}$ is a real process with $\mathbb{E}[X_t^2] < \infty$ for all $t$, then $K(s, t) = \operatorname{Cov}(X_s, X_t)$ is a covariance function.
2. For each covariance function $K$ on $T$ and each $m \colon T \to \mathbb{R}$, there is a Gaussian process with the mean $m$ and the covariance $K$. All such processes have the same finite-dimensional distributions.
:::

::: proof
1. The covariance is symmetric, and the double sum in @eq:gpr-psd is $\operatorname{Var}\big( \sum_i a_i X_{t_i} \big) \ge 0$.

2. This is part 2 of @cor:kext-existence, with its proof. For a finite $J \subseteq T$ the matrix $K_J = (K(s, t))_{s, t \in J}$ is symmetric and positive semidefinite, so there is a Gaussian vector with the law $\mu_J = \mathcal{N}(m_J, K_J)$, where $m_J = (m(t))_{t \in J}$ (@prop:lind-gaussian-linear). To leave out some coordinates is a linear map. So for $I \subseteq J$ the image of $\mu_J$ on $\mathbb{R}^I$ is $\mathcal{N}(m_I, K_I) = \mu_I$, and the family $(\mu_J)$ is projective. By @cor:kext-existence there is a process with these finite-dimensional distributions. It is Gaussian, and it has the mean $m$ and the covariance $K$. A Gaussian vector is fixed by its mean and its covariance matrix (@def:lind-gaussian-vector), so there is no other choice for the $\mu_J$.
:::

::: lean thm:gpr-existence
:::

The matrices $K_J$ need not be invertible. For $n$ different times, $K_J$ is singular exactly when some combination $\sum a_i X_{t_i}$ with $a \ne 0$ is almost surely constant. Brownian motion has this at the time $0$, where $B_0 = 0$. A formula with $K_J^{-1}$ therefore needs a stronger hypothesis: @eq:gpr-psd with $> 0$ for different times and $a \ne 0$.

## New covariances from old

::: proposition prop:gpr-closure (Operations on covariance functions)
Let $K_1$ and $K_2$ be covariance functions on $T$.

1. $a K_1 + b K_2$ is a covariance function for all $a, b \ge 0$.
2. The product $K_1(s, t) K_2(s, t)$ is a covariance function.
3. If covariance functions $K_n$ converge at each point $(s, t)$ to a finite limit $K(s, t)$, then $K$ is a covariance function.
4. For each $f \colon T \to \mathbb{R}$, the function $f(s) K_1(s, t) f(t)$ is a covariance function on $T$. For each map $g \colon S \to T$, the function $K_1(g(s), g(t))$ is a covariance function on $S$.
:::

::: proof
By @thm:gpr-existence there are centered Gaussian processes $X$ and $Y$ with the covariances $K_1$ and $K_2$. We take them independent, on a product space.

1. The process $\sqrt{a} X_t + \sqrt{b} Y_t$ has the covariance $a K_1 + b K_2$.
2. The process $X_t Y_t$ has the mean $0$. By independence $\mathbb{E}[X_s Y_s X_t Y_t] = K_1(s, t) K_2(s, t)$, which is finite.
3. The symmetry and the inequality @eq:gpr-psd contain finitely many values of $K_n$, so they pass to the limit.
4. These are the covariances of $f(t) X_t$ and of $X_{g(s)}$.
:::

::: lean prop:gpr-closure
:::

::: example ex:gpr-four-covariances (Four covariance functions)
@fig:gpr-kernels shows paths for each.

1. Brownian motion has $\min(s, t)$ on $[0, \infty)$.
2. Let $\lambda > 0$. On $\mathbb{R}$ we have $e^{-\lambda |s - t|} = e^{-\lambda s} \min(e^{2 \lambda s}, e^{2 \lambda t}) \, e^{-\lambda t}$. This is part 4 with $g(t) = e^{2 \lambda t}$ and $f(t) = e^{-\lambda t}$.
3. Let $Z$ be standard normal. The function $1$ is the covariance of the constant process $Z$, and $st$ is that of $tZ$. By parts 1 to 3, $e^{st} = \sum_k (st)^k / k!$ is a covariance function on $\mathbb{R}$. Let $\ell > 0$. Then
$$ e^{-(s - t)^2 / (2 \ell^2)} = e^{-s^2/(2\ell^2)} \, e^{st / \ell^2} \, e^{-t^2/(2\ell^2)} $$
is one too, by part 4. It is called the squared exponential covariance with the length $\ell$.
4. The function $\cos(2\pi(s - t)) = \cos 2\pi s \cos 2\pi t + \sin 2\pi s \sin 2\pi t$ is a sum of two functions of the form $f(s) f(t)$. As in 3, $\exp(\cos(2\pi(s - t))/\ell^2)$ is a covariance function. Since $\cos 2x = 1 - 2 \sin^2 x$, so is
$$ \exp\Big( -\frac{2 \sin^2(\pi (s - t))}{\ell^2} \Big) = e^{-1/\ell^2} \exp\Big( \frac{\cos(2\pi(s - t))}{\ell^2} \Big) . $$ {#eq:gpr-periodic}
A centered Gaussian process with this covariance has $\operatorname{Var}(X_{t+1} - X_t) = 0$. So it has the period $1$, almost surely at each time.
:::

::: figure fig:gpr-kernels {fig=p4-gpr-kernels width=1.0 panels=4}
Three simulated paths on $[0, 3]$ for each of the four covariance functions: (a) $\min(s, t)$, (b) $e^{-|s - t|}$, (c) the squared exponential with $\ell = \frac12$, (d) the periodic one with $\ell = 1$. Each panel uses the same normal numbers, from numpy seed $9$.
:::

For Mauna Loa, a squared exponential with a long length serves for the trend. A periodic function times a slowly falling one serves for a season that changes its shape.

## Sampling on a grid

For times $t_1, \ldots, t_n$ write $K_J = L L^{\mathsf T}$ with a lower triangular $L$. If $Z$ has independent standard normal coordinates, then $m_J + LZ$ has the law $\mathcal{N}(m_J, K_J)$ (@prop:lind-gaussian-linear). For a positive definite matrix this is the Cholesky factorization (@thm:cholesky). A singular $K_J$ also has such a factor. A pivot is the variance of $X_{t_j}$ that remains when $X_{t_1}, \ldots, X_{t_{j-1}}$ are known. When it is $0$, the whole column below it is $0$.

::: algorithm alg:gpr-sample (Sample a Gaussian process on a grid)
The function `Factor` accepts semidefinite matrices. In floating point a zero pivot comes out as a small number, often negative, so pivots up to a tolerance count as $0$. The cost is about $n^3/6$ multiplications.

```go file=examples/P4/gaussproc/gaussproc.go region=sample
// Factor returns a lower triangular L with L L^T = K for a symmetric positive
// semidefinite K. A pivot of size at most tol counts as 0 and gives a zero column.
func Factor(K [][]float64, tol float64) ([][]float64, error) {
    L := make([][]float64, len(K))
    for i := range L {
        L[i] = make([]float64, i+1)
        for j := 0; j <= i; j++ {
            s := K[i][j]
            for k := 0; k < j; k++ {
                s -= L[i][k] * L[j][k]
            }
            if i > j && L[j][j] > 0 {
                L[i][j] = s / L[j][j]
            } else if i == j && s > tol {
                L[i][i] = math.Sqrt(s)
            } else if i == j && s < -tol {
                return nil, errors.New("gaussproc: matrix not positive semidefinite")
            }
        }
    }
    return L, nil
}
```
:::

::: lean alg:gpr-sample
:::

The squared exponential covariance shows why. It is positive definite, but on a fine grid its later pivots are below the rounding errors.

## Continuity in mean square

A covariance function says when two values of the process are close on average.

::: lemma lem:gpr-mean-square (Mean square continuity)
Let $(X_t)$ be a centered process on an interval $T$ with $\mathbb{E}[X_t^2] < \infty$ and the covariance $K$. Then
$$ \mathbb{E}[(X_s - X_t)^2] = K(s, s) - 2 K(s, t) + K(t, t) . $$ {#eq:gpr-variogram}
If $K$ is continuous at each point $(t, t)$, then $\mathbb{E}[(X_s - X_t)^2] \to 0$ as $s \to t$, for each $t$. Conversely, if this holds for each $t$, then $K$ is continuous on $T \times T$.
:::

::: proof
The formula is an expansion of the square, and the first claim follows from it. For the converse let $(s, t) \to (s_0, t_0)$. By the Cauchy-Schwarz inequality
$$ |K(s, t) - K(s_0, t_0)| \le |\mathbb{E}[X_s (X_t - X_{t_0})]| + |\mathbb{E}[(X_s - X_{s_0}) X_{t_0}]| \to 0 , $$
because $\mathbb{E}[X_s^2]$ stays bounded near $s_0$.
:::

::: lean lem:gpr-mean-square
:::

This is a statement about pairs of times, not about paths. By @prop:kext-continuous-not-measurable, there are two processes with the covariance $\min(s, t)$ on $[0, 1]$ such that all paths of the first are continuous and no path of the second is. The same happens for each $K$. Let $U$ be uniform on $[0, 1]$ and independent of $X$. If $X_t$ is changed to $X_t + \mathbf{1}\{t = U\}$, then no value at a fixed time changes almost surely, but continuous paths become discontinuous. So no condition on $K$ can force each process to have continuous paths. The right question is whether some process with this covariance has them. Chapter 10 gives a criterion, and in this chapter we take continuous paths from Brownian motion.

::: check chk:gpr-covariance
1. Is $K(s, t) = |s - t|$ a covariance function on $\mathbb{R}$?
2. For which sets of different times is the matrix of $\min(s, t)$ invertible?
3. Which process has the covariance function $K(s, t) = 1$ for all $s, t$?
:::
