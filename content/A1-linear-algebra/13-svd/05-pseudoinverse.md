---
title: The pseudoinverse
---

A matrix that is not square, or square and singular, has no inverse. Yet the formula @eq:svd-inverse still makes sense if we invert only the positive singular values. The result is the best substitute for an inverse, and it solves least squares problems of every kind.

::: definition def:pseudoinverse (Pseudoinverse)
Let $A = U\Sigma V^{\mathsf T}$ be a singular value decomposition of the $m \times n$ matrix $A$ of rank $r$. The **pseudoinverse** of $A$ is the $n \times m$ matrix
$$ A^{+} = V\Sigma^{+}U^{\mathsf T} = \frac{1}{\sigma_1}\mathbf{v}_1\mathbf{u}_1^{\mathsf T} + \dots + \frac{1}{\sigma_r}\mathbf{v}_r\mathbf{u}_r^{\mathsf T} , $$ {#eq:pinv}
where $\Sigma^{+}$ is the $n \times m$ matrix with $1/\sigma_1, \dots, 1/\sigma_r$ on the diagonal and zeros elsewhere.
:::

::: lean def:pseudoinverse
:::

The pseudoinverse undoes $A$ where it can. It sends $\mathbf{u}_i$ back to $\mathbf{v}_i/\sigma_i$ for $i \le r$, and it sends the left null space to zero. So $A^{+}A\mathbf{v}_i = \mathbf{v}_i$ for $i \le r$ and $A^{+}A\mathbf{v}_i = \mathbf{0}$ for $i > r$. In words, $A^{+}A$ is the orthogonal projection onto the row space, and in the same way $AA^{+}$ is the orthogonal projection onto the column space. On the row space and the column space, $A$ and $A^{+}$ are inverse to each other.

The definition seems to depend on the choice of $U$ and $V$, which is not unique. It does not: @thm:pseudoinverse describes $A^{+}\mathbf{b}$ without the decomposition, so all choices give the same matrix.

::: theorem thm:pseudoinverse (The pseudoinverse solves least squares)
For each $\mathbf{b}$ in $\mathbb{R}^m$, the vector $\mathbf{x}^{+} = A^{+}\mathbf{b}$ minimizes $\lVert A\mathbf{x} - \mathbf{b} \rVert$. Among all vectors that minimize it, $\mathbf{x}^{+}$ is the only one of least length, and it is the only one in the row space of $A$.
:::

::: proof
Put $\mathbf{y} = V^{\mathsf T}\mathbf{x}$ and $\mathbf{c} = U^{\mathsf T}\mathbf{b}$. Orthogonal matrices keep lengths, so
$$ \lVert A\mathbf{x} - \mathbf{b} \rVert^2 = \lVert U^{\mathsf T}(U\Sigma V^{\mathsf T}\mathbf{x} - \mathbf{b}) \rVert^2 = \lVert \Sigma\mathbf{y} - \mathbf{c} \rVert^2 = \sum_{i=1}^{r} (\sigma_iy_i - c_i)^2 + \sum_{i=r+1}^{m} c_i^2 . $$
The last sum does not depend on $\mathbf{y}$. The first sum is zero exactly when $y_i = c_i/\sigma_i$ for $i \le r$, and $y_{r+1}, \dots, y_n$ are free. So the minimizers are the vectors $\mathbf{x} = V\mathbf{y}$ with these $y_1, \dots, y_r$ and any other entries. Since $\lVert \mathbf{x} \rVert = \lVert \mathbf{y} \rVert$, the shortest one has $y_{r+1} = \dots = y_n = 0$. That vector is $\mathbf{x} = \sum_{i \le r} (c_i/\sigma_i)\mathbf{v}_i = \sum_{i \le r} \mathbf{v}_i(\mathbf{u}_i^{\mathsf T}\mathbf{b})/\sigma_i = A^{+}\mathbf{b}$. It is the only minimizer in the span of $\mathbf{v}_1, \dots, \mathbf{v}_r$, which is the row space by @thm:svd-rank.
:::

::: lean thm:pseudoinverse
:::

@fig:pseudoinverse-geometry shows the theorem for a singular $2 \times 2$ matrix. In $\mathbb{R}^m$, the vector $\mathbf{b}$ is not in the column space, and the best we can reach is its projection $\mathbf{p}$. In $\mathbb{R}^n$, all solutions of $A\mathbf{x} = \mathbf{p}$ form a line parallel to the null space. The pseudoinverse picks the point of that line closest to the origin, which is where the line crosses the row space.

::: figure fig:pseudoinverse-geometry {fig=a1-pseudoinverse-geometry width=0.9}
The pseudoinverse of $A = \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$ and $\mathbf{b} = (3, 1)$. Right, in $\mathbb{R}^m$: the column space is the line through $(1, 2)$, and $\mathbf{p} = (1, 2)$ is the projection of $\mathbf{b}$. Left, in $\mathbb{R}^n$: the solutions of $A\mathbf{x} = \mathbf{p}$ form a line parallel to the null space. Its point in the row space is $\mathbf{x}^{+} = A^{+}\mathbf{b} = (0.2, 0.4)$, the shortest solution.
:::

::: example ex:pinv-rank-one
For $A = \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix} = \mathbf{w}\mathbf{w}^{\mathsf T}$ with $\mathbf{w} = (1, 2)$, the reduced SVD has one term: $\sigma_1 = 5$ and $\mathbf{u}_1 = \mathbf{v}_1 = (1, 2)/\sqrt5$. So
$$ A^{+} = \frac{1}{5}\mathbf{v}_1\mathbf{u}_1^{\mathsf T} = \frac{1}{25}\begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix} = \frac{A}{25} . $$
For $\mathbf{b} = (3, 1)$ this gives $\mathbf{x}^{+} = (3 + 2, 6 + 4)/25 = (0.2, 0.4)$, and $A\mathbf{x}^{+} = (1, 2) = \mathbf{p}$, as in the figure.
:::

::: example ex:pinv-tall
For the tall matrix $B$ of @ex:svd-tall, with $\sigma_1 = \sqrt3$ and $\sigma_2 = 1$,
$$ B^{+} = \frac{1}{\sqrt3}\,\frac{1}{\sqrt2}\begin{bmatrix} 1 \\ 1 \end{bmatrix}\frac{1}{\sqrt6}\begin{bmatrix} 2 & 1 & 1 \end{bmatrix} + \frac{1}{\sqrt2}\begin{bmatrix} -1 \\ 1 \end{bmatrix}\frac{1}{\sqrt2}\begin{bmatrix} 0 & 1 & -1 \end{bmatrix} = \frac{1}{3}\begin{bmatrix} 1 & -1 & 2 \\ 1 & 2 & -1 \end{bmatrix} . $$
Check: $B^{+}B = I$ of order 2, because the columns of $B$ are independent.
:::

Two special cases connect the pseudoinverse with earlier chapters. If $A$ is square and invertible, then $r = m = n$, $\Sigma^{+} = \Sigma^{-1}$, and $A^{+} = A^{-1}$. If the columns of $A$ are independent, then $A^{\mathsf T}A$ is invertible by @prop:orth-gram-invertible, and
$$ A^{+} = (A^{\mathsf T}A)^{-1}A^{\mathsf T} , $$ {#eq:pinv-full-column-rank}
because $(A^{\mathsf T}A)^{-1}A^{\mathsf T} = V(\Sigma^{\mathsf T}\Sigma)^{-1}V^{\mathsf T}V\Sigma^{\mathsf T}U^{\mathsf T} = V(\Sigma^{\mathsf T}\Sigma)^{-1}\Sigma^{\mathsf T}U^{\mathsf T}$ and $(\Sigma^{\mathsf T}\Sigma)^{-1}\Sigma^{\mathsf T} = \Sigma^{+}$. This is the matrix of the normal equations @eq:orth-normal-equations. When the columns are dependent, the normal equations have many solutions, and the pseudoinverse picks the shortest, as in @ex:lsq-normal-dependent.

::: algorithm alg:pinv (Pseudoinverse by the SVD)
1. compute $A = U\Sigma V^{\mathsf T}$
2. choose a tolerance and treat each $\sigma_i \le \text{tol} \cdot \sigma_1$ as zero
3. return the sum of $\mathbf{v}_i\mathbf{u}_i^{\mathsf T}/\sigma_i$ over the other $\sigma_i$
:::

In Go:

```go file=examples/A1/svd/pinv.go region=pinv
u, sigma, v, _ := SVD(a)
m, n := len(a), len(a[0])
x := zeros(n, m)
for k, s := range sigma {
    if s <= tol*sigma[0] {
        break // the values are sorted, so the rest count as zero too
    }
    for i := 0; i < n; i++ { // add v_k u_k^T / σ_k
        for j := 0; j < m; j++ {
            x[i][j] += v[i][k] * u[j][k] / s
        }
    }
}
return x
```

The tolerance matters. In floating point a matrix of rank 1 such as $\begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$ can come out with $\sigma_2 = 10^{-16}$ in place of 0, and $1/\sigma_2 = 10^{16}$ would ruin the result. The pseudoinverse is not a continuous function of $A$: the matrices $\operatorname{diag}(1, \varepsilon)$ have the pseudoinverses $\operatorname{diag}(1, 1/\varepsilon)$, which do not tend to $\operatorname{diag}(1, 0)^{+} = \operatorname{diag}(1, 0)$ as $\varepsilon \to 0$. A tolerance such as $10^{-12}$ makes a choice: singular values below it are treated as noise. The tests of the package use the four conditions of the next remark to check the result.

::: remark rem:penrose
Penrose showed in 1955 that $X = A^{+}$ is the only matrix with
$$ AXA = A , \qquad XAX = X , \qquad (AX)^{\mathsf T} = AX , \qquad (XA)^{\mathsf T} = XA $$
[@penrose1955]. These four equations define $A^{+}$ without any decomposition. @exr:svd-penrose asks you to check that $A^{+}$ satisfies them.
:::

::: check chk:svd-pinv
1. What is the pseudoinverse of the zero matrix of size $m \times n$?
2. Find $A^{+}$ for $A = \operatorname{diag}(2, 0, -5)$.
3. For $B$ of @ex:svd-tall, compute $B^{+}\mathbf{b}$ with $\mathbf{b} = (2, 1, 1)$, and check that $B\mathbf{x}^{+} = \mathbf{b}$.
:::
