---
title: Computing
---

Two numerical questions come from this chapter. What is the dimension of an orbit? What are the two factors of a matrix in the polar decomposition?

## The dimension of an orbit

Let $G$ act linearly on $\mathbb{R}^n$, and let the elements of a basis of $\mathfrak{g}$ act by the $n \times n$ matrices $X_1, \dots, X_d$. By part 1 of @prop:gsub-orbit the dimension of the orbit of $v$ is the dimension of the span of $X_1v, \dots, X_dv$. So it is the rank of a matrix, and no group element has to be computed.

::: algorithm alg:gsub-orbit-dimension (Dimension of an orbit)
Input: rational $n \times n$ matrices $X_1, \dots, X_d$, the action of a basis of $\mathfrak{g}$, and $v \in \mathbb{Q}^n$. Output: $\dim Gv$.

1. Compute the vectors $X_1v, \dots, X_dv$.
2. Write them as the rows of a $d \times n$ matrix, and find its rank by row reduction over $\mathbb{Q}$.
3. Return the rank.
:::

The package of Chapter 1 has the row reduction. The rank is $n$ minus the dimension of the null space.

```go file=examples/G12/subgroups/orbit.go region=orbit
func OrbitDimension(xs []Matrix, v []*big.Rat) int {
    rows := liealgebra.New(len(xs), len(v))
    for i, x := range xs {
        for r := range v {
            for c := range v {
                p := new(big.Rat).Mul(x[r][c], v[c])
                rows[i][r].Add(rows[i][r], p)
            }
        }
    }
    return len(v) - len(liealgebra.NullSpace(rows, len(v)))
}
```

::: example ex:gsub-binary-cubics (Binary cubic forms)
$SL(2, \mathbb{R})$ acts on the space of the forms $ax^3 + bx^2y + cxy^2 + dy^3$, of dimension $4$, by linear changes of the variables. Up to sign the Lie algebra acts by $y\partial_x$, $x\partial_y$ and $x\partial_x - y\partial_y$. For $f = x^3$ this gives $3x^2y$, $0$ and $3x^3$, so the orbit has the dimension $2$. For $x^2y$ we get $2xy^2$, $x^3$ and $x^2y$, and the dimension is $3$. For $x^3 + y^3$ it is $3$ too. No orbit has the dimension $4$, because $\dim SL(2, \mathbb{R}) = 3$.
:::

## The polar factor

A2 computes the unitary factor of an invertible matrix $A$ by the iteration of Newton
$$ X_0 = A , \qquad X_{k+1} = \tfrac12\big( X_k + (X_k^*)^{-1} \big) , $$ {#eq:gsub-newton}
and sketches why it converges (@alg:spec-polar-newton). Here we find the exact error, and a test for when to stop. Let $s_1, \dots, s_n > 0$ be the [[singular-value|singular values]] of $A$. For a matrix $M$ let $\lVert M \rVert$ be the operator norm.

::: proposition prop:gsub-newton (The error of the Newton iteration)
Let $A$ be an invertible complex $n \times n$ matrix with $A = UP$, where $U$ is unitary and $P$ is positive definite. Then all $X_k$ of @eq:gsub-newton are invertible, and $X_k \to U$. With $\tau = \max_i |s_i - 1|/(s_i + 1) < 1$,
$$ \lVert X_k - U \rVert = \frac{2\tau^{2^k}}{1 - \tau^{2^k}} \quad (k \ge 1) , \qquad \lVert X_{k+1} - U \rVert \le \lVert X_{k+1} - X_k \rVert^2 \quad (k \ge 1) . $$ {#eq:gsub-newton-error}
:::

::: proof
Write $P = V\operatorname{diag}(s_1, \dots, s_n)V^{-1}$ with $V$ unitary. If $X_k = UV\operatorname{diag}(s_i^{(k)})V^{-1}$ with $s_i^{(k)} > 0$, then $(X_k^*)^{-1} = UV\operatorname{diag}(1/s_i^{(k)})V^{-1}$. So $X_{k+1}$ has the same form with
$$ s_i^{(k+1)} = \frac12\Big( s_i^{(k)} + \frac{1}{s_i^{(k)}} \Big) > 0 . $$
Hence all $X_k$ are invertible. Put $t_i^{(k)} = (s_i^{(k)} - 1)/(s_i^{(k)} + 1)$. Then $|t_i^{(k)}| < 1$, and the formula for $s_i^{(k+1)}$ gives $t_i^{(k+1)} = (t_i^{(k)})^2$. So $t_i^{(k)} = (t_i^{(0)})^{2^k} \to 0$. Since $U$ and $V$ are unitary, $\lVert X_k - U \rVert = \max_i |s_i^{(k)} - 1|$, and $s - 1 = 2t/(1 - t)$. For $k \ge 1$ all $t_i^{(k)}$ are at least $0$. The function $2t/(1 - t)$ is increasing on $[0, 1)$, which gives the first formula.

For the second, let $s \ge 1$ be one of the $s_i^{(k)}$ and $s' = \frac12(s + 1/s)$. Then $s' - 1 = (s - 1)^2/(2s)$ and $s - s' = (s - 1)(s + 1)/(2s)$. So
$$ s' - 1 = (s - s')^2 \, \frac{2s}{(s + 1)^2} \le \tfrac12(s - s')^2 , $$
because $4s \le (s + 1)^2$. Take the maximum over $i$.
:::

The proof gives the factor $\frac12$ in the second bound, which we do not need. The number of correct digits doubles with each step, once $\tau^{2^k}$ is small. If a step changes the matrix by $10^{-8}$, the new error is less than $10^{-16}$ in exact arithmetic. If $A$ is not invertible, $X_1$ does not exist, and the program returns an error.

::: algorithm alg:gsub-polar (Polar decomposition in a group)
Input: an element $A$ of a group $G$ as in @thm:gsub-polar, and a tolerance $\delta$. Output: approximations of $k \in K$ and $P = e^X$ with $A = ke^X$.

1. Put $Y = A$.
2. Compute $Y' = \frac12(Y + (Y^*)^{-1})$, and let $c$ be the Frobenius norm of $Y' - Y$. Put $Y = Y'$.
3. If $c > \delta$, repeat step 2.
4. Return $k = Y$ and $P = k^*A$.
:::

The Frobenius norm is at least the operator norm, so the test is on the safe side. The matrix $X$ is the logarithm of $P$, from the eigenvalues of $P$. By @thm:gsub-polar the limit $k$ is in $K$. The iterates are in $G$ only at the start, in general. For $G = SL(2, \mathbb{R})$ the determinant of $X_1$ is $s_1^{(1)}s_2^{(1)} > 1$, unless $A \in K$.

```go file=examples/G12/subgroups/polar.go region=polar
func Polar(a Mat, tol float64) (Mat, int, error) {
    x := a
    for k := 1; k <= 100; k++ {
        y, err := step(x)
        if err != nil {
            return nil, k, err
        }
        if y.Dist(x) <= tol {
            return y, k, nil
        }
        x = y
    }
    return nil, 100, ErrSlow
}

func step(x Mat) (Mat, error) {
    inv, err := x.Inverse()
    if err != nil {
        return nil, err
    }
    y := inv.Star()
    for i := range y {
        for j := range y {
            y[i][j] = (x[i][j] + y[i][j]) / 2
        }
    }
    return y, nil
}
```

::: example ex:gsub-polar-shear (Five steps)
Let $A = \begin{pmatrix} 2 & 1 \\ 0 & 1 \end{pmatrix}$. The matrix $\begin{pmatrix} 3 & 1 \\ -1 & 3 \end{pmatrix}/\sqrt{10}$ is a rotation $k$, and $P = k^{\mathsf{T}}A = \begin{pmatrix} 6 & 2 \\ 2 & 4 \end{pmatrix}/\sqrt{10}$ is positive definite. So these are the two factors, and
$$ k \approx \begin{pmatrix} 0.9487 & 0.3162 \\ -0.3162 & 0.9487 \end{pmatrix} . $$
The singular values are $(\sqrt{10} \pm \sqrt 2)/2$, which is $2.2882$ and $0.8740$. So $\tau = 0.39177$, and @eq:gsub-newton-error gives the errors

| $k$ | $1$ | $2$ | $3$ | $4$ | $5$ |
| --- | --- | --- | --- | --- | --- |
| $\lVert X_k - U \rVert$ | $0.3626$ | $0.0483$ | $1.11 \cdot 10^{-3}$ | $6.16 \cdot 10^{-7}$ | $1.90 \cdot 10^{-13}$ |

Five steps give the factor with an error below $10^{-12}$.
:::

The tests compare the program with the singular value decomposition for 1000 random real and complex matrices of the sizes $1$ to $6$, with $s_{\max} \le 100 \, s_{\min}$. The two unitary factors agree to $10^{-12}$.

::: check chk:gsub-computing
1. Find $\dim Gv$ for $G = SO(3)$ acting on $\mathbb{R}^3$ and $v \ne 0$ from the vectors $X_iv$.
2. What does the iteration do if $A$ is unitary?
3. Let $A = aI$ with $a > 0$. Find $X_1$, and check the first formula of @eq:gsub-newton-error for $k = 1$.
:::
