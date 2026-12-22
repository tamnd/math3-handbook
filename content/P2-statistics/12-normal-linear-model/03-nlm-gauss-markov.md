---
title: The Gauss-Markov theorem
---

@ex:nlm-slopes found three unbiased estimators of the slope, and least squares had the smallest variance. This section proves the **Gauss-Markov theorem**: no linear unbiased estimator can do better, for any design and any linear function of the coefficients. The proof is one application of the theorem of Pythagoras.

## The theorem

As in @sec:nlm-linear-unbiased, the errors satisfy $E\boldsymbol{\varepsilon} = \mathbf{0}$ and $\operatorname{Cov}\boldsymbol{\varepsilon} = \sigma^2 I_n$, and they need not be normal. The design matrix $X$ has rank $p$, and $\hat{\boldsymbol{\beta}} = (X^{\mathsf T}X)^{-1}X^{\mathsf T}\mathbf{Y}$.

::: theorem thm:nlm-gauss-markov (Gauss-Markov theorem)
Assume $\mathbf{Y} = X\boldsymbol{\beta} + \boldsymbol{\varepsilon}$, with $\operatorname{rank} X = p$, $E\boldsymbol{\varepsilon} = \mathbf{0}$ and $\operatorname{Cov}\boldsymbol{\varepsilon} = \sigma^2 I_n$.

1. For every $\mathbf{a} \in \mathbb{R}^p$, the estimator $\mathbf{a}^{\mathsf T}\hat{\boldsymbol{\beta}}$ is the best linear unbiased estimator of $\mathbf{a}^{\mathsf T}\boldsymbol{\beta}$. Every other linear unbiased estimator of $\mathbf{a}^{\mathsf T}\boldsymbol{\beta}$ has a strictly larger variance.
2. If $C$ is a $p \times n$ matrix with $CX = I_p$, then $\tilde{\boldsymbol{\beta}} = C\mathbf{Y}$ is unbiased for $\boldsymbol{\beta}$, and $\operatorname{Cov}\tilde{\boldsymbol{\beta}} - \operatorname{Cov}\hat{\boldsymbol{\beta}}$ is positive semidefinite.
:::

::: proof
1. Let $\mathbf{c}_* = X(X^{\mathsf T}X)^{-1}\mathbf{a}$. Then $\mathbf{c}_*^{\mathsf T}\mathbf{Y} = \mathbf{a}^{\mathsf T}\hat{\boldsymbol{\beta}}$, and $X^{\mathsf T}\mathbf{c}_* = \mathbf{a}$, so this estimator is unbiased by @eq:nlm-unbiased. Let $\mathbf{c}^{\mathsf T}\mathbf{Y}$ be any linear unbiased estimator of $\mathbf{a}^{\mathsf T}\boldsymbol{\beta}$, and put $\mathbf{d} = \mathbf{c} - \mathbf{c}_*$. Then $X^{\mathsf T}\mathbf{d} = \mathbf{a} - \mathbf{a} = \mathbf{0}$, so $\mathbf{d}$ is orthogonal to every column of $X$. The vector $\mathbf{c}_*$ is a combination of the columns of $X$, so $\mathbf{c}_*^{\mathsf T}\mathbf{d} = 0$ and
$$ \operatorname{Var}\mathbf{c}^{\mathsf T}\mathbf{Y} = \sigma^2\lVert \mathbf{c}_* + \mathbf{d} \rVert^2 = \sigma^2\lVert \mathbf{c}_* \rVert^2 + \sigma^2\lVert \mathbf{d} \rVert^2 \ge \operatorname{Var}\mathbf{a}^{\mathsf T}\hat{\boldsymbol{\beta}} . $$
Equality holds only if $\mathbf{d} = \mathbf{0}$, that is, $\mathbf{c} = \mathbf{c}_*$.
2. The mean is $E\,C\mathbf{Y} = CX\boldsymbol{\beta} = \boldsymbol{\beta}$. Let $A = (X^{\mathsf T}X)^{-1}X^{\mathsf T}$ and $D = C - A$. Then $DX = CX - AX = I_p - I_p = 0$. So $AD^{\mathsf T} = (X^{\mathsf T}X)^{-1}(DX)^{\mathsf T} = 0$ and $DA^{\mathsf T} = 0$. Therefore
$$ \operatorname{Cov}\tilde{\boldsymbol{\beta}} = \sigma^2 CC^{\mathsf T} = \sigma^2(A + D)(A + D)^{\mathsf T} = \sigma^2 AA^{\mathsf T} + \sigma^2 DD^{\mathsf T} = \operatorname{Cov}\hat{\boldsymbol{\beta}} + \sigma^2 DD^{\mathsf T} . $$
The matrix $DD^{\mathsf T}$ is positive semidefinite, since $\mathbf{u}^{\mathsf T}DD^{\mathsf T}\mathbf{u} = \lVert D^{\mathsf T}\mathbf{u} \rVert^2 \ge 0$.
:::

::: lean thm:nlm-gauss-markov
:::

The two parts say the same thing. Part 2 gives $\mathbf{a}^{\mathsf T}(\operatorname{Cov}\tilde{\boldsymbol{\beta}} - \operatorname{Cov}\hat{\boldsymbol{\beta}})\mathbf{a} \ge 0$, which is part 1 for the estimator $\mathbf{a}^{\mathsf T}C\mathbf{Y}$. Conversely, part 1 for every $\mathbf{a}$ gives part 2, by @def:positive-semidefinite. The matrix form has more uses. It says that the trace of $\operatorname{Cov}\tilde{\boldsymbol{\beta}}$, the sum of the variances of the coordinates, is at least that of least squares. It also says that every ellipsoid of the form $\{\mathbf{b} : \mathbf{b}^{\mathsf T}\Sigma^{-1}\mathbf{b} \le k\}$ for $\hat{\boldsymbol{\beta}}$ lies inside the one for $\tilde{\boldsymbol{\beta}}$ (@exr:nlm-ellipsoid-order).

The vector $\mathbf{c}_*$ is the shortest solution of $X^{\mathsf T}\mathbf{c} = \mathbf{a}$. The solutions form a translate of the [[orthogonal-complement|orthogonal complement]] of the [[column-space|column space]] of $X$, and the shortest one is the only solution in the column space. This is the picture of @ex:nlm-weighted-means in every dimension.

::: example ex:nlm-endpoint (The end-point line against least squares)
For the spring, fit a line through the end points: the slope $\tilde\beta_1 = \frac{Y_5 - Y_1}{4}$, and the intercept $\tilde\beta_0 = \bar{Y} - 3\tilde\beta_1$, so that the line passes through $(3, \bar Y)$. Both are linear and unbiased. A direct computation gives
$$ \operatorname{Cov}\tilde{\boldsymbol{\beta}} = \sigma^2 \begin{pmatrix} 1.325 & -0.375 \\ -0.375 & 0.125 \end{pmatrix} , \qquad \operatorname{Cov}\hat{\boldsymbol{\beta}} = \sigma^2 \begin{pmatrix} 1.1 & -0.3 \\ -0.3 & 0.1 \end{pmatrix} . $$
The difference is $0.025\,\sigma^2 \begin{pmatrix} 9 & -3 \\ -3 & 1 \end{pmatrix}$, which is positive semidefinite of rank 1. It vanishes in the direction $\mathbf{a} = (1, 3)$: both estimators give $\bar Y$ for the mean response $\beta_0 + 3\beta_1$ at $x = 3$, so they agree there.
:::

@fig:nlm-gauss-markov shows the matrix form in a simulation. The two clouds have the same center, since both estimators are unbiased. The least squares cloud is narrower in every direction except one.

::: figure fig:nlm-gauss-markov {fig=p2-nlm-gauss-markov width=1}
The estimates $(\tilde\beta_0, \tilde\beta_1)$ of the end-point line and $(\hat\beta_0, \hat\beta_1)$ of least squares for 300 simulated sets of five spring readings, with $\boldsymbol{\beta} = (1.3, 0.9)$, $\sigma = 0.8$ and normal errors (seed 12). The curves are the ellipses that contain 95 percent of each normal law. The least squares ellipse lies inside the other one and touches it at two points, where the direction $(1, 3)$ of @ex:nlm-endpoint gives equal variances.
:::

## What the theorem does not say

The theorem compares least squares with linear unbiased estimators only. Two kinds of rivals lie outside the class.

Biased estimators can have a smaller mean squared error. Ridge regression (@thm:ols-ridge-mse) shrinks $\hat{\boldsymbol{\beta}}$ toward $\mathbf{0}$, adds a bias, and removes more variance than the square of the bias when the columns of $X$ are close to dependent. This does not contradict the theorem, since [[ridge-regression|ridge regression]] is not unbiased.

Nonlinear estimators can have a smaller variance when the errors are not normal. If the errors have heavy tails, a median of the $Y_i$ estimates the center of a symmetric law better than the mean, and fits that resist outliers beat least squares. P7 Mathematical Statistics treats these fits and their large-sample theory.

Under normal errors, the second gap closes. By @sec:nlm-model, the pair $(\hat{\boldsymbol{\beta}}, \operatorname{RSS})$ is sufficient and complete. The estimator $\mathbf{a}^{\mathsf T}\hat{\boldsymbol{\beta}}$ is an unbiased function of this pair, so by the theorem of Lehmann and Scheffé (@thm:pest-lehmann-scheffe) it has the smallest variance among all unbiased estimators of $\mathbf{a}^{\mathsf T}\boldsymbol{\beta}$, linear or not. For the same reason $s^2$ is the best unbiased estimator of $\sigma^2$.

::: pitfall pit:nlm-best-in-class (Best linear unbiased does not mean best)
The word best in BLUE refers to a small class. With heavy-tailed errors, least squares can be far worse than a fit that resists outliers, and with nearly dependent columns, a ridge fit can have a much smaller mean squared error. The theorem is a reason to use least squares when the errors are close to normal and the design is well conditioned. It is not a proof that least squares is the right choice for every data set.
:::

## The name

Gauss gave the theorem in his memoir on the combination of observations, published in parts in 1821 and 1823 [@gauss1995]. This was his second justification of least squares. The first, in 1809, assumed normal errors and found the most probable values; the second needed no law for the errors, only their variances. In 1934 Jerzy Neyman called the result the Markoff theorem, because he believed that Russian work had been overlooked [@neyman1934; @miller2026g]. Robin Plackett showed in 1949 that Markov had not gone beyond Gauss [@plackett1949]. The compromise name Gauss-Markov became standard after the books of the 1950s [@miller2026g].

::: check chk:nlm-gauss-markov
1. In @ex:nlm-endpoint, find the variance of $\tilde\beta_0 + 3\tilde\beta_1$ and of $\hat\beta_0 + 3\hat\beta_1$.
2. Which condition of the theorem fails for the ridge estimator?
3. Why does the proof of part 1 need $\operatorname{Cov}\boldsymbol{\varepsilon} = \sigma^2 I_n$ and not only $E\boldsymbol{\varepsilon} = \mathbf{0}$?
:::
