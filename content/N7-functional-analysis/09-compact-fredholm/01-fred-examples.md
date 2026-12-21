---
title: Fredholm's equation
---

This section solves the equation of the opening for each $\lambda$, and then each equation whose kernel is a finite sum of products. The answers already show the pattern of the whole chapter. N3 Section 8.3 solved the equation only for small $|\lambda|$, and promised Fredholm's theory for the other values. Section 9.5 keeps that promise for each continuous kernel.

## The kernel xy

Let $A$ be the operator with the kernel $x y$, on $C[0, 1]$ or on $L^2[0, 1]$:
$$ (A f)(x) = x \int_0^1 y \, f(y) \, dy . $$
Its range is the line of the multiples of $x$. We solve $f - \lambda A f = g$ for a given $g$. Put $c = \int_0^1 y f(y) \, dy$. Then each solution has the form $f = g + \lambda c x$. Multiply this by $y$ and integrate. Since $\int_0^1 y^2 \, dy = \frac13$,
$$ c = \int_0^1 y \, g(y) \, dy + \frac{\lambda c}{3} , \qquad \text{so} \qquad \Big( 1 - \frac{\lambda}{3} \Big) c = \int_0^1 y \, g(y) \, dy . $$
Conversely, each $c$ that solves this scalar equation gives the solution $f = g + \lambda c x$. Two cases occur.

1. If $\lambda \ne 3$, then $c$ is unique, and the equation has exactly one solution for each $g$. For $g = 1$ we have $\int_0^1 y \, dy = \frac12$, so $c = \frac{3}{2 (3 - \lambda)}$, the solution of @ex:cmap-fredholm.
2. If $\lambda = 3$, the scalar equation reads $0 = \int_0^1 y \, g(y) \, dy$. If this fails, there is no solution. For $g = 1$ it fails, since $\int_0^1 y \, dy = \frac12$. If it holds, then each $c$ works, and the solutions $g + 3 c x$ form a line. The homogeneous equation $f = 3 A f$ has the nonzero solutions $c x$.

In case 2 the condition on $g$ is that $g$ is orthogonal in $L^2[0, 1]$ to $x$, the solution of the homogeneous equation. The kernel $x y$ is symmetric. For a kernel $k(x, y)$ that is not symmetric, Section 9.5 shows that the condition uses the transposed kernel $k(y, x)$.

## Kernels of finite rank

The same method works for each kernel
$$ k(x, y) = \sum_{i=1}^m a_i(x) \, b_i(y) $$
with continuous functions $a_i$ and $b_i$ on $[0, 1]$. Such a kernel is called degenerate. Let $T$ be its integral operator. For a solution $f$ of $f - \lambda T f = g$, put $c_i = \int_0^1 b_i(y) f(y) \, dy$. Then $f = g + \lambda \sum_j c_j a_j$. Multiply by $b_i$ and integrate. This gives the linear system
$$ c_i - \lambda \sum_{j=1}^m \Big( \int_0^1 b_i a_j \Big) c_j = \int_0^1 b_i \, g \qquad (i = 1, \dots, m) . $$
With the matrix $B_{ij} = \int_0^1 b_i a_j$ the system is $(I - \lambda B) c = r$, where $r_i = \int_0^1 b_i g$. If $\det(I - \lambda B) \ne 0$, there is exactly one solution for each $g$. The zeros of $\det(I - \lambda B)$ are at most $m$ values of $\lambda$. For the kernel $x y$, $m = 1$ and $\det(I - \lambda B) = 1 - \frac{\lambda}{3}$.

::: algorithm alg:fred-degenerate (Equations with a degenerate kernel)
1. given $\lambda$, the functions $a_1, \dots, a_m$, $b_1, \dots, b_m$ and $g$ on $[0, 1]$, and a quadrature rule with nodes $t_q$ and weights $w_q$
2. for $i, j = 1, \dots, m$, set $B_{ij} = \sum_q w_q \, b_i(t_q) \, a_j(t_q)$ and $r_i = \sum_q w_q \, b_i(t_q) \, g(t_q)$
3. solve $(I - \lambda B) c = r$; if the matrix is singular, report it
4. return $f = g + \lambda \sum_j c_j a_j$
:::

```go file=examples/N7/fredholm/fredholm.go region=degenerate
m := len(a)
r := Gauss(q)
mat := make([][]float64, m)
rhs := make([]float64, m)
for i := range m {
    mat[i] = make([]float64, m)
    for j := range m {
        s := 0.0
        for t, x := range r.X {
            s += r.W[t] * b[i](x) * a[j](x)
        }
        mat[i][j] = -lambda * s
    }
    mat[i][i] += 1
    for t, x := range r.X {
        rhs[i] += r.W[t] * b[i](x) * g(x)
    }
}
c, err := solve(mat, rhs)
if err != nil {
    return nil, err
}
f := func(x float64) float64 {
    s := g(x)
    for i := range m {
        s += lambda * c[i] * a[i](x)
    }
    return s
}
```

The Go code uses the Gauss rule with $q$ nodes, which is exact for polynomials of degree up to $2q - 1$. For $a_1(x) = b_1(x) = x$, $g = 1$ and $\lambda = 2$, it gives $B_{11} = \frac13$, $r_1 = \frac12$ and $c_1 = \frac32$, so $f(x) = 1 + 3 x$. For $\lambda = 3$ it reports a singular matrix.

## The plan of the chapter

A degenerate kernel has an operator with a range of finite dimension, and linear algebra settles everything. The kernels of $K$ and $V$ are not degenerate. Section 9.2 shows that their operators are limits of operators with a range of finite dimension. Such limits are compact, and Sections 9.3 to 9.6 prove that the two cases above are the only cases for each compact operator. Sections 9.7 and 9.8 go beyond linear equations with compact operators.

::: check chk:fred-examples
1. Solve $f - \lambda A f = x$ for $\lambda \ne 3$.
2. For $\lambda = 3$, is $f - 3 A f = x^2 - \frac12$ solvable? If so, find all solutions.
3. Find the matrix $B$ for the kernel $k(x, y) = 1 + x y$ with $a_1 = b_1 = 1$ and $a_2(x) = b_2(x) = x$.
:::
