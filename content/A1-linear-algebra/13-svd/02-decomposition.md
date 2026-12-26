---
title: The decomposition
---

The vectors of @prop:ellipse exist for every matrix, square or not, invertible or not. Only the count changes: a matrix of rank $r$ has $r$ positive singular values, and the other directions go to $\mathbf{0}$.

::: definition def:singular-vectors (Singular vectors)
Let $A$ be a real $m \times n$ matrix and $\sigma > 0$ one of its singular values. Unit vectors $\mathbf{v}$ in $\mathbb{R}^n$ and $\mathbf{u}$ in $\mathbb{R}^m$ with
$$ A\mathbf{v} = \sigma\mathbf{u} \qquad\text{and}\qquad A^{\mathsf T}\mathbf{u} = \sigma\mathbf{v} $$
are a **right singular vector** $\mathbf{v}$ and a **left singular vector** $\mathbf{u}$ of $A$ for $\sigma$.
:::

::: lean def:singular-vectors
:::

The two equations together give $A^{\mathsf T}A\mathbf{v} = \sigma A^{\mathsf T}\mathbf{u} = \sigma^2\mathbf{v}$ and $AA^{\mathsf T}\mathbf{u} = \sigma^2\mathbf{u}$. So right singular vectors are eigenvectors of $A^{\mathsf T}A$, and left singular vectors are eigenvectors of $AA^{\mathsf T}$, both for the eigenvalue $\sigma^2$. In the example of @sec:circle-to-ellipse, $A^{\mathsf T}\mathbf{u}_1 = (3 + 12, 15)/\sqrt{10} = 15(1, 1)/\sqrt{10} = 3\sqrt5\,\mathbf{v}_1$, as the definition asks.

::: theorem thm:svd (Singular value decomposition)
Let $A$ be a real $m \times n$ matrix of rank $r$. There are orthogonal matrices $U$ of order $m$ and $V$ of order $n$ and numbers $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_r > 0$ with
$$ A = U\Sigma V^{\mathsf T} , \qquad \Sigma = \begin{bmatrix} \operatorname{diag}(\sigma_1, \dots, \sigma_r) & 0 \\ 0 & 0 \end{bmatrix} \quad (m \times n) . $$ {#eq:svd}
The numbers $\sigma_i$ are the positive singular values of $A$, the columns $\mathbf{v}_1, \dots, \mathbf{v}_r$ of $V$ and $\mathbf{u}_1, \dots, \mathbf{u}_r$ of $U$ are right and left singular vectors for them, and $A\mathbf{v}_i = \mathbf{0}$ for $i > r$.
:::

::: proof
The matrix $A^{\mathsf T}A$ of order $n$ is symmetric. By @thm:spectral-real it has an orthonormal basis of eigenvectors $\mathbf{v}_1, \dots, \mathbf{v}_n$, and we order them so that the eigenvalues fall: $\lambda_1 \ge \dots \ge \lambda_n$. Each $\lambda_i = \lVert A\mathbf{v}_i \rVert^2 \ge 0$ by @eq:svd-length-squared. Let $s$ be the number of positive eigenvalues, and put $\sigma_i = \sqrt{\lambda_i}$ and $\mathbf{u}_i = A\mathbf{v}_i/\sigma_i$ for $i \le s$. By @eq:svd-images-orthogonal the vectors $\mathbf{u}_1, \dots, \mathbf{u}_s$ are orthonormal, and $A\mathbf{v}_i = \mathbf{0}$ for $i > s$.

By @cor:orth-basis-exists the list $\mathbf{u}_1, \dots, \mathbf{u}_s$ extends to an orthonormal basis $\mathbf{u}_1, \dots, \mathbf{u}_m$ of $\mathbb{R}^m$. Let $U$ and $V$ have these bases as columns. Then $AV$ has the columns $\sigma_1\mathbf{u}_1, \dots, \sigma_s\mathbf{u}_s, \mathbf{0}, \dots, \mathbf{0}$, and so does $U\Sigma$, column by column. So $AV = U\Sigma$, and $A = U\Sigma V^{\mathsf T}$ because $VV^{\mathsf T} = I$.

It remains to show $s = r$. The vectors $A\mathbf{v}_1, \dots, A\mathbf{v}_n$ span the column space $C(A)$, because the $\mathbf{v}_i$ are a basis of $\mathbb{R}^n$. Of them, $\sigma_1\mathbf{u}_1, \dots, \sigma_s\mathbf{u}_s$ are independent and the rest are zero. So $s = \dim C(A) = r$. Finally, $A^{\mathsf T}\mathbf{u}_i = A^{\mathsf T}A\mathbf{v}_i/\sigma_i = \sigma_i\mathbf{v}_i$, so the $\mathbf{u}_i$ and $\mathbf{v}_i$ are singular vectors.
:::

::: lean thm:svd
:::

::: definition def:svd (Singular value decomposition)
A factorization @eq:svd of $A$ is a **singular value decomposition** of $A$, and the columns of $U$ and $V$ are its left and right singular vectors. Keeping only the first $r$ columns of $U$ and of $V$ gives the **reduced singular value decomposition**
$$ A = U_r\Sigma_rV_r^{\mathsf T} = \sigma_1\mathbf{u}_1\mathbf{v}_1^{\mathsf T} + \sigma_2\mathbf{u}_2\mathbf{v}_2^{\mathsf T} + \dots + \sigma_r\mathbf{u}_r\mathbf{v}_r^{\mathsf T} , $$ {#eq:svd-reduced}
with $U_r$ of size $m \times r$, $\Sigma_r = \operatorname{diag}(\sigma_1, \dots, \sigma_r)$ and $V_r$ of size $n \times r$.
:::

::: lean def:svd
:::

The decomposition is often called the SVD. The reduced form drops the columns of $U$ and $V$ that multiply zeros of $\Sigma$. These columns do not change the product, but they complete the bases, and @sec:reading-the-svd puts them to work. @fig:svd-factors shows the shapes of the factors. Programs also use the thin form, with $p = \min(m, n)$ columns in $U$ and $V$ and $\Sigma$ of order $p$; it lies between the full and the reduced form.

::: figure fig:svd-factors {fig=a1-svd-factors width=0.8}
The shapes of $A = U\Sigma V^{\mathsf T}$ for a tall matrix of rank 3 ($6 \times 4$), a square invertible matrix ($4 \times 4$) and a wide matrix of rank 3 ($3 \times 5$). The dark columns of $U$ and dark rows of $V^{\mathsf T}$ form the reduced decomposition. The light ones multiply the zero rows and columns of $\Sigma$, whose only nonzero entries are the dark $\sigma_1, \dots, \sigma_r$.
:::

::: example ex:svd-square
For $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$ the vectors of @sec:circle-to-ellipse give
$$ A = U\Sigma V^{\mathsf T} = \frac{1}{\sqrt{10}}\begin{bmatrix} 1 & -3 \\ 3 & 1 \end{bmatrix}\begin{bmatrix} 3\sqrt5 & 0 \\ 0 & \sqrt5 \end{bmatrix}\frac{1}{\sqrt2}\begin{bmatrix} 1 & 1 \\ -1 & 1 \end{bmatrix} . $$
Multiply out to check: the product of the two scalars is $1/\sqrt{20}$, and $\begin{bmatrix} 1 & -3 \\ 3 & 1 \end{bmatrix}\begin{bmatrix} 3\sqrt5 & 3\sqrt5 \\ -\sqrt5 & \sqrt5 \end{bmatrix} = \sqrt5\begin{bmatrix} 6 & 0 \\ 8 & 10 \end{bmatrix}$, and $\sqrt5/\sqrt{20} = \tfrac12$. Both $U$ and $V$ are rotations, which is the picture of @fig:svd-opening. The determinant is $\det A = 15 = \sigma_1\sigma_2$, since $\det U = \det V = 1$.
:::

::: example ex:svd-tall
Take the tall matrix $B = \begin{bmatrix} 1 & 1 \\ 0 & 1 \\ 1 & 0 \end{bmatrix}$ of rank 2. Then $B^{\mathsf T}B = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ has the eigenvalues 3 and 1, with $\mathbf{v}_1 = (1, 1)/\sqrt2$ and $\mathbf{v}_2 = (-1, 1)/\sqrt2$. So $\sigma_1 = \sqrt3$ and $\sigma_2 = 1$, and
$$ \mathbf{u}_1 = \frac{B\mathbf{v}_1}{\sqrt3} = \frac{1}{\sqrt6}\begin{bmatrix} 2 \\ 1 \\ 1 \end{bmatrix} , \qquad \mathbf{u}_2 = \frac{B\mathbf{v}_2}{1} = \frac{1}{\sqrt2}\begin{bmatrix} 0 \\ 1 \\ -1 \end{bmatrix} . $$
The reduced decomposition is $B = \sqrt3\,\mathbf{u}_1\mathbf{v}_1^{\mathsf T} + \mathbf{u}_2\mathbf{v}_2^{\mathsf T}$. For the full one, $\mathbf{u}_3$ is a unit vector orthogonal to $\mathbf{u}_1$ and $\mathbf{u}_2$, for example $\mathbf{u}_3 = (1, -1, -1)/\sqrt3$. It spans the left null space: $B^{\mathsf T}\mathbf{u}_3 = \mathbf{0}$.
:::

The decomposition is not unique. Each pair $\mathbf{u}_i$, $\mathbf{v}_i$ can change sign together. When a singular value repeats, any orthonormal basis of its eigenspace of $A^{\mathsf T}A$ works, as for the identity matrix, where $U = V$ can be any orthogonal matrix. The singular values themselves are unique, because they come from the eigenvalues of $A^{\mathsf T}A$.

::: pitfall pit:svd-independent-u
Do not compute $U$ from the eigenvectors of $AA^{\mathsf T}$ and $V$ from those of $A^{\mathsf T}A$ apart. The eigenvectors are fixed only up to sign, and a wrong pair of signs gives $U\Sigma V^{\mathsf T} \neq A$. For $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$, the choice $\mathbf{u}_1 = -(1, 3)/\sqrt{10}$ with $\mathbf{v}_1 = (1, 1)/\sqrt2$ is an eigenvector pair of both matrices, but it gives $-A$ in the first term. Take $\mathbf{v}_i$ first, and then $\mathbf{u}_i = A\mathbf{v}_i/\sigma_i$.
:::

## Computing the decomposition

The proof suggests a method: form $A^{\mathsf T}A$, find its eigenvalues and eigenvectors, and take square roots. In exact arithmetic this is right. In floating point it can lose all the digits of the small singular values. The reason is that forming $A^{\mathsf T}A$ squares the singular values. A singular value $10^{-9}$ becomes the eigenvalue $10^{-18}$, which disappears when it is added to 1, since a `float64` keeps about 16 digits.

::: example ex:svd-lauchli
The matrix of Läuchli,
$$ A = \begin{bmatrix} 1 & 1 \\ \varepsilon & 0 \\ 0 & \varepsilon \end{bmatrix} , \qquad A^{\mathsf T}A = \begin{bmatrix} 1 + \varepsilon^2 & 1 \\ 1 & 1 + \varepsilon^2 \end{bmatrix} , $$
has the singular values $\sqrt{2 + \varepsilon^2}$ and $\varepsilon$, since $A^{\mathsf T}A$ has the eigenvalues $2 + \varepsilon^2$ and $\varepsilon^2$. With $\varepsilon = 10^{-9}$, the computed entry $1 + \varepsilon^2$ is exactly 1. The computed $A^{\mathsf T}A$ is the singular matrix $\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$, and the method returns $\sigma_2 = 0$, with no correct digit. The matrix $A$ itself is far from singular in this sense: its two columns are independent, at an angle of about $10^{-9}$ radians.
:::

A good method works on $A$ itself and changes it only by orthogonal matrices, which keep lengths and so do not enlarge rounding errors. The method of the Go package is the one-sided Jacobi method of Hestenes [@hestenes1958]. It applies plane rotations to the columns of $A$ until the columns are orthogonal to each other. If $AV = W$ has orthogonal columns $\mathbf{w}_1, \dots, \mathbf{w}_n$ and $V$ is orthogonal, then $\sigma_i = \lVert \mathbf{w}_i \rVert$, the columns $\mathbf{u}_i = \mathbf{w}_i/\sigma_i$ are orthonormal, and $A = W V^{\mathsf T} = U\Sigma V^{\mathsf T}$.

One rotation acts on two columns $\mathbf{w}_p$ and $\mathbf{w}_q$. It is the rotation of the Jacobi method of @sec:rayleigh, applied to the $2 \times 2$ part of the matrix $W^{\mathsf T}W$ that belongs to $p$ and $q$:
$$ \begin{bmatrix} \alpha & \gamma \\ \gamma & \beta \end{bmatrix} = \begin{bmatrix} \mathbf{w}_p \cdot \mathbf{w}_p & \mathbf{w}_p \cdot \mathbf{w}_q \\ \mathbf{w}_p \cdot \mathbf{w}_q & \mathbf{w}_q \cdot \mathbf{w}_q \end{bmatrix} . $$
The new columns are $c\,\mathbf{w}_p - s\,\mathbf{w}_q$ and $s\,\mathbf{w}_p + c\,\mathbf{w}_q$, and their dot product is $cs(\alpha - \beta) + (c^2 - s^2)\gamma$. As in @eq:jacobi-angle, it is zero for $t = s/c$ with $\zeta = (\beta - \alpha)/(2\gamma)$ and
$$ t = \frac{\operatorname{sign}\zeta}{|\zeta| + \sqrt{\zeta^2 + 1}} , \qquad c = \frac{1}{\sqrt{t^2 + 1}} , \qquad s = tc . $$ {#eq:svd-jacobi-angle}
The same rotation acts on columns $p$ and $q$ of $V$, which starts as the identity.

::: algorithm alg:svd-jacobi (One-sided Jacobi method)
1. set $W = A$ and $V = I$
2. repeat sweeps until no pair of columns of $W$ needs a rotation
3. | for each pair $p < q$
4. | | if $\mathbf{w}_p$ and $\mathbf{w}_q$ are not orthogonal, find $c$, $s$ by @eq:svd-jacobi-angle
5. | | rotate columns $p$, $q$ of $W$ and of $V$
6. set $\sigma_j = \lVert \mathbf{w}_j \rVert$ and $\mathbf{u}_j = \mathbf{w}_j/\sigma_j$ for $\sigma_j > 0$
7. sort the $\sigma_j$ into decreasing order, with the columns of $U$ and $V$
:::

In Go the rotation computes the three dot products and turns the two columns. A pair counts as orthogonal when $|\gamma| \le \text{tol}\sqrt{\alpha\beta}$, or when $\gamma$ is at the level of rounding errors for the whole matrix: columns that are already zero up to rounding need no further work.

```go file=examples/A1/svd/svd.go region=rotate
alpha, beta, gamma := 0.0, 0.0, 0.0 // the entries pp, qq, pq of U^T U
for i := range u {
    alpha += u[i][p] * u[i][p]
    beta += u[i][q] * u[i][q]
    gamma += u[i][p] * u[i][q]
}
if math.Abs(gamma) <= tol*math.Sqrt(alpha*beta) || math.Abs(gamma) <= floor {
    return false
}
zeta := (beta - alpha) / (2 * gamma)
t := 1 / (math.Abs(zeta) + math.Sqrt(zeta*zeta+1))
if zeta < 0 {
    t = -t
}
c := 1 / math.Sqrt(t*t+1)
s := t * c
for i := range u {
    uip, uiq := u[i][p], u[i][q]
    u[i][p], u[i][q] = c*uip-s*uiq, s*uip+c*uiq
}
for i := range v {
    vip, viq := v[i][p], v[i][q]
    v[i][p], v[i][q] = c*vip-s*viq, s*vip+c*viq
}
return true
```

The function `SVD` works on a matrix with at least as many rows as columns; for a wide matrix it decomposes $A^{\mathsf T} = V\Sigma^{\mathsf T}U^{\mathsf T}$ and swaps the roles of $U$ and $V$. It runs sweeps until a whole sweep makes no rotation, and then reads off the singular values as the lengths of the columns.

```go file=examples/A1/svd/svd.go region=sweep
m, n := len(a), len(a[0])
u, v = clone(a), zeros(n, n)
for i := range v {
    v[i][i] = 1
}
tol := float64(m) * 1e-16
floor := 0.0 // (tol times the Frobenius norm of a), squared
for i := range a {
    for j := range a[i] {
        floor += a[i][j] * a[i][j]
    }
}
floor *= tol * tol
for sweeps = 1; sweeps <= 40; sweeps++ {
    rotated := false
    for p := 0; p < n-1; p++ { // one sweep: every pair p < q once
        for q := p + 1; q < n; q++ {
            if rotate(u, v, p, q, tol, floor) {
                rotated = true
            }
        }
    }
    if !rotated {
        break
    }
}
sigma = make([]float64, n)
for j := range sigma { // the lengths of the columns are the singular values
    for i := 0; i < m; i++ {
        sigma[j] += u[i][j] * u[i][j]
    }
    sigma[j] = math.Sqrt(sigma[j])
    for i := 0; i < m && sigma[j] > 0; i++ {
        u[i][j] /= sigma[j]
    }
}
sortColumns(u, sigma, v)
return u, sigma, v, sweeps
```

On the matrix of Läuchli, the first rotation has $\alpha = \beta = 1$ and $\gamma = 1$, so $\zeta = 0$, $t = 1$ and $c = s = 1/\sqrt2$. The new first column is $(\mathbf{w}_1 - \mathbf{w}_2)/\sqrt2 = (0, \varepsilon, -\varepsilon)/\sqrt2$, of length exactly $\varepsilon$. The subtraction $1 - 1$ is exact, and no digit of $\varepsilon$ is lost. The test of the package measures both ways:

```go file=examples/A1/svd/svd_test.go region=lauchli
const eps = 1e-9
a := Matrix{{1, 1}, {eps, 0}, {0, eps}}
// The way through A^T A: its entries are 1 + eps², 1, 1, 1 + eps².
ata := mul(Transpose(a), a)
if ata[0][0] != 1 { // 1 + 1e-18 rounds to 1
    t.Fatalf("A^T A = %v", ata)
}
// The eigenvalues of [[p, 1], [1, p]] are p + 1 and p - 1.
lambda2 := ata[0][0] - ata[0][1]
if lambda2 != 0 {
    t.Fatalf("lambda2 = %g", lambda2)
}
// The way through one-sided Jacobi, on A itself.
_, sigma, _, _ := SVD(a)
if math.Abs(sigma[1]-eps) > 1e-15*eps {
    t.Fatalf("sigma2 = %g, want %g", sigma[1], eps)
}
```

The test passes: the way through $A^{\mathsf T}A$ gives $\sigma_2 = 0$, and the one-sided Jacobi method gives $\sigma_2 = 10^{-9}$ to within one part in $10^{15}$. The other tests check $A = U\Sigma V^{\mathsf T}$, $U^{\mathsf T}U = I$ and $V^{\mathsf T}V = I$ on random matrices of several shapes. A sweep makes $n(n - 1)/2$ rotations of about $7m + 4n$ multiplications each. A few sweeps suffice for a random matrix, because the convergence becomes quadratic, as for the symmetric Jacobi method. The $128 \times 128$ picture of @sec:image-compression needs 13 sweeps.

Libraries such as LAPACK use a different method, due to Golub and Kahan [@golub1965]. It first reduces $A$ to a bidiagonal matrix with Householder reflections, as in @sec:householder, and then finds the singular values of the bidiagonal matrix by a form of the QR algorithm. It is faster for large matrices, and it too never forms $A^{\mathsf T}A$ [@golubvanloan2013, Chapter 8]. The one-sided Jacobi method is slower but short, and it finds small singular values with high relative accuracy.

::: check chk:svd-decomposition
1. Find the SVD of $A = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$, in the full and the reduced form.
2. Check that $\mathbf{u}_2 = (-3, 1)/\sqrt{10}$ and $\mathbf{v}_2 = (-1, 1)/\sqrt2$ satisfy both equations of @def:singular-vectors for $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$ and $\sigma_2 = \sqrt5$.
3. A matrix has a singular value $10^{-10}$ and a singular value 1. Which eigenvalues does $A^{\mathsf T}A$ have, and what happens to the small one in `float64`?
:::
