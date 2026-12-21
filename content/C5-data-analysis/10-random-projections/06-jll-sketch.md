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

::: theorem thm:jll-sketch (Sarlós)
Let $S$ be an $\varepsilon$-subspace embedding for the column space of $[X \ y]$. Then $SX$ has rank $p$, so $\tilde b$ is unique, and
$$ \lVert X \tilde b - y \rVert^2 \le \frac{1 + \varepsilon}{1 - \varepsilon} \, \lVert X \hat b - y \rVert^2 . $$ {#eq:jll-sketch}
:::

::: proof
Let $V$ be the column space of $[X \ y]$. For each $b$, the residual $Xb - y = [X \ y] \begin{bmatrix} b \\ -1 \end{bmatrix}$ lies in $V$, and so does $Xc$ for each $c$. If $SXc = 0$, then $(1 - \varepsilon) \lVert Xc \rVert^2 \le \lVert SXc \rVert^2 = 0$ by @eq:jll-embedding, so $Xc = 0$ and $c = 0$, since $X$ has rank $p$. So $SX$ has rank $p$. Now
$$ (1 - \varepsilon) \lVert X \tilde b - y \rVert^2 \le \lVert S(X \tilde b - y) \rVert^2 \le \lVert S(X \hat b - y) \rVert^2 \le (1 + \varepsilon) \lVert X \hat b - y \rVert^2 . $$
The first and the last step are @eq:jll-embedding, and the middle step holds because $\tilde b$ minimizes the sketched residual.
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

The function `SketchRatios` draws one sign matrix, uses its first $m$ rows for each $m$ of a list, and returns the ratios of the residual norms. It leaves out the factor $1/\sqrt{m}$, which does not change $\tilde b$.

```go file=examples/C5/sketch/ls.go region=jll-sketch-ls
// SketchRatios draws a sign matrix S with the largest size in ms as its number of rows, and for each m in ms solves
// the least squares problem on the first m rows of S X and S y. It returns ||X b_m - y|| / ||X b - y|| for each m,
// where b is the exact solution. The factor 1/sqrt(m) of S changes no solution and is left out.
func SketchRatios(r *cluster.Rng, X [][]float64, y []float64, ms []int) []float64 {
    best := Residual(X, Solve(X, y), y)
    S := Signs(r, ms[len(ms)-1], len(X))
    SA := Mul(S, Augment(X, y))
    d := len(X[0])
    out := make([]float64, len(ms))
    for c, m := range ms {
        SX, Sy := make([][]float64, m), make([]float64, m)
        for i := range m {
            SX[i], Sy[i] = SA[i][:d], SA[i][d]
        }
        out[c] = Residual(X, Solve(SX, Sy), y) / best
    }
    return out
}
```

## Two problems

The first problem is simulated, with $n = 5000$ rows and $p = 10$ columns of independent standard normal numbers. The response of each row is the sum of its entries plus a standard normal noise (seed 13). The second problem is the wines of @sec:jll-subspace, with $[\mathbf{1} \ X]$ of $p = 12$ columns and the least residual $\lVert X \hat b - y \rVert = 25.815$. @fig:jll-sketch shows 20 sign sketches of each.

::: figure fig:jll-sketch {fig=c5-jll-sketch width=1}
Sketched least squares with sign matrices. Each dot is the ratio $\lVert X \tilde b - y \rVert / \lVert X \hat b - y \rVert$ for one of 20 sketches and one number $m$ of rows, with $m$ on a logarithmic scale. The line joins the middle values, the 11th of the 20 ratios in increasing order. Left: the simulated problem with $n = 5000$ and $p = 10$ (seed 13, sketches with seed 14). Right: the 1599 wines with $p = 12$ (sketches with seed 16).
:::

For the simulated problem the middle ratio is 1.449 at $m = 20$, 1.052 at $m = 100$ and 1.013 at $m = 400$. At $m = 100$ all 20 ratios are at most 1.088, and at $m = 800$ at most 1.013. For the wines the middle ratio is 1.059 at $m = 100$, 1.026 at $m = 200$ and 1.013 at $m = 400$. At $m = 200$ all 20 ratios are at most 1.052.

The ratios are much closer to 1 than the theorem promises, since the theorem asks the sketch to keep every vector of $V$. The two problems behave alike, although one has 5000 rows and the other 1599.

## When sketching pays

The QR factorization of $X$ costs about $2np^2$ operations, and a dense sign sketch $SX$ costs $mnp$ additions, which is more when $m > 2p$. Sketching pays in three other cases.

1. A fast transform, as in @sec:jll-lemma, computes $SX$ in about $np \log_2 n$ operations [@ailon2009].
2. A sparse sketch, with few nonzero entries in each column of $S$, computes $SX$ in time proportional to the number of nonzero entries of $X$.
3. The rows $x_i^{\mathsf T}$ of $X$ arrive in a stream. Since $SX = \sum_i s_i x_i^{\mathsf T}$ over the columns $s_i$ of $S$, one pass builds the sketch in $mp$ numbers of memory.

## A sketch as a preconditioner

The sketch also helps to find the exact solution. Let $S$ be an $\varepsilon$-subspace embedding for the column space of $X$, and let $SX = QR$ be a thin QR factorization. For each $c \in \mathbb{R}^p$, $\lVert S X R^{-1} c \rVert = \lVert Qc \rVert = \lVert c \rVert$, and @eq:jll-embedding with $v = X R^{-1} c$ gives
$$ (1 - \varepsilon) \lVert X R^{-1} c \rVert^2 \le \lVert c \rVert^2 \le (1 + \varepsilon) \lVert X R^{-1} c \rVert^2 . $$
So the singular values of $X R^{-1}$ lie in $[1/\sqrt{1 + \varepsilon}, 1/\sqrt{1 - \varepsilon}]$, and its condition number (@def:condition-number) is at most $\sqrt{(1 + \varepsilon)/(1 - \varepsilon)}$, whatever the condition number of $X$ is.

In the words of C1, $M = R^{\mathsf T} R$ is a preconditioner for $X^{\mathsf T} X$ (@def:itm-preconditioner): $M^{-1} X^{\mathsf T} X$ is similar to $(X R^{-1})^{\mathsf T} (X R^{-1})$, whose eigenvalues have the ratio at most $(1 + \varepsilon)/(1 - \varepsilon)$. Conjugate gradients then reach the exact $\hat b$ in a count of steps that depends on $\varepsilon$ and the accuracy only.

::: check chk:jll-sketch
1. Why does each residual $Xb - y$ lie in the column space of $[X \ y]$?
2. Why does the factor $1/\sqrt{m}$ of a sketch not change $\tilde b$?
3. For $\varepsilon = 0.5$, what bound does @eq:jll-sketch give for the ratio of the residual norms?
:::
