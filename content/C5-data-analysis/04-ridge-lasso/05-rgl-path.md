---
title: The lasso path
---

As $\lambda$ falls from a large value to 0, the lasso moves from $b = 0$ to least squares. This section proves that it moves along straight pieces, and computes the pieces exactly.

::: definition def:rgl-path (Regularization path)
Suppose that @eq:rgl-lasso has a unique minimizer $\hat\beta_\lambda$ for every $\lambda > 0$. The **regularization path** of the lasso, or the lasso path, is the map $\lambda \mapsto \hat\beta_\lambda$ on $(0, \infty)$.
:::

::: lean def:rgl-path
:::

## The start and the fit

::: proposition prop:rgl-lambda-max (The largest useful weight)
The vector $0$ minimizes @eq:rgl-lasso if and only if
$$ \lambda \ge \lambda_{\max} = \frac{1}{n} \lVert X^{\mathsf T} y \rVert_\infty . $$ {#eq:rgl-lambda-max}
:::

::: proof
At $\hat b = 0$ the residual is $y$, and every coefficient is 0. So @eq:rgl-kkt asks for $\lvert x_j^{\mathsf T} y \rvert / n \le \lambda$ for each $j$, which is @eq:rgl-lambda-max. This is @prop:prox-lasso-zero after the scaling of @eq:rgl-lasso.
:::

::: lean prop:rgl-lambda-max
:::

For standardized columns, $x_j^{\mathsf T} y / n$ is the covariance of the measurement $j$ with the quality. On the wines $\lambda_{\max} = 0.394$, the covariance of alcohol. Volatile acidity follows with $-0.318$.

When $X$ has more columns than rows, the lasso can have many minimizers. Their fits agree.

::: proposition prop:rgl-fit-unique (The fit is unique)
Let $\lambda > 0$. All minimizers of @eq:rgl-lasso have the same fitted values $X \hat b$ and the same 1-norm. So the vector $X^{\mathsf T} (y - X\hat b)/n$ and the set $E = \{ j : \lvert x_j^{\mathsf T} (y - X\hat b) \rvert / n = \lambda \}$ are the same for all of them.
:::

::: proof
Let $\hat b$ and $\tilde b$ be minimizers with the least value $m$, and suppose that $X\hat b \ne X\tilde b$. The function $u \mapsto \lVert y - u \rVert^2$ is strictly convex, and $\lVert \cdot \rVert_1$ is convex. So at the midpoint $c = (\hat b + \tilde b)/2$,
$$ F(c) < \frac12 F(\hat b) + \frac12 F(\tilde b) = m , $$
which is impossible. So $X\hat b = X\tilde b$, the two quadratic parts are equal, and the equality $F(\hat b) = F(\tilde b)$ gives $\lVert \hat b \rVert_1 = \lVert \tilde b \rVert_1$. The residual is the same, and so are the covariances and $E$.
:::

::: lean prop:rgl-fit-unique
:::

By @eq:rgl-kkt, every nonzero coefficient of every minimizer has its index in $E$. The coefficients themselves can differ: with two equal columns, any split of a coefficient between them with the same signs gives the same $F$. R. J. Tibshirani showed that the minimizer is unique when the columns are in general position, which holds with probability 1 when the entries of $X$ have a continuous law [@tibshirani2013]. If $X$ has rank $p$, as for the wines, uniqueness is clear from the strict convexity of $F$.

## Straight pieces

::: theorem thm:rgl-path-linear (The path is piecewise linear) {lean="none: this library has only that the path is zero for large λ, not that it is piecewise linear"}
Suppose that @eq:rgl-lasso has a unique minimizer $\hat\beta_\lambda$ for every $\lambda > 0$. Then there are finitely many knots $0 < \lambda_K < \dots < \lambda_1 = \lambda_{\max}$ such that $\lambda \mapsto \hat\beta_\lambda$ is affine on each interval between consecutive knots and on $(0, \lambda_K]$, and $\hat\beta_\lambda = 0$ for $\lambda \ge \lambda_{\max}$. The path is continuous.
:::

::: proof
Fix a set $A$ of indices whose columns $X_A$ are linearly independent, and signs $s \in \{-1, 1\}^A$. For $\lambda > 0$ let $b(\lambda)$ be 0 outside $A$ and
$$ b_A(\lambda) = (X_A^{\mathsf T} X_A)^{-1} \big( X_A^{\mathsf T} y - n\lambda s \big) $$ {#eq:rgl-piece}
on $A$. This is affine in $\lambda$, and so is its residual $r(\lambda) = y - X_A b_A(\lambda)$. By construction $X_A^{\mathsf T} r(\lambda)/n = \lambda s$. So by @eq:rgl-kkt the vector $b(\lambda)$ is the minimizer exactly when $s_j b_j(\lambda) \ge 0$ for $j \in A$ and $\lvert x_k^{\mathsf T} r(\lambda) \rvert / n \le \lambda$ for $k \notin A$. These are finitely many inequalities between affine functions of $\lambda$. So the set $\Lambda(A, s)$ of the $\lambda > 0$ where they hold is an interval, closed in $(0, \infty)$, and on it $\hat\beta_\lambda = b(\lambda)$ is affine.

Every $\lambda > 0$ lies in some $\Lambda(A, s)$. Take for $A$ the support of $\hat\beta_\lambda$ and for $s$ its signs. Suppose that $X_A c = 0$ for some $c \ne 0$ on $A$. For small $\lvert t \rvert$ the vector $\hat\beta_\lambda + tc$ has the same fit and the same signs, and its 1-norm is $\lVert \hat\beta_\lambda \rVert_1 + t s^{\mathsf T} c$. Minimality forces $s^{\mathsf T} c = 0$, and then all these vectors are minimizers, against uniqueness. So $X_A$ has independent columns.

There are at most $3^p$ pairs $(A, s)$, and their intervals cover $(0, \infty)$. Let the knots be their finitely many endpoints. An interval between consecutive knots has no endpoint inside, so any $\Lambda(A, s)$ that meets it contains it, and the path is affine there. At a knot $\kappa$, the interval to its right lies in some closed $\Lambda(A, s)$, which then contains $\kappa$, so the path is continuous from the right. The same holds from the left. The last statement is @prop:rgl-lambda-max.
:::

On a piece with the active set $A$ and the signs $s$, @eq:rgl-piece shows that the coefficients move with the slope $-n (X_A^{\mathsf T} X_A)^{-1} s$ as $\lambda$ grows. A knot comes when a coefficient reaches 0 or when a covariance outside $A$ reaches $\pm\lambda$.

## Least angle regression

The proof says how to follow the path. Start at $\lambda_{\max}$ with $b = 0$ and the active set of the column with the largest covariance in absolute value. Move along the current piece until the next event, update $A$ and $s$, and repeat. This is **least angle regression** (LARS) with the lasso modification of B. Efron, T. Hastie, I. Johnstone and R. Tibshirani [@efron2004]. Along each piece all the active covariances stay equal to $\pm\lambda$, so the fit moves at equal angles to the active columns.

::: algorithm alg:rgl-lars (Least angle regression for the lasso)
Input: $X$ with $n \ge p$ and rank $p$, the response $y$.
1. $c \leftarrow X^{\mathsf T} y / n$, $\lambda \leftarrow \lVert c \rVert_\infty$, $b \leftarrow 0$, $A \leftarrow \{ j \}$ for a $j$ with $\lvert c_j \rvert = \lambda$, and $s_j \leftarrow \operatorname{sign} c_j$
2. while $\lambda > 0$:
3. | $d_A \leftarrow (X_A^{\mathsf T} X_A / n)^{-1} s$ and $a \leftarrow X^{\mathsf T} X_A d_A / n$
4. | for each $k \notin A$: the step $\gamma_k$ is the least $\gamma \in (0, \lambda]$ with $c_k - \gamma a_k = \pm(\lambda - \gamma)$, if any
5. | for each $j \in A$: the step $\gamma_j$ is $-b_j/d_j$ when this lies in $(0, \lambda]$
6. | $\gamma \leftarrow$ the least of these steps and of $\lambda$
7. | $b_A \leftarrow b_A + \gamma d_A$, $c \leftarrow c - \gamma a$ and $\lambda \leftarrow \lambda - \gamma$
8. | if a step $\gamma_k$ of line 4 attains $\gamma$: add $k$ to $A$ with $s_k \leftarrow \operatorname{sign} c_k$
9. | if a step $\gamma_j$ of line 5 attains $\gamma$: remove $j$ from $A$
10. return the knots $\lambda$ and the vectors $b$ at them
:::

Line 3 gives the direction of the piece: by @eq:rgl-piece, $b_A$ moves by $d_A$ per unit fall of $\lambda$. Line 9 is the lasso modification. Without it, LARS keeps every variable once it enters, and it gives a different path. The method `Lars` of `examples/C5/shrink/lars.go` solves the system of line 3 by an LU factorization, and each piece costs $O(np)$ operations plus the solve.

## The path of the wines

@fig:rgl-lasso-path draws the path of the wines. Alcohol enters at $\lambda_{\max} = 0.394$, volatile acidity at 0.298 and sulphates at 0.1492. Then total sulfur dioxide enters at 0.0745, chlorides at 0.0717, fixed acidity at 0.0624 and pH at 0.0571. Fixed acidity leaves at 0.0418. Free sulfur dioxide enters at 0.01435, citric acid at 0.0113 and residual sugar at 0.00859. Fixed acidity enters again at 0.00675, and density last, at 0.00148. At $\lambda = 0$ the path ends at least squares.

::: figure fig:rgl-lasso-path {fig=c5-rgl-lasso-path width=0.9}
The lasso path of the training wines: the eleven coefficients against $\lambda$ from $\lambda_{\max} = 0.394$ to $\lambda_{\max}/1000$, on a logarithmic scale that falls to the right. Coloured as in @fig:rgl-ridge-path. The dashed line marks $\lambda = 0.0298$.
:::

The exit and the return of fixed acidity show that the lasso does not add variables in a fixed order. Fixed acidity enters after chlorides, and pH enters next. Fixed acidity has a strong negative correlation with pH. As the coefficient of pH grows, pH explains part of what fixed acidity explained, and the covariance of fixed acidity with the residual falls below $\lambda$. Coordinate descent with warm starts from @sec:rgl-coordinate agrees with LARS at every knot to within $10^{-8}$.

::: check chk:rgl-path
1. With standardized columns, what does $\lambda_{\max}$ tell us about the correlations of the measurements with the quality?
2. Give two different minimizers of the lasso when $X$ has two equal columns and $\lambda < \lambda_{\max}$.
3. How many coefficients of the wines are nonzero at $\lambda = 0.05$, and which ones?
:::
