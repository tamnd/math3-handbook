---
title: Sketch and solve
---

A least squares problem with many more rows than columns can be replaced by a smaller one: multiply the matrix and the response by a random matrix with few rows. A subspace embedding guarantees a nearly optimal answer.

## The method and its guarantee

::: definition def:jll-sketch (Sketch and solve)
Let $X$ be an $n \times p$ matrix of rank $p$, let $y \in \mathbb{R}^n$, and let $\hat b$ minimize $\lVert Xb - y \rVert$ (@thm:normal-equations). Let $S$ be a random $m \times n$ matrix with $p \le m \le n$. The method **sketch-and-solve** returns a minimizer $\tilde b$ of
$$ \lVert S(Xb - y) \rVert = \lVert (SX) b - Sy \rVert , $$
a least squares problem with $m$ rows. The matrix $SX$ and the vector $Sy$ are the sketch of the problem.
:::

::: lean def:jll-sketch
:::

::: theorem thm:jll-sketch (Sarlós)
Let $S$ be an $\varepsilon$-subspace embedding for the column space of $[X \ y]$. Then $SX$ has rank $p$, so $\tilde b$ is unique, and
$$ \lVert X \tilde b - y \rVert^2 \le \frac{1 + \varepsilon}{1 - \varepsilon} \, \lVert X \hat b - y \rVert^2 . $$ {#eq:jll-sketch}
:::

::: proof
Let $V$ be the column space of $[X \ y]$. For each $b$, the residual $Xb - y = [X \ y] \begin{bmatrix} b \\ -1 \end{bmatrix}$ lies in $V$, and so does $Xc$ for each $c$. If $SXc = 0$, then $(1 - \varepsilon) \lVert Xc \rVert^2 \le \lVert SXc \rVert^2 = 0$ by @eq:jll-embedding, so $Xc = 0$ and $c = 0$, since $X$ has rank $p$. So $SX$ has rank $p$. Now
$$ (1 - \varepsilon) \lVert X \tilde b - y \rVert^2 \le \lVert S(X \tilde b - y) \rVert^2 \le \lVert S(X \hat b - y) \rVert^2 \le (1 + \varepsilon) \lVert X \hat b - y \rVert^2 . $$
The first and the last step are @eq:jll-embedding, and the middle step holds because $\tilde b$ minimizes the sketched residual.
:::

::: lean thm:jll-sketch
:::

T. Sarlós proved bounds of this kind [@sarlos2006]. By @thm:jll-subspace with $d = p + 1$, a Gaussian sketch with
$$ m \ge \frac{24}{\varepsilon^2} \Big( (p + 1) \ln 9 + \ln \frac{2}{\delta} \Big) $$
rows gives @eq:jll-sketch with probability at least $1 - \delta$, whatever $n$ is. In norms, the residual of $\tilde b$ is at most $\sqrt{(1 + \varepsilon)/(1 - \varepsilon)}$ times the least one.

::: algorithm alg:jll-sketch-ls (Sketched least squares)
1. draw an $m \times n$ matrix $S$ of independent signs
2. compute $SX$ and $Sy$
3. $\tilde b \leftarrow$ the least squares solution of $(SX) b \approx Sy$, by the QR factorization (@thm:least-squares-qr)
4. return $\tilde b$
:::

The function `SketchRatios` of `examples/C5/sketch/ls.go` draws one sign matrix, uses its first $m$ rows for each $m$ of a list, and returns the ratios of the residual norms. It leaves out the factor $1/\sqrt{m}$, which does not change $\tilde b$.

## Two problems

The first problem is simulated, with $n = 5000$ rows and $p = 10$ columns of independent standard normal numbers. The response of each row is the sum of its entries plus a standard normal noise (seed 13). The second problem is the wines of @sec:jll-subspace, with $[\mathbf{1} \ X]$ of $p = 12$ columns and the least residual $\lVert X \hat b - y \rVert = 25.815$. @fig:jll-sketch shows 20 sign sketches of each.

::: figure fig:jll-sketch {fig=c5-jll-sketch width=1}
Sketched least squares with sign matrices. Each dot is the ratio $\lVert X \tilde b - y \rVert / \lVert X \hat b - y \rVert$ for one of 20 sketches, with $m$ on a logarithmic scale. The line joins the middle values, the 11th of the 20 ratios. Left: the simulated problem (sketches with seed 14). Right: the wines (sketches with seed 16).
:::

At $m = 100$ the middle ratio is 1.052 for the simulated problem and 1.059 for the wines, and all 20 simulated ratios are at most 1.088. The ratios are much closer to 1 than the theorem promises, since the theorem asks the sketch to keep every vector of $V$.

## Cost and a preconditioner

A dense sign sketch costs $mnp$ additions, more than the $2np^2$ operations of a QR factorization when $m > 2p$. So sketching pays with a fast or a sparse sketch [@ailon2009], or when the rows arrive in a stream.

Let $S$ be an $\varepsilon$-subspace embedding for the column space of $X$, and let $SX = QR$. Then $\lVert c \rVert^2 = \lVert SXR^{-1}c \rVert^2$ lies within the factors $1 \pm \varepsilon$ of $\lVert XR^{-1}c \rVert^2$. So $R^{\mathsf T} R$ is a preconditioner for $X^{\mathsf T} X$ (@def:itm-preconditioner), and $XR^{-1}$ has a condition number (@def:condition-number) of at most $\sqrt{(1 + \varepsilon)/(1 - \varepsilon)}$. Conjugate gradients then reach the exact $\hat b$ in a count of steps that depends on $\varepsilon$ and the accuracy only.

::: check chk:jll-sketch
1. Why does each residual $Xb - y$ lie in the column space of $[X \ y]$?
2. Why does the factor $1/\sqrt{m}$ of a sketch not change $\tilde b$?
3. For $\varepsilon = 0.5$, what bound does @eq:jll-sketch give for the ratio of the residual norms?
:::
