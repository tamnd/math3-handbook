---
title: Newton's method in $\mathbb{R}^n$
---

The proof of the inverse function theorem solves $\mathbf{f}(\mathbf{x}) = \mathbf{y}$ by iteration with one fixed matrix $D\mathbf{f}(\mathbf{a})^{-1}$. Each step at least halves the error. Newton's method uses the Jacobian matrix at the current point instead, and near a solution it doubles the number of correct digits at each step. In N1 you met the method for one equation (@alg:newton). Here it solves a system of $n$ equations in $n$ unknowns.

## The step

Let $U \subseteq \mathbb{R}^n$ be open, and let $\mathbf{F} \colon U \to \mathbb{R}^n$ be differentiable. We want a point $\mathbf{p}$ with $\mathbf{F}(\mathbf{p}) = \mathbf{0}$. Near a guess $\mathbf{x}_k$, the map is close to its affine approximation, $\mathbf{F}(\mathbf{x}) \approx \mathbf{F}(\mathbf{x}_k) + D\mathbf{F}(\mathbf{x}_k)(\mathbf{x} - \mathbf{x}_k)$. Newton's method takes the zero of the affine approximation as the next guess. If $D\mathbf{F}(\mathbf{x}_k)$ is invertible, this is
$$ \mathbf{x}_{k+1} = \mathbf{x}_k - D\mathbf{F}(\mathbf{x}_k)^{-1}\mathbf{F}(\mathbf{x}_k) . $$ {#eq:inv-newton-step}
For $n = 1$ this is the step $x - f(x)/f'(x)$ of N1 (@def:newton-iteration). In practice you do not compute the inverse matrix. You solve the linear system $D\mathbf{F}(\mathbf{x}_k)\mathbf{s} = -\mathbf{F}(\mathbf{x}_k)$ for the step $\mathbf{s}$ by elimination, and put $\mathbf{x}_{k+1} = \mathbf{x}_k + \mathbf{s}$. Elimination with an LU factorization (@alg:lu) costs about $\tfrac23 n^3$ operations, a third of the cost of the inverse.

::: algorithm alg:newton-rn (Newton's method for a system)
1. given $\mathbf{F}$, its Jacobian matrix $D\mathbf{F}$, a start $\mathbf{x}_0$, a tolerance $\varepsilon > 0$ and a largest number $N$ of steps
2. set $\mathbf{x} = \mathbf{x}_0$
3. for $k = 1, \dots, N$
4. | solve $D\mathbf{F}(\mathbf{x})\mathbf{s} = -\mathbf{F}(\mathbf{x})$ by an LU factorization with pivoting; if $D\mathbf{F}(\mathbf{x})$ is singular, stop with a failure
5. | set $\mathbf{x} = \mathbf{x} + \mathbf{s}$
6. | if $\lVert \mathbf{s} \rVert \le \varepsilon$, return $\mathbf{x}$
7. stop with a failure: no convergence in $N$ steps
:::

The Go function `Solve` follows the algorithm. It uses the LU factorization of the A1 package `lu`, and it returns all the iterates, so that you can watch the convergence:

```go file=examples/N2/newtonrn/newtonrn.go region=newton
x := append([]float64(nil), x0...)
path := [][]float64{x}
for k := 0; k < maxIter; k++ {
    fx := f(x)
    for i := range fx {
        fx[i] = -fx[i]
    }
    perm, l, u, err := lu.FactorPivot(jac(x))
    if err != nil {
        return path, err // the Jacobian matrix is singular
    }
    s, err := lu.SolvePivot(perm, l, u, fx) // solve DF(x) s = -F(x)
    if err != nil {
        return path, err
    }
    next := make([]float64, len(x))
    for i := range x {
        next[i] = x[i] + s[i]
    }
    x = next
    path = append(path, x)
    if norm(s) <= tol {
        return path, nil
    }
}
return path, ErrNoConvergence
```

The test of step 6 looks at the size of the step, not at $\mathbf{F}(\mathbf{x})$. Near a solution, the step $\mathbf{s}$ is a good estimate of the error of $\mathbf{x}$ before the step, so the returned point is even closer to $\mathbf{p}$ than $\varepsilon$.

## An example

::: example ex:inv-newton-circle (A circle and a hyperbola)
The circle $x^2 + y^2 = 4$ and the hyperbola $xy = 1$ meet in four points. With $\mathbf{F}(x, y) = (x^2 + y^2 - 4, \ xy - 1)$,
$$ D\mathbf{F}(x, y) = \begin{bmatrix} 2x & 2y \\ y & x \end{bmatrix} . $$
Start at $\mathbf{x}_0 = (2, 1)$. Then $\mathbf{F}(\mathbf{x}_0) = (1, 1)$, and the first step solves
$$ \begin{bmatrix} 4 & 2 \\ 1 & 2 \end{bmatrix} \mathbf{s} = \begin{bmatrix} -1 \\ -1 \end{bmatrix}, \qquad \mathbf{s} = (0, -0.5), \qquad \mathbf{x}_1 = (2, 0.5) . $$
Next $\mathbf{F}(\mathbf{x}_1) = (0.25, 0)$, and the second step solves
$$ \begin{bmatrix} 4 & 1 \\ 0.5 & 2 \end{bmatrix} \mathbf{s} = \begin{bmatrix} -0.25 \\ 0 \end{bmatrix}, \qquad \mathbf{s} = \big(-\tfrac{1}{15}, \tfrac{1}{60}\big), \qquad \mathbf{x}_2 = \big(\tfrac{29}{15}, \tfrac{31}{60}\big) \approx (1.93333, 0.51667) . $$
The solution near the start is $\mathbf{p} = (2\cos 15^\circ, 2\sin 15^\circ) = \big(\tfrac{\sqrt6 + \sqrt2}{2}, \tfrac{\sqrt6 - \sqrt2}{2}\big) \approx (1.9318517, 0.5176381)$. Indeed $x^2 + y^2 = 4$, and $xy = 4\cos 15^\circ \sin 15^\circ = 2\sin 30^\circ = 1$. The errors $e_k = \lVert \mathbf{x}_k - \mathbf{p} \rVert$ are

| $k$ | $e_k$ | $e_k / e_{k-1}^2$ |
|---|---|---|
| 0 | $4.872 \cdot 10^{-1}$ | |
| 1 | $7.039 \cdot 10^{-2}$ | 0.30 |
| 2 | $1.772 \cdot 10^{-3}$ | 0.36 |
| 3 | $1.502 \cdot 10^{-6}$ | 0.48 |
| 4 | $1.128 \cdot 10^{-12}$ | 0.50 |

The number of correct digits roughly doubles at each step, and the ratio $e_k/e_{k-1}^2$ settles near $0.5$. The Go test checks these errors. @fig:inv-newton-rn-steps shows the iterates from two other starts. The other three solutions are $-\mathbf{p}$ and $\pm(2\sin 15^\circ, 2\cos 15^\circ)$, and Newton's method finds each of them from a start near it.
:::

::: figure fig:inv-newton-rn-steps {fig=n2-newton-rn-steps width=0.95}
Newton's method for $x^2 + y^2 = 4$, $xy = 1$. (a) The circle, the hyperbola (dashed), and the iterates from $(1, 0)$ and from $(0.2, 1.2)$, which reach two different solutions. (b) The error $e_k$ from the start $(2, 1)$ on a logarithmic scale. The curve bends down ever more steeply: this is quadratic convergence.
:::

## Quadratic convergence

The table suggests that $e_{k+1} \le K e_k^2$ for a constant $K$. The next theorem proves this, under a Lipschitz condition on the Jacobian matrix. It is a theorem about starts close to a solution: it assumes that a solution $\mathbf{p}$ exists, and that you start near it.

::: theorem thm:newton-rn (Quadratic convergence of Newton's method)
Let $U \subseteq \mathbb{R}^n$ be open, let $\mathbf{F} \colon U \to \mathbb{R}^n$ be differentiable, and let $\mathbf{p} \in U$ with $\mathbf{F}(\mathbf{p}) = \mathbf{0}$. Suppose that there are numbers $r > 0$, $\beta$ and $\gamma$ such that the closed ball $\bar B = \bar B(\mathbf{p}, r)$ lies in $U$ and, for all $\mathbf{x}, \mathbf{y}$ in $\bar B$,
$$ D\mathbf{F}(\mathbf{x}) \text{ is invertible with } \lVert D\mathbf{F}(\mathbf{x})^{-1} \rVert \le \beta, \qquad \lVert D\mathbf{F}(\mathbf{x}) - D\mathbf{F}(\mathbf{y}) \rVert \le \gamma \lVert \mathbf{x} - \mathbf{y} \rVert . $$
Put $K = \beta\gamma$. If $\lVert \mathbf{x}_0 - \mathbf{p} \rVert \le \rho$ with $\rho = \min(r, 1/(2K))$, then the Newton iterates @eq:inv-newton-step stay in $\bar B(\mathbf{p}, \rho)$, they converge to $\mathbf{p}$, and
$$ \lVert \mathbf{x}_{k+1} - \mathbf{p} \rVert \le K \lVert \mathbf{x}_k - \mathbf{p} \rVert^2 \quad \text{for all } k \ge 0 . $$ {#eq:inv-newton-quadratic}
:::

::: proof
Let $\mathbf{x}_k$ lie in $\bar B(\mathbf{p}, \rho)$, and put $M = D\mathbf{F}(\mathbf{x}_k)$ and $e_k = \lVert \mathbf{x}_k - \mathbf{p} \rVert$. Since $\mathbf{F}(\mathbf{p}) = \mathbf{0}$,
$$ \mathbf{x}_{k+1} - \mathbf{p} = \mathbf{x}_k - \mathbf{p} - M^{-1}\big(\mathbf{F}(\mathbf{x}_k) - \mathbf{F}(\mathbf{p})\big) = M^{-1}\Big( M(\mathbf{x}_k - \mathbf{p}) - \big(\mathbf{F}(\mathbf{x}_k) - \mathbf{F}(\mathbf{p})\big) \Big) . $$
To bound the large bracket, let $\mathbf{G}(\mathbf{x}) = \mathbf{F}(\mathbf{x}) - M\mathbf{x}$. The bracket is $-\big(\mathbf{G}(\mathbf{x}_k) - \mathbf{G}(\mathbf{p})\big)$. The Jacobian matrix of $\mathbf{G}$ is $D\mathbf{F}(\mathbf{x}) - D\mathbf{F}(\mathbf{x}_k)$. On the segment $[\mathbf{p}, \mathbf{x}_k]$, which lies in the ball, its norm is at most $\gamma \lVert \mathbf{x} - \mathbf{x}_k \rVert \le \gamma e_k$. The mean value inequality (@thm:mean-value-inequality) gives $\lVert \mathbf{G}(\mathbf{x}_k) - \mathbf{G}(\mathbf{p}) \rVert \le \gamma e_k \cdot e_k$. So
$$ e_{k+1} \le \lVert M^{-1} \rVert \, \gamma e_k^2 \le \beta\gamma e_k^2 = K e_k^2 . $$
Since $e_k \le \rho \le 1/(2K)$, this gives $e_{k+1} \le (K e_k) e_k \le \tfrac12 e_k$, so $\mathbf{x}_{k+1}$ lies in $\bar B(\mathbf{p}, \rho)$ too. By induction all the iterates lie in this ball, @eq:inv-newton-quadratic holds for all $k$, and $e_k \le 2^{-k} e_0 \to 0$.
:::

::: lean thm:newton-rn
:::

If $\mathbf{F}$ is of class $C^2$ and $D\mathbf{F}(\mathbf{p})$ is invertible, then numbers $r$, $\beta$ and $\gamma$ as in the theorem exist. The second derivatives are bounded on a small closed ball, which gives $\gamma$ by the mean value inequality applied to the entries of $D\mathbf{F}$. The bound $\beta$ comes from the argument of Step 4 in the proof of @thm:inverse-function: where $\lVert D\mathbf{F}(\mathbf{p})^{-1} \rVert \, \lVert D\mathbf{F}(\mathbf{x}) - D\mathbf{F}(\mathbf{p}) \rVert \le \tfrac12$, the matrix $D\mathbf{F}(\mathbf{x})$ is invertible, and $\lVert D\mathbf{F}(\mathbf{x})^{-1} \rVert \le 2 \lVert D\mathbf{F}(\mathbf{p})^{-1} \rVert$ (@exr:inv-perturbation). So Newton's method converges quadratically from every start close enough to a solution where the Jacobian matrix is invertible. In N1, @thm:newton-quadratic says the same for one equation.

The theorem does not say how close is close enough, because it assumes that you know $\mathbf{p}$. The theorem of Kantorovich in @exr:inv-kantorovich uses only quantities at the start $\mathbf{x}_0$, and it proves that a solution exists.

::: pitfall pit:inv-newton-singular
Newton's method fails where the Jacobian matrix is singular. For the circle and the hyperbola, $\det D\mathbf{F}(x, y) = 2(x^2 - y^2)$, which is zero on the lines $y = \pm x$. From the start $(0, 0)$ the matrix $D\mathbf{F}$ is zero, and the Go function returns the error of a zero pivot. Near these lines the steps are long and can jump far away. A start far from all solutions can also lead to a cycle or to points outside the domain.
:::

## Basins

From which starts does Newton's method reach a given solution? The set of these starts is the basin of the solution. Already in the plane the basins can have a complicated shape. Take the system
$$ x^3 - 3xy^2 = 1, \qquad 3x^2 y - y^3 = 0 , $$
which says $z^3 = 1$ for the complex number $z = x + iy$, since $(x + iy)^3 = x^3 - 3xy^2 + i(3x^2y - y^3)$. Its solutions are the three cube roots of unity, $(1, 0)$ and $\big(-\tfrac12, \pm\tfrac{\sqrt3}{2}\big)$. The Jacobian matrix of the left sides is
$$ \begin{bmatrix} 3x^2 - 3y^2 & -6xy \\ 6xy & 3x^2 - 3y^2 \end{bmatrix} , $$
which is the matrix of the multiplication by the complex number $3z^2 = 3(x^2 - y^2) + 6ixy$. So the Newton step @eq:inv-newton-step is the division by $3z^2$, and in complex numbers it reads $z \mapsto z - (z^3 - 1)/(3z^2)$. The Go function `Basin` runs it from a start and reports which root it reaches:

```go file=examples/N2/basins/basins.go region=basin
for k := 0; k <= maxIter; k++ {
    for i, r := range Roots {
        if cmplx.Abs(z-r) < tol {
            return i, k
        }
    }
    if z == 0 {
        return -1, k // DF(0) is the zero matrix
    }
    z = Step(z)
}
return -1, maxIter
```

@fig:inv-newton-basins shows the result on a grid of $200 \times 200$ starts. Near each root its basin is a large region, as @thm:newton-rn predicts. Between the basins the picture has detail at every scale: one can prove that each point of the boundary of one basin lies on the boundary of all three. Cayley asked in 1879 for a description of these basins, and noted that the question for cubic equations seemed hard [@cayley1879]. An answer came only with the theory of iteration of rational functions in the twentieth century.

::: figure fig:inv-newton-basins {fig=n2-newton-basins width=0.6}
The basins of Newton's method for $z^3 = 1$, written as a system of two real equations, on the square $[-2, 2]^2$. Each start has the colour of the root that the method reaches from it. The three roots are marked. The basins are symmetric under the rotation by $120^\circ$ about the origin and under the reflection in the $x$-axis.
:::

::: check chk:inv-newton
1. Do one Newton step for the system $x^2 + y^2 = 4$, $xy = 1$ from $(1, 0)$, and check the point $(2.5, 1)$ in @fig:inv-newton-rn-steps.
2. For a linear system $A\mathbf{x} = \mathbf{b}$ with $A$ invertible, how many Newton steps does it take to reach the solution from any start?
:::
