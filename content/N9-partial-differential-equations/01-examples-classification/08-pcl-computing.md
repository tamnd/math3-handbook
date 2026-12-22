---
title: Computing a type
---

The package `examples/N9/classify` finds the type of an equation at a point, and the growth of errors in Hadamard's problem.

::: algorithm alg:pcl-type (The type from the eigenvalues)
Input: the symmetric matrix $M = (a_{ij})$ of the symbol at a point, and a tolerance $\varepsilon > 0$. Output: the numbers $n_+$, $n_-$, $n_0$ and the type.

1. Compute the eigenvalues $\lambda_1, \dots, \lambda_n$ of $M$ by Jacobi rotations.
2. Let $m = \max_i |\lambda_i|$. If $m = 0$, return "not of order 2".
3. Count $\lambda_i$ as zero if $|\lambda_i| \le \varepsilon m$, and count the signs of the others.
4. Return the type of @def:pcl-types-n, or "none" if the counts fit no type.
:::

A Jacobi rotation makes one entry outside the diagonal equal to $0$. After a few sweeps over all pairs the matrix is diagonal up to rounding. Without the tolerance, rounding could change the type of a parabolic matrix. The function `classify` does step 4.

```go file=examples/N9/classify/classify.go region=type
// classify returns the type for the numbers of positive, negative and
// zero eigenvalues.
func classify(pos, neg, zero int) string {
    n := pos + neg + zero
    switch {
    case zero == n:
        return "not of order 2"
    case pos == n || neg == n:
        return "elliptic"
    case zero == 0 && (pos == 1 || neg == 1):
        return "hyperbolic"
    case zero == 1 && (pos == n-1 || neg == n-1):
        return "parabolic"
    }
    return "none"
}
```

The next table shows results of the program with $\varepsilon = 10^{-12}$. The last line is the steady flow of a gas with the Mach number $M$, from @exr:pcl-mach.

| Equation | Eigenvalues | Type |
| --- | --- | --- |
| $u_{xx} + 4u_{xy} + u_{yy} = 0$ | $3$, $-1$ | hyperbolic |
| $u_{xx} - 2u_{xy} + u_{yy} = u_x$ | $2$, $0$ | parabolic |
| $y u_{xx} + u_{yy} = 0$ at $y = -0.25$ | $1$, $-0.25$ | hyperbolic |
| $2(u_{xy} + u_{yz} + u_{zx}) = 0$ | $2$, $-1$, $-1$ | hyperbolic |
| $(1 - M^2) u_{xx} + u_{yy} = 0$ at $M = 0.8$ | $1$, $0.36$ | elliptic |

A test of the package checks @prop:pcl-sylvester: it compares the types of $M$ and $J M J^{\mathsf T}$ for $100$ random pairs $M$ and $J$.

## The growth of an error

::: algorithm alg:pcl-hadamard (The growth factor in Hadamard's problem)
Input: a frequency $n \ge 1$ and a height $y > 0$. Output: the decimal logarithm of the growth factor $G = \sinh(ny)/n$.

1. Compute $\log G = ny + \log \frac{1 - e^{-2ny}}{2n}$, which does not overflow for large $ny$.
2. Return $\log G / \log 10$.
:::

```go file=examples/N9/classify/classify.go region=growth
// Growth returns the decimal logarithm of sinh(ny)/n for n >= 1, y > 0.
func Growth(n, y float64) float64 {
    return (n*y + math.Log(-math.Expm1(-2*n*y)/(2*n))) / math.Ln10
}
```

An error $\varepsilon \sin nx$ in the data $u_y(x, 0)$ gives the error $\varepsilon G \sin nx$ in the solution at the height $y$. For $y = 1$ the program gives $G = 1.1 \cdot 10^3$ at $n = 10$ and $G = 1.3 \cdot 10^{41}$ at $n = 100$. With the factor $e^{-10}$ of Hadamard's data the second number becomes $6.1 \cdot 10^{36}$.

A grid with the step $h$ in $x$ can carry sines up to the frequency $\pi/h$. For $h = 0.1$ the largest $n$ is $31$, with $G = 4.7 \cdot 10^{11}$ at $y = 1$. For $h = 0.01$ it is $314$, with $G = 3.7 \cdot 10^{133}$. Double precision has the relative error $10^{-16}$. So the finer grid gives a worse result.

::: pitfall pit:pcl-grid (A smooth picture proves nothing)
On a coarse grid the computed solution of Hadamard's problem can look smooth and correct, since the grid does not carry the high frequencies. Find the type of the equation first, and check that the data fit it. Halve the step and compare.
:::

::: check chk:pcl-computing
1. Why does @alg:pcl-type compare $|\lambda_i|$ with $\varepsilon m$ and not with $\varepsilon$?
2. For $y = 0.1$ and $n = 100$, estimate $G$ without a program.
3. Must the eigenvalues of $M$ and of $J M J^{\mathsf T}$ be equal?
:::
