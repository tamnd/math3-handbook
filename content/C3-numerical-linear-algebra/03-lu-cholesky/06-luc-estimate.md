---
title: Estimating the condition number
---

The bound of @thm:dls-wilkinson turns into an error bound for $\hat{x}$ only through the condition number, $\kappa_1(A) = \lVert A \rVert_1 \lVert A^{-1} \rVert_1$. The norm $\lVert A \rVert_1$ is the largest column sum of $\lvert A \rvert$ (@sec:cond-matrix-norms) and costs $n^{2}$ operations. The norm of the inverse is harder. Computing $A^{-1}$ from the factors costs about $\frac{4}{3} n^{3}$ flops, twice the factorization, to learn one number of which only the order of magnitude matters.

::: definition def:luc-condition-estimator (Condition estimator)
A **condition estimator** is an algorithm that computes, from a factorization of $A$ and $O(n^{2})$ further operations, a number $\gamma$ with $\gamma \le \lVert A^{-1} \rVert$ that is in practice within a modest factor of $\lVert A^{-1} \rVert$. The estimate of $\kappa(A)$ is then $\lVert A \rVert \gamma$.
:::

The estimators in use give a lower bound. A lower bound that is often exact is good enough: a large estimate proves that the matrix is badly conditioned.

## Hager's method

W. Hager found that the 1-norm suits the task [@hager1984]. Let $B$ be a matrix of order $n$, in our use $B = A^{-1}$, and consider the function
$$ f(x) = \lVert B x \rVert_1 \quad \text{on the ball} \quad \lVert x \rVert_1 \le 1 . $$
The function $f$ is convex, and its largest value on the ball is $\lVert B \rVert_1$. The ball is the convex hull of the $2n$ vectors $\pm e_j$, and a convex function on a polytope has its largest value at a vertex. Here $f(\pm e_j) = \lVert B e_j \rVert_1$ is the sum of the absolute values of column $j$. So the task is to maximize a convex function on a polytope. Hager climbs it by its gradient. Let $y = B x$, let $\xi$ be the vector of the signs of $y$, with $\xi_i = 1$ when $y_i = 0$, and let $z = B^{\mathsf T} \xi$. Then $\lVert \xi \rVert_\infty = 1$, so for every $x'$
$$ f(x') \ge \xi^{\mathsf T} B x' = z^{\mathsf T} x' , \qquad f(x) = \xi^{\mathsf T} B x = z^{\mathsf T} x . $$ {#eq:luc-hager-linear}
The linear function $z^{\mathsf T} x'$ lies below $f$ and touches it at $x$. Its largest value on the ball is $\lVert z \rVert_\infty$, at a vertex $e_j$ or $-e_j$.

The method needs only products with $B$ and with $B^{\mathsf T}$, and it returns an estimate $\gamma$ of $\lVert B \rVert_1$.

::: algorithm alg:luc-hager (Hager's estimate of the 1-norm)
1. $x \leftarrow (1/n, \dots, 1/n)$
2. repeat
3. | $y \leftarrow B x$, $\gamma \leftarrow \lVert y \rVert_1$, $\xi \leftarrow \operatorname{sign}(y)$, $z \leftarrow B^{\mathsf T} \xi$
4. | if $\lVert z \rVert_\infty \le z^{\mathsf T} x$, stop and return $\gamma$
5. | $x \leftarrow e_j$, where $\lvert z_j \rvert = \lVert z \rVert_\infty$
:::

For $B = A^{-1}$, a product $B x$ is a solve with the factors of $A$ and $B^{\mathsf T} \xi$ is a solve with the transposed factors, so each step costs about $4 n^{2}$ flops. The function `Hager` of the package `lu` stops after at most five steps:

```go file=examples/C3/lu/lu.go region=hager
x := make([]float64, n)
for i := range x {
    x[i] = 1 / float64(n) // the centre of the face of the unit ball
}
for steps = 1; steps <= 5; steps++ {
    y := mul(x)
    est = mat.Norm1Vec(y)
    xi := make([]float64, n)
    for i, v := range y {
        xi[i] = 1
        if v < 0 {
            xi[i] = -1
        }
    }
    z := mulT(xi) // a gradient of f(x) = ||Bx||_1 at x
    j := 0
    for i := range z {
        if math.Abs(z[i]) > math.Abs(z[j]) {
            j = i
        }
    }
    if math.Abs(z[j]) <= mat.Dot(z, x) {
        return est, steps // no vertex gives a larger value to first order: stop
    }
    for i := range x {
        x[i] = 0
    }
    x[j] = 1 // climb to the vertex e_j
}
```

::: theorem thm:luc-hager (Hager's method)
In exact arithmetic, @alg:luc-hager has these properties.

1. Every estimate satisfies $\gamma \le \lVert B \rVert_1$.
2. The estimate increases strictly from step to step, and the method stops after at most $n + 1$ steps.
3. If it stops at $x$ and no entry of $B x$ is 0, then $x$ is a local maximum of $f$ on the ball.
:::

::: proof
1. Each $x$ of the algorithm has $\lVert x \rVert_1 = 1$, so $\gamma = \lVert B x \rVert_1 \le \lVert B \rVert_1$.
2. Suppose the method does not stop at $x$, so $\lvert z_j \rvert > z^{\mathsf T} x = f(x)$, and moves to $e_j$. Apply @eq:luc-hager-linear to $x' = \pm e_j$, with the sign of $z_j$: $f(e_j) = f(\pm e_j) \ge \lvert z_j \rvert > f(x)$. So the values of $f$ increase strictly. After the first step every $x$ is one of the $n$ vectors $e_j$, and no vector can return, because its value would have to exceed itself. So there are at most $n$ steps after the first.
3. If no entry of $y = B x$ is 0, the signs of $B x'$ equal those of $y$ for every $x'$ near $x$, and then $f(x') = \xi^{\mathsf T} B x' = z^{\mathsf T} x'$. By the stop test, $z^{\mathsf T} x' \le \lVert z \rVert_\infty \lVert x' \rVert_1 \le z^{\mathsf T} x = f(x)$ for every such $x'$ in the ball.
:::

A local maximum need not be the global one, and part 3 says nothing when $B x$ has a zero entry. So the estimate can be too small. N. Higham refined the method for LAPACK. He stops when the vector of signs repeats. He also compares the result with $\lVert B v \rVert_1 / \lVert v \rVert_1$ for one more vector $v$ with entries of alternating sign and growing size, which guards against the known bad cases [@higham1988].

@fig:luc-hager shows the method on the matrix $B = \begin{pmatrix} 1 & 2 \\ -3 & 1 \end{pmatrix}$, with $\lVert B \rVert_1 = 4$. From $x = (\frac12, \frac12)$ we get $y = (\frac32, -1)$, $\gamma = \frac52$, $\xi = (1, -1)$ and $z = (4, 1)$. Since $\lVert z \rVert_\infty = 4 > z^{\mathsf T} x = \frac52$, the method moves to $e_1$. There $y = (1, -3)$, $\gamma = 4$, $\xi = (1, -1)$ and $z = (4, 1)$ again, and $z^{\mathsf T} e_1 = 4 = \lVert z \rVert_\infty$, so it stops with the exact norm.

::: figure fig:luc-hager {fig=c3-luc-hager width=0.8}
Hager's method on $B = \begin{pmatrix} 1 & 2 \\ -3 & 1 \end{pmatrix}$. The unit ball of the 1-norm is the square with the vertices $\pm e_1$ and $\pm e_2$. The grey lines are the level lines $f(x) = \lVert B x \rVert_1 = 1, 2, 3$. The method starts at $(\frac12, \frac12)$, where $f = \frac52$, and moves to the vertex $e_1$ (accent), where $f = 4 = \lVert B \rVert_1$. The vertices $\pm e_2$ have $f = 3$.
:::

## How good is the estimate?

The test `TestHager` applies the method to the inverse of the Hilbert matrix $H_n$ from the factors of $H_n$, and compares with $\lVert H_n^{-1} \rVert_1$ computed in rational arithmetic. For $n \le 8$ the estimate agrees with the exact norm to six digits, and for $n = 9$, 10, 11 and 12 the ratios are 0.999997, 0.999897, 0.9975 and 0.931. Every run stops after two steps. The small losses for large $n$ come from the factors, since $\kappa_1(H_{12})$ is about $4 \cdot 10^{16}$ and the computed solves then carry relative errors near 1 in some entries. The exactness for small $n$ is no accident. The entries of $H_n^{-1}$ alternate in sign like a checkerboard, and so do the entries of the first vector $y = H_n^{-1} x$. @exr:luc-hager-sign shows that the method is then exact after at most two steps, and that a checkerboard matrix without the second property can defeat it.

For 200 random matrices of order 20 with standard normal entries, the estimate of $\lVert A^{-1} \rVert_1$ is exact in 166 cases. The mean ratio of the estimate to the norm is 0.970, the smallest is 0.206, and no estimate exceeds the norm. An estimate within a factor of 5 is good enough to decide how many digits of $\hat{x}$ to trust. LAPACK reports the reciprocal of the estimate of $\kappa_1(A)$ with every solve of the expert drivers, and MATLAB warns when it is near $u$.

::: check chk:luc-estimate
1. Run @alg:luc-hager by hand on $B = \begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}$.
2. Why does the method use the 1-norm and not the 2-norm?
3. What does an estimate of $\kappa_1(A) = 10^{12}$ say about a solution computed in double precision?
:::
