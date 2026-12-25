---
title: When the lasso finds the truth
---

Suppose that the data come from a linear model whose coefficient vector has few nonzero entries. How close is the lasso to it, and when does it find the right nonzero entries? This section proves a bound on the error of the fit, states two sharper results, and checks them on simulated data.

Let $y = X\beta^* + \varepsilon$, where $\beta^* \in \mathbb{R}^p$ is unknown and $\varepsilon$ is noise. Let $S$ be the support of $\beta^*$, the set of its nonzero entries, and $k$ its size. The number $p$ may be larger than $n$.

## The slow rate

::: theorem thm:rgl-slow-rate (The slow rate)
Let $\hat\beta_\lambda$ minimize @eq:rgl-lasso, and suppose that $\lambda \ge 2 \lVert X^{\mathsf T} \varepsilon \rVert_\infty / n$. Then
$$ \frac{1}{n} \lVert X(\hat\beta_\lambda - \beta^*) \rVert^2 \le 3 \lambda \lVert \beta^* \rVert_1 . $$ {#eq:rgl-slow-rate}
:::

::: proof
Let $\Delta = \hat\beta_\lambda - \beta^*$. Then $y - X\hat\beta_\lambda = \varepsilon - X\Delta$. Since $\hat\beta_\lambda$ minimizes $F$, we have $F(\hat\beta_\lambda) \le F(\beta^*)$:
$$ \frac{1}{2n} \lVert \varepsilon - X\Delta \rVert^2 + \lambda \lVert \hat\beta_\lambda \rVert_1 \le \frac{1}{2n} \lVert \varepsilon \rVert^2 + \lambda \lVert \beta^* \rVert_1 . $$
Expand the square on the left and cancel $\lVert \varepsilon \rVert^2 / (2n)$. This gives the basic inequality
$$ \frac{1}{2n} \lVert X\Delta \rVert^2 \le \frac{1}{n} \varepsilon^{\mathsf T} X \Delta + \lambda \big( \lVert \beta^* \rVert_1 - \lVert \hat\beta_\lambda \rVert_1 \big) . $$ {#eq:rgl-basic}
By Hölder's inequality and the assumption on $\lambda$,
$$ \frac{1}{n} \lvert \varepsilon^{\mathsf T} X \Delta \rvert \le \frac{1}{n} \lVert X^{\mathsf T} \varepsilon \rVert_\infty \lVert \Delta \rVert_1 \le \frac{\lambda}{2} \big( \lVert \hat\beta_\lambda \rVert_1 + \lVert \beta^* \rVert_1 \big) . $$
Put this into @eq:rgl-basic. The right side becomes $\frac{3\lambda}{2} \lVert \beta^* \rVert_1 - \frac{\lambda}{2} \lVert \hat\beta_\lambda \rVert_1 \le \frac{3\lambda}{2} \lVert \beta^* \rVert_1$. Multiply by 2.
:::

::: lean thm:rgl-slow-rate
:::

The theorem needs no condition on $X$. How large must $\lambda$ be? Let $X$ be fixed with $\lVert x_j \rVert^2 \le n$ for each $j$, and let $\varepsilon \sim N(0, \sigma^2 I)$. Then $x_j^{\mathsf T} \varepsilon / n$ is normal with the mean 0 and a variance of at most $\sigma^2/n$. Chernoff's bound (@thm:chernoff-bound) with the moment generating function of a normal law (@prop:mgf-normal) gives $P(\lvert x_j^{\mathsf T} \varepsilon / n \rvert \ge s) \le 2 e^{-ns^2/(2\sigma^2)}$. The union bound over the $p$ columns then gives
$$ P\Big( \frac{1}{n} \lVert X^{\mathsf T} \varepsilon \rVert_\infty \ge s \Big) \le 2p \, e^{-ns^2/(2\sigma^2)} . $$
With $s = \sigma \sqrt{2 \ln(2p/\delta)/n}$ the right side is $\delta$. So $\lambda = 2s$ satisfies the condition of @thm:rgl-slow-rate with probability at least $1 - \delta$. Then the error of the fit is at most $3\lambda \lVert \beta^* \rVert_1$, of the order $\sigma \lVert \beta^* \rVert_1 \sqrt{\ln p / n}$. It tends to 0 when $\lVert \beta^* \rVert_1 \sqrt{\ln p / n}$ does, even when $p$ is much larger than $n$.

## The fast rate

The slow rate grows with $\lVert \beta^* \rVert_1$ and falls like $n^{-1/2}$. A condition on $X$ gives a better rate.

::: definition def:rgl-restricted-eigenvalue (Restricted eigenvalue condition)
Let $S \subseteq \{1, \dots, p\}$ and $\kappa > 0$. The matrix $X$ satisfies the **restricted eigenvalue condition** on $S$ with the constant $\kappa$ when
$$ \frac{1}{n} \lVert X\Delta \rVert^2 \ge \kappa \lVert \Delta \rVert^2 \quad \text{for all } \Delta \text{ with } \sum_{j \notin S} \lvert \Delta_j \rvert \le 3 \sum_{j \in S} \lvert \Delta_j \rvert . $$
:::

::: lean def:rgl-restricted-eigenvalue
:::

If $X^{\mathsf T} X / n$ is positive definite, its smallest eigenvalue is such a $\kappa$. When $p > n$, $X$ has a null space, and the condition asks only that the null space avoid a cone around the coordinates of $S$.

::: proposition prop:rgl-fast-rate (The fast rate)
Let $X$ satisfy the restricted eigenvalue condition on the support $S$ of $\beta^*$, of size $k$, with the constant $\kappa$. If $\lambda \ge 2 \lVert X^{\mathsf T} \varepsilon \rVert_\infty / n$, then
$$ \frac{1}{n} \lVert X(\hat\beta_\lambda - \beta^*) \rVert^2 \le \frac{9 k \lambda^2}{\kappa} , \qquad \lVert \hat\beta_\lambda - \beta^* \rVert \le \frac{3 \sqrt{k} \, \lambda}{\kappa} . $$
:::

::: lean prop:rgl-fast-rate
:::

P. Bickel, Y. Ritov and A. Tsybakov proved bounds of this form [@bickel2009]. With $\lambda$ of the order $\sigma \sqrt{\ln p / n}$, the fit error is of the order $\sigma^2 k \ln p / n$. Up to the factor $\ln p$, this is the error of least squares on the $k$ columns of $S$, as if we knew $S$. @exr:rgl-fast-rate proves the proposition from @eq:rgl-basic.

## Finding the support

A small error does not mean the right nonzero entries. For this the columns outside $S$ must not be well explained by the columns in $S$.

::: definition def:rgl-irrepresentable (Irrepresentable condition)
Let $X_S$ have independent columns, and let $\gamma \in (0, 1]$. The matrix $X$ satisfies the **irrepresentable condition** on $S$ with the constant $\gamma$ when
$$ \max_{j \notin S} \big\lVert (X_S^{\mathsf T} X_S)^{-1} X_S^{\mathsf T} x_j \big\rVert_1 \le 1 - \gamma . $$
:::

::: lean def:rgl-irrepresentable
:::

The vector $(X_S^{\mathsf T} X_S)^{-1} X_S^{\mathsf T} x_j$ holds the least squares coefficients of the column $j$ on the columns of $S$. The condition asks that each of them have a 1-norm below 1.

::: theorem thm:rgl-support (Support recovery) {lean="none: Mathlib has sub-Gaussian tails, but not the lasso, its optimality conditions or the primal-dual witness argument of the proof"}
Let $y = X\beta^* + \varepsilon$ with $\varepsilon \sim N(0, \sigma^2 I)$ and $\lVert x_j \rVert^2 \le n$ for each $j$. Let the smallest eigenvalue of $X_S^{\mathsf T} X_S / n$ be at least $c > 0$, and let $X$ satisfy the irrepresentable condition on $S$ with the constant $\gamma$. Let $\lambda \ge (8\sigma/\gamma) \sqrt{\ln p / n}$. There are constants $c_1, c_2 > 0$ such that, with probability at least $1 - c_1 e^{-c_2 n \lambda^2}$, the lasso has a unique minimizer, its support lies in $S$, and
$$ \max_{j \in S} \lvert \hat\beta_{\lambda, j} - \beta^*_j \rvert \le \lambda \Big( \frac{4\sigma}{\sqrt{c}} + \big\lVert (X_S^{\mathsf T} X_S / n)^{-1} \big\rVert_\infty \Big) . $$
If every $\lvert \beta^*_j \rvert$ with $j \in S$ is larger than this bound, the support of $\hat\beta_\lambda$ is $S$, with the signs of $\beta^*$.
:::

P. Zhao and B. Yu showed that the irrepresentable condition is almost necessary for the lasso to find the support [@zhao2006]. M. Wainwright gave the form above, and he showed that for a matrix $X$ with independent standard normal entries the lasso finds the support when $n$ exceeds about $2k \ln(p - k)$ and fails below it [@wainwright2009]. Here $\lVert \cdot \rVert_\infty$ of a matrix is its largest row sum of absolute values.

## A simulation

@fig:rgl-recovery tests these results on simulated data, not on the wines. Take $p = 200$, $\sigma = 0.5$, and $\beta^* = (1, -1, 1, -1, \dots)$ on the first $k$ coordinates and 0 elsewhere, for $k = 5$ and $k = 10$. For each $n = 20, 40, \dots, 300$ we run 100 trials. Trial $t$, for $t = 0, \dots, 99$, with $n$ rows uses the generator SplitMix64 of `examples/C5/cluster` with the seed $1000n + t$. It draws $X$ row by row with independent standard normal entries, then the noise. Each normal number comes from the polar method of @ex:sim-polar-method, which keeps the first number of each pair. The lasso uses $\lambda = 2\sigma\sqrt{2 \ln p / n}$ and coordinate descent from 0 to the tolerance $10^{-10}$. A trial succeeds when the nonzero coefficients are exactly the first $k$.

::: figure fig:rgl-recovery {fig=c5-rgl-recovery width=0.85}
Simulated data with $p = 200$ columns: the share of 100 trials in which the lasso finds exactly the true support, against the number $n$ of rows, for $k = 5$ (solid) and $k = 10$ (dashed) true coefficients. The ticks on the axis mark $2k \ln(p - k)$, 53 and 105.
:::

For $k = 5$ the share is 0 at $n = 20$, 0.48 at $n = 60$ and 0.94 at $n = 100$, and it is 1 from $n = 160$ on. For $k = 10$ it is 0 up to $n = 60$, 0.42 at $n = 100$ and 0.99 at $n = 200$. Each curve passes one half close to Wainwright's threshold. With $n < 200$ least squares cannot even be defined uniquely, yet the lasso finds the five or ten true columns among two hundred.

Our $\lambda$ is smaller than the theory asks, so the event $\lambda \ge 2\lVert X^{\mathsf T} \varepsilon \rVert_\infty / n$ held in 78 percent of the trials. In each trial where it held, the error of the fit was at most 0.29 times the bound $3\lambda k$ of @thm:rgl-slow-rate, since $\lVert \beta^* \rVert_1 = k$. The slow rate is a safe bound, not a sharp one.

## The elastic net and beyond

The lasso has two weak points. When two columns are nearly equal, it tends to keep one and drop the other, and which one depends on small changes in the data. When $p > n$, some minimizer has at most $n$ nonzero coefficients, so the lasso cannot keep more than $n$ columns. H. Zou and T. Hastie mixed in a ridge penalty [@zou2005].

::: definition def:rgl-elastic-net (Elastic net)
Let $\lambda > 0$ and $\alpha \in [0, 1]$. The **elastic net** minimizes
$$ \frac{1}{2n} \lVert y - Xb \rVert^2 + \lambda \Big( \alpha \lVert b \rVert_1 + \frac{1 - \alpha}{2} \lVert b \rVert^2 \Big) . $$ {#eq:rgl-elastic-net}
:::

::: lean def:rgl-elastic-net
:::

With $\alpha = 1$ it is the lasso, and with $\alpha = 0$ it is ridge regression with the weight $n\lambda$. For $\alpha < 1$ the objective is strictly convex, so the minimizer is unique, and equal columns get equal coefficients. @fig:rgl-elastic shows its ball: it keeps the corners of the 1-norm ball, which give zeros, and its sides bulge outward like those of the round ball. Coordinate descent needs one change, in @exr:rgl-elastic-update.

::: figure fig:rgl-elastic {fig=c5-rgl-elastic width=0.55}
Three balls through the points $(\pm 1, 0)$ and $(0, \pm 1)$: the 1-norm ball (solid), the elastic net ball with $\alpha = \frac12$ (dashed), and the round ball (dotted). The elastic net ball crosses the diagonal at $(0.581, 0.581)$.
:::

Columns can come in groups, such as the indicator columns of one categorical variable. The group lasso then penalizes the sum of the norms of the groups, and it keeps or drops each group as a whole. This chapter leaves out confidence intervals for the coefficients that the lasso chose, and nonconvex penalties that reduce the bias of soft thresholding. It also leaves out the lasso for logistic and other generalized linear models, which J. Friedman, T. Hastie and R. Tibshirani fit by the same coordinate descent [@friedman2010].

::: check chk:rgl-recovery
1. In @thm:rgl-slow-rate, what does the bound become when $\beta^* = 0$, and what does the lasso do then?
2. Check that the irrepresentable condition holds with $\gamma = 1$ when the columns outside $S$ are orthogonal to those in $S$.
3. For $p = 200$ and $k = 10$, how many rows does Wainwright's threshold ask for?
:::
