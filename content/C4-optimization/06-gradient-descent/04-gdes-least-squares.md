---
title: Least squares as a test problem
---

The least squares problem is the test problem of the rest of C4. Its constants $L$ and $\mu$ are squares of singular values, so the rates of @sec:gdes-convex and @sec:gdes-strong give exact predictions. It also shows a new effect: on noisy data the iterates first come near the true solution and then move away, so an early stop gives a better answer than the exact minimizer.

## The constants

Let $A$ be an $m \times n$ matrix and $b \in \mathbb{R}^m$, and let
$$ f(x) = \frac12 \lVert Ax - b \rVert^2 , \qquad \nabla f(x) = A^{\mathsf T} (Ax - b) , \qquad \nabla^2 f(x) = A^{\mathsf T} A . $$ {#eq:gdes-ls}
The minimizers of $f$ are the [[least-squares-solution|least squares solutions]] of $Ax = b$. Let $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_n \ge 0$ be the [[singular-value|singular values]] of $A$, with $\sigma_i = 0$ for $i > m$ when $m < n$.

::: proposition prop:gdes-least-squares-constants (The constants of least squares) {lean="none: the proof needs singular values of matrices, which Mathlib does not link to smoothness constants"}
The function $f$ of @eq:gdes-ls is convex and L-smooth with $L = \sigma_1^2$, and this is the least such $L$. It is strongly convex if and only if $A$ has the rank $n$, and then the best modulus is $\mu = \sigma_n^2$, so that
$$ \kappa = \frac{L}{\mu} = \Big( \frac{\sigma_1}{\sigma_n} \Big)^2 . $$
:::

::: proof
The Hessian $A^{\mathsf T} A$ does not depend on $x$. By the singular value decomposition (@thm:svd), $A = U \Sigma V^{\mathsf T}$ with orthogonal $U$ and $V$, so $A^{\mathsf T} A = V (\Sigma^{\mathsf T} \Sigma) V^{\mathsf T}$, and the eigenvalues of $A^{\mathsf T} A$ are $\sigma_1^2, \dots, \sigma_n^2$. Thus $\sigma_n^2 I \preceq A^{\mathsf T} A \preceq \sigma_1^2 I$, and the eigenvectors $v_1$ and $v_n$ show that neither bound can be improved. So $f$ is convex, and @prop:cvxf-hessian-bounds gives $L = \sigma_1^2$. If the rank is $n$, then $\sigma_n > 0$ and the same proposition gives $\mu = \sigma_n^2$. If the rank is less than $n$, there is a $v \ne 0$ with $Av = 0$. Then $f(x + sv) = f(x)$ for all $s$, so $f$ is constant on a line, and a strongly convex function is not.
:::

For a square invertible $A$ the ratio $\sigma_1 / \sigma_n$ is the [[condition-number|condition number]] $\kappa(A)$, so the condition number of $f$ is $\kappa(A)^2$. By @cor:gdes-iteration-count, $\kappa(A) = 10^3$ means about $2.3 \cdot 10^6$ steps of size $1/L$ per decimal digit.

The ridge penalty adds $\frac{\lambda}{2} \lVert x \rVert^2$ with $\lambda > 0$:
$$ f_\lambda(x) = \frac12 \lVert Ax - b \rVert^2 + \frac{\lambda}{2} \lVert x \rVert^2 , \qquad \nabla^2 f_\lambda = A^{\mathsf T} A + \lambda I . $$ {#eq:gdes-ridge}
The eigenvalues of the Hessian move up by $\lambda$, so $f_\lambda$ is strongly convex for every $A$, with
$$ \kappa = \frac{\sigma_1^2 + \lambda}{\sigma_n^2 + \lambda} \le 1 + \frac{\sigma_1^2}{\lambda} . $$
A larger $\lambda$ gives a better rate but a minimizer farther from the least squares solutions.

The function `LeastSquares` of the package `gradient` computes $\nabla f(x)$ as $A^{\mathsf T} r$ with the residual $r = Ax - b$. Each step costs one product with $A$ and one with $A^{\mathsf T}$, and the matrix $A^{\mathsf T} A$ is never formed.

## The Landweber iteration

With a fixed step $t$, gradient descent on @eq:gdes-ls is
$$ x_{k+1} = x_k - t A^{\mathsf T} (A x_k - b) . $$ {#eq:gdes-landweber}
This is the [Landweber iteration]{.idx}, which L. Landweber studied in 1951 for integral equations of the first kind [@landweber1951].

The singular value decomposition solves @eq:gdes-landweber in closed form. Let $r$ be the rank of $A$, and write $A = \sum_{i = 1}^{r} \sigma_i u_i v_i^{\mathsf T}$ with orthonormal $u_1, \dots, u_r$ in $\mathbb{R}^m$ and an orthonormal basis $v_1, \dots, v_n$ of $\mathbb{R}^n$. Put $z_i = v_i^{\mathsf T} x$ and $c_i = u_i^{\mathsf T} b$. For $i \le r$ we have $v_i^{\mathsf T} A^{\mathsf T} (Ax - b) = \sigma_i (\sigma_i z_i - c_i)$, and for $i > r$ the vector $v_i$ is in the null space of $A$, so $v_i^{\mathsf T} A^{\mathsf T} = (A v_i)^{\mathsf T} = 0$. In these coordinates the iteration splits into $n$ scalar iterations:
$$ z_{k+1, i} - \frac{c_i}{\sigma_i} = (1 - t \sigma_i^2) \Big( z_{k, i} - \frac{c_i}{\sigma_i} \Big) \quad (i \le r) , \qquad z_{k+1, i} = z_{k, i} \quad (i > r) . $$
From $x_0 = 0$ this gives
$$ x_k = \sum_{i = 1}^{r} \varphi_i^{(k)} \, \frac{u_i^{\mathsf T} b}{\sigma_i} \, v_i , \qquad \varphi_i^{(k)} = 1 - (1 - t \sigma_i^2)^k . $$ {#eq:gdes-filter}
Let $0 < t < 2 / \sigma_1^2 = 2/L$. Then $\lvert 1 - t \sigma_i^2 \rvert < 1$ for every $i \le r$, so each $\varphi_i^{(k)}$ tends to $1$, and $x_k$ tends to $\sum_{i \le r} (u_i^{\mathsf T} b / \sigma_i) v_i = A^{+} b$. By @thm:pseudoinverse this is the least squares solution of least norm, the one given by the [[pseudoinverse|pseudoinverse]]. This holds also when the rank is less than $n$, since the iterates stay in the span of $v_1, \dots, v_r$.

For $t \le 1/L$ all the factors lie in $[0, 1]$, and the sum @eq:gdes-filter is a filtered solution in the sense of C3 (@eq:svdc-filtered), and the numbers $\varphi_i^{(k)}$ are its filter factors. When $t \sigma_i^2 k$ is small, $\varphi_i^{(k)} \approx k t \sigma_i^2$; when it is large, $\varphi_i^{(k)} \approx 1$. The ridge penalty @eq:gdes-ridge gives the filter factors $\sigma_i^2 / (\sigma_i^2 + \lambda)$ (@thm:svdc-filter, with $\lambda^2$ in place of $\lambda$), with the same two regimes and the change at $\sigma_i^2 = \lambda$. So $k$ steps act roughly like the ridge penalty with $\lambda = 1/(tk)$: the number of steps is a regularization parameter [@hansen2010].

## Early stopping

Suppose that the data come from a true solution $\bar x$ with an error: $b = A \bar x + e$. For a square invertible $A$,
$$ A^{-1} b = \bar x + \sum_{i = 1}^{n} \frac{u_i^{\mathsf T} e}{\sigma_i} \, v_i . $$
When some $\sigma_i$ are tiny, the exact solution is useless. The filter factors of @eq:gdes-filter hold these components back: the noise term of the component $i$ in $x_k$ has the size $\varphi_i^{(k)} \lvert u_i^{\mathsf T} e \rvert / \sigma_i$, and by Bernoulli's inequality $\varphi_i^{(k)} \le k t \sigma_i^2$, so this size is at most $k t \sigma_i \lvert u_i^{\mathsf T} e \rvert$. The early iterates fit the components with large $\sigma_i$ and take in those with small $\sigma_i$ only after about $1/(t \sigma_i^2)$ steps. The error $\lVert x_k - \bar x \rVert$ falls first and rises later. This behaviour is called [semiconvergence]{.idx}.

We test this on the Hilbert matrix $H$ of order $10$, with the entries $h_{ij} = 1/(i + j - 1)$. Its singular values are its eigenvalues, from $\sigma_1 = 1.7519$ down to $\sigma_{10} = 1.09 \cdot 10^{-13}$, so $\kappa \approx 2.6 \cdot 10^{26}$ and @thm:gdes-strong-rate says nothing useful. Let $\bar x = (1, \dots, 1)$ and $b = H \bar x + e$ with $e_i = 0.01 (-1)^{i + 1} \lVert H \bar x \rVert / \sqrt{10}$, an error of one percent. The exact solution $H^{-1} b$ has the error $\lVert H^{-1} b - \bar x \rVert \approx 2.9 \cdot 10^{11}$.

Gradient descent with $t = 1/L$ from $x_0 = 0$ does much better. The error is $\sqrt{10}$ at $k = 0$, $1.23$ at $k = 10$ and $0.339$ at $k = 1000$, least, $0.191$, at $k = 2949$, and then grows to $1.16$ at $k = 10^5$ and $4.77$ at $k = 10^6$ (`TestSemiconvergence`). @fig:gdes-least-squares (a) draws the error, and panel (b) explains it. At $k = 2949$ the filter factor passes $\frac12$ near $\sigma = \sigma_1 \sqrt{(\log 2)/k} \approx 0.027$, so only the three largest singular values, $1.75$, $0.343$ and $0.0357$, are fitted. The other seven carry mostly noise and are held back. After $10^6$ steps the cut is near $0.0015$, and one more noisy component has come in.

::: figure fig:gdes-least-squares {fig=c4-gdes-least-squares width=0.95}
Gradient descent with the step $1/L$ on $\frac12 \lVert Hx - b \rVert^2$, where $H$ is the Hilbert matrix of order $10$ and $b$ has an error of one percent. (a) The error $\lVert x_k - \bar x \rVert$ against $k$ on a logarithmic scale. (b) The filter factor $\varphi(\sigma) = 1 - (1 - \sigma^2/L)^k$ for $k = 10$, $2949$ and $10^6$, with dots at the ten singular values of $H$ for $k = 2949$.
:::

In practice $\bar x$ is not known, and a rule must pick the stop from the data. Suppose that the size $\delta$ of the error $e$ is known. The [discrepancy principle]{.idx} stops at the first $k$ with $\lVert A x_k - b \rVert \le \tau \delta$, for a fixed $\tau$ a little above $1$. It is useless to fit the data more closely than the noise. Hansen describes this rule and others [@hansen2010]. @sec:gdes-link-c1 compares the Landweber iteration with methods for the normal equations.

::: check chk:gdes-least-squares
Let $A = \operatorname{diag}(2, \frac12)$ and $b = (2, 1)$. Find $L$, $\mu$ and $\kappa$ for $f(x) = \frac12 \lVert Ax - b \rVert^2$, and the minimizer. Run the Landweber iteration with $t = 1/L$ from $x_0 = 0$ in closed form. After how many steps is the second coordinate at least half of its limit?
:::
