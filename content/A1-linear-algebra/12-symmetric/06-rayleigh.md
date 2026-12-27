---
title: The Rayleigh quotient and the Jacobi method
---

The energy $\mathbf{x}^{\mathsf T}A\mathbf{x}$ grows with the length of $\mathbf{x}$: doubling $\mathbf{x}$ multiplies it by 4. Divide by the squared length, and what is left depends only on the direction of $\mathbf{x}$.

::: definition def:rayleigh-quotient (Rayleigh quotient)
The **Rayleigh quotient** of a symmetric matrix $A$ at a vector $\mathbf{x} \neq \mathbf{0}$ is
$$ R(\mathbf{x}) = \frac{\mathbf{x}^{\mathsf T}A\mathbf{x}}{\mathbf{x}^{\mathsf T}\mathbf{x}} . $$
:::

::: lean def:rayleigh-quotient
:::

At an eigenvector, $A\mathbf{q} = \lambda\mathbf{q}$ gives $R(\mathbf{q}) = \lambda\,\mathbf{q}^{\mathsf T}\mathbf{q}/\mathbf{q}^{\mathsf T}\mathbf{q} = \lambda$. Between the eigenvectors, $R$ takes the values between the eigenvalues.

::: theorem thm:rayleigh (Rayleigh)
Let $A$ be symmetric with eigenvalues $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_n$ and orthonormal eigenvectors $\mathbf{q}_1, \dots, \mathbf{q}_n$. For every $\mathbf{x} \neq \mathbf{0}$,
$$ \lambda_n \le R(\mathbf{x}) \le \lambda_1 . $$
The maximum $\lambda_1$ is reached at $\mathbf{x} = \mathbf{q}_1$, and the minimum $\lambda_n$ at $\mathbf{x} = \mathbf{q}_n$.
:::

::: proof
With $\mathbf{y} = Q^{\mathsf T}\mathbf{x}$, @cor:principal-axes gives $\mathbf{x}^{\mathsf T}A\mathbf{x} = \sum_k \lambda_ky_k^2$, and $\mathbf{x}^{\mathsf T}\mathbf{x} = \mathbf{y}^{\mathsf T}\mathbf{y} = \sum_k y_k^2$ because $Q$ keeps lengths. So
$$ R(\mathbf{x}) = \frac{\lambda_1y_1^2 + \dots + \lambda_ny_n^2}{y_1^2 + \dots + y_n^2} , $$
a weighted average of the eigenvalues with the weights $y_k^2 \ge 0$, not all 0. An average lies between the smallest and the largest of the numbers averaged. At $\mathbf{x} = \mathbf{q}_1$ the vector $\mathbf{y}$ is $\mathbf{e}_1$, and $R = \lambda_1$; at $\mathbf{q}_n$, $R = \lambda_n$.
:::

::: lean thm:rayleigh
:::

The theorem turns the largest eigenvalue into the answer of a maximum problem: $\lambda_1$ is the largest energy of a unit vector. On the unit sphere, $R$ is the energy itself. @fig:rayleigh-sphere colours the sphere by $R$ for $A = \operatorname{diag}(3, 2, 1)$. The darkest points are $\pm\mathbf{e}_1$ and the lightest are $\pm\mathbf{e}_3$. At $\mathbf{e}_2$ the quotient is neither a maximum nor a minimum: it grows toward $\mathbf{e}_1$ and falls toward $\mathbf{e}_3$. The middle eigenvalue is a saddle value, and @exr:sym-courant-fischer shows how to reach it with a maximum and a minimum together.

::: figure fig:rayleigh-sphere {fig=a1-rayleigh-sphere width=0.5}
The Rayleigh quotient $3x^2 + 2y^2 + z^2$ of $A = \operatorname{diag}(3, 2, 1)$ on the unit sphere, darker for larger values. It is largest at the eigenvector $\mathbf{e}_1$, smallest at $\mathbf{e}_3$, and has a saddle at $\mathbf{e}_2$.
:::

The theorem gives bounds for eigenvalues with no eigenvector in hand. Any vector gives a lower bound for $\lambda_1$ and an upper bound for $\lambda_n$. For the matrix $K$ of @ex:sym-second-difference, $\mathbf{x} = (1, 1, 1)$ gives $R = (2 + 2 + 2 - 2 - 2)/3 = \tfrac23$, so $\lambda_3 \le 0.667$, and the true value is $2 - \sqrt2 \approx 0.586$. The diagonal entries are the values $R(\mathbf{e}_i) = a_{ii}$, so every diagonal entry lies between $\lambda_n$ and $\lambda_1$.

The quotient is a good estimate even from a rough vector. Let $\mathbf{x} = \mathbf{q}_1 + \varepsilon\mathbf{w}$ with a unit vector $\mathbf{w}$ orthogonal to $\mathbf{q}_1$. Then $\mathbf{x}^{\mathsf T}A\mathbf{x} = \lambda_1 + \varepsilon^2\mathbf{w}^{\mathsf T}A\mathbf{w}$, because the cross terms are $2\varepsilon\,\mathbf{w}^{\mathsf T}A\mathbf{q}_1 = 2\varepsilon\lambda_1\,\mathbf{w} \cdot \mathbf{q}_1 = 0$, and $\mathbf{x}^{\mathsf T}\mathbf{x} = 1 + \varepsilon^2$. So
$$ R(\mathbf{x}) - \lambda_1 = \frac{\varepsilon^2\,(R(\mathbf{w}) - \lambda_1)}{1 + \varepsilon^2} . $$
An error $\varepsilon$ in the vector gives an error of order $\varepsilon^2$ in the eigenvalue: a vector correct to 3 digits gives an eigenvalue correct to about 6.

## The Jacobi method

In 1846 Jacobi computed the eigenvalues of symmetric matrices that came from the orbits of the planets, with a sequence of rotations [@jacobi1846]. Each rotation acts in the plane of two coordinates $p < q$ and makes the entry $a_{pq}$ zero. The rotation matrix $J$ is the identity except in four entries,
$$ j_{pp} = j_{qq} = c , \qquad j_{pq} = s , \qquad j_{qp} = -s , \qquad c^2 + s^2 = 1 , $$
and the method replaces $A$ by $J^{\mathsf T}AJ$, which has the same eigenvalues and is again symmetric. The new entry in position $(p, q)$ is $cs(a_{pp} - a_{qq}) + (c^2 - s^2)a_{pq}$. Divide by $c^2a_{pq}$ and write $t = s/c$ and $\tau = (a_{qq} - a_{pp})/(2a_{pq})$. The entry is zero when
$$ t^2 + 2\tau t - 1 = 0 , \qquad t = \frac{\operatorname{sign}\tau}{|\tau| + \sqrt{\tau^2 + 1}} , $$ {#eq:jacobi-angle}
the root of smaller size, which keeps the angle of the rotation at most $45^\circ$. Then $c = 1/\sqrt{t^2 + 1}$ and $s = tc$.

Let $\operatorname{off}(A)$ be the square root of the sum of the squares of the entries off the diagonal. A rotation changes only rows and columns $p$ and $q$. The $2 \times 2$ corner $\begin{bmatrix} a_{pp} & a_{pq} \\ a_{pq} & a_{qq} \end{bmatrix}$ becomes diagonal with the same eigenvalues, so by @eq:sym-sum-squares its diagonal gains $2a_{pq}^2$ in the sum of squares. The whole matrix keeps its sum of squares, also by @eq:sym-sum-squares, since its eigenvalues do not change. So each rotation lowers $\operatorname{off}(A)^2$ by exactly $2a_{pq}^2$. Later rotations make some zeros nonzero again, but $\operatorname{off}(A)$ goes down at every step, and it tends to 0. The diagonal tends to the eigenvalues, and the product of the rotations tends to the matrix $Q$ of eigenvectors.

::: algorithm alg:jacobi-eigen (Cyclic Jacobi method)
1. set $V = I$
2. while $\operatorname{off}(A)$ is larger than the tolerance
3. | for each pair $p < q$, row by row
4. | | if $a_{pq} \neq 0$, find $c$ and $s$ by @eq:jacobi-angle
5. | | replace $A$ by $J^{\mathsf T}AJ$ and $V$ by $VJ$
6. return the diagonal of $A$ and $V$
:::

One pass through all the pairs is a [sweep]{.idx}. The rotation in Go changes two columns and then two rows of $A$ and two columns of $V$, without forming $J$. This costs about $12n$ multiplications.

```go file=examples/A1/jacobi/jacobi.go region=rotation
if a[p][q] == 0 {
    return
}
theta := (a[q][q] - a[p][p]) / (2 * a[p][q])
t := 1 / (math.Abs(theta) + math.Sqrt(theta*theta+1)) // tan of the angle
if theta < 0 {
    t = -t
}
c := 1 / math.Sqrt(t*t+1)
s := t * c
for k := range a { // columns p and q of a J
    akp, akq := a[k][p], a[k][q]
    a[k][p], a[k][q] = c*akp-s*akq, s*akp+c*akq
}
for k := range a { // rows p and q of J^T (a J)
    apk, aqk := a[p][k], a[q][k]
    a[p][k], a[q][k] = c*apk-s*aqk, s*apk+c*aqk
}
a[p][q], a[q][p] = 0, 0 // zero in exact arithmetic
for k := range v {      // the eigenvectors collect the rotations
    vkp, vkq := v[k][p], v[k][q]
    v[k][p], v[k][q] = c*vkp-s*vkq, s*vkp+c*vkq
}
```

The sweeps repeat until the part off the diagonal is negligible against the size of the matrix:

```go file=examples/A1/jacobi/jacobi.go region=sweep
n := len(a0)
a := clone(a0)
v = make(Matrix, n)
for i := range v {
    v[i] = make([]float64, n)
    v[i][i] = 1
}
size := 0.0
for i := range a {
    for j := range a[i] {
        size += a[i][j] * a[i][j]
    }
}
size = math.Sqrt(size)
for sweeps = 0; sweeps < 30 && Off(a) > tol*size; sweeps++ {
    for p := 0; p < n-1; p++ { // one sweep: every pair p < q once
        for q := p + 1; q < n; q++ {
            rotate(a, v, p, q)
        }
    }
}
vals = make([]float64, n)
for i := range vals {
    vals[i] = a[i][i]
}
return vals, v, sweeps
```

@fig:jacobi-sweeps follows $\operatorname{off}(A)$ for two random matrices. The first sweeps make slow progress. Then the size drops fast: once the entries off the diagonal are small, each sweep roughly squares their size, so the number of correct digits doubles from one sweep to the next. The tests of the package check $A = V\Lambda V^{\mathsf T}$ and $V^{\mathsf T}V = I$ for a random symmetric matrix of order 50, which needs 8 sweeps to bring $\operatorname{off}(A)$ below $10^{-15}$ times the size of $A$.

::: figure fig:jacobi-sweeps {fig=a1-jacobi-sweeps width=0.8}
$\log_{10}$ of $\operatorname{off}(A)/\operatorname{off}(A_0)$ after each sweep of the cyclic Jacobi method, for random symmetric matrices of orders 10 (dashed) and 50 (solid). After the last point the computed value is exactly 0, marked by the dotted arrows: the entries left off the diagonal are lost in rounding.
:::

A sweep has about $n^2/2$ rotations and costs about $6n^3$ multiplications, and a matrix needs from 6 to 10 sweeps. Programs for large matrices use a faster method: they first reduce $A$ to a tridiagonal matrix with orthogonal steps and then run the QR algorithm on it [@trefethenbau1997, Lectures 26 to 29]. The Jacobi method remains in use because it is short to program and runs well in parallel: rotations in disjoint pairs of coordinates can run at the same time.

::: check chk:sym-rayleigh
1. Compute $R(\mathbf{x})$ for $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ at $\mathbf{x} = (1, 0)$, $(1, 1)$ and $(1, -1)$. Which values are eigenvalues?
2. Use $\mathbf{x} = (1, 1, 1)$ to find a lower bound for the largest eigenvalue of the matrix of @ex:sym-three-eigen. Is it sharp?
3. One Jacobi rotation is applied to $\begin{bmatrix} 3 & 2 \\ 2 & 0 \end{bmatrix}$. What is the result, without computing $c$ and $s$?
:::
