---
title: Stability
---

A pendulum that hangs down comes back after a small push. A pencil balanced on its tip falls over. Both are at rest at the start, and the difference shows only when something pushes them. Near a state of rest, many systems follow $\mathbf{x}' = A\mathbf{x}$, where $\mathbf{x}$ is the small distance from the rest. The rest is safe if every such distance dies out. This section shows that the eigenvalues of $A$ decide this, and that the same question for iterations has a similar answer.

## Stable systems

::: definition def:stable (Stable)
The system $\mathbf{x}' = A\mathbf{x}$ is **stable** if each solution satisfies $\mathbf{x}(t) \to \mathbf{0}$ as $t \to \infty$. The iteration $\mathbf{u}_{k+1} = A\mathbf{u}_k$ is stable if each solution satisfies $\mathbf{u}_k \to \mathbf{0}$ as $k \to \infty$.
:::

::: lean def:stable
:::

Many books say "asymptotically stable" for this, and keep "stable" for the weaker property that the solutions stay bounded. For a diagonalizable matrix the answer is in @eq:dyn-solution and @eq:eig-recurrence. We allow complex eigenvalues and eigenvectors, and use the complex exponential $e^{(a+bi)t} = e^{at}(\cos bt + i\sin bt)$. Its size is $|e^{(a+bi)t}| = e^{at}$, since $\cos^2 bt + \sin^2 bt = 1$. With this definition, $(e^{\lambda t})' = \lambda e^{\lambda t}$ for complex $\lambda$ too, and @prop:dyn-diagonalizable holds with complex numbers.

::: proposition prop:stability (Stability from the eigenvalues)
Let $A$ be a real $n \times n$ matrix that is diagonalizable over the complex numbers, with the eigenvalues $\lambda_1, \dots, \lambda_n$.

1. The system $\mathbf{x}' = A\mathbf{x}$ is stable exactly when each eigenvalue has a negative real part.
2. The iteration $\mathbf{u}_{k+1} = A\mathbf{u}_k$ is stable exactly when each eigenvalue has $|\lambda_i| < 1$.
:::

::: proof
1. Write $\mathbf{x}_0 = \sum c_i\mathbf{v}_i$ in a basis of eigenvectors. The solution $\mathbf{x}(t) = \sum c_ie^{\lambda_i t}\mathbf{v}_i$ has terms of the sizes $|c_i|e^{(\operatorname{Re}\lambda_i)t}\|\mathbf{v}_i\|$. If each real part is negative, each term tends to $\mathbf{0}$, and so does $\mathbf{x}(t)$. If some $\lambda = a + bi$ has $a \ge 0$, with the eigenvector $\mathbf{v}$, then $e^{\lambda t}\mathbf{v}$ is a solution of size $e^{at}\|\mathbf{v}\| \ge \|\mathbf{v}\|$. Its real part and its imaginary part are real solutions, since $A$ is real. They do not both tend to $\mathbf{0}$, because $e^{\lambda t}\mathbf{v}$ does not. So the system is not stable.
2. The same argument with $\lambda_i^k$ in place of $e^{\lambda_i t}$, of size $|\lambda_i|^k$.
:::

::: lean prop:stability
:::

The proposition also holds for each $A$, diagonalizable or not, but the proof needs the Jordan form of @rem:eig-jordan. For the matrix $\lambda I + N$ of @ex:dyn-exp-examples, the solutions contain $te^{\lambda t}$, which tends to 0 when $\lambda < 0$, since the exponential wins over the factor $t$. Volume A2 gives the general proof.

## The trace and the determinant

For a $2 \times 2$ matrix the test needs no eigenvalues at all.

::: corollary cor:dyn-trace-det (Stability of a $2 \times 2$ system)
A real $2 \times 2$ system $\mathbf{x}' = A\mathbf{x}$ is stable exactly when $\operatorname{tr} A < 0$ and $\det A > 0$.
:::

::: proof
If the eigenvalues are real, both are negative exactly when their sum $\operatorname{tr} A$ is negative and their product $\det A$ is positive. If they are $a \pm bi$ with $b \ne 0$, then $\operatorname{tr} A = 2a$ and $\det A = a^2 + b^2 > 0$, and the real part $a$ is negative exactly when $\operatorname{tr} A < 0$. The matrices with a double eigenvalue $\lambda$ that are not diagonalizable have $\operatorname{tr} A = 2\lambda$ and $\det A = \lambda^2$, and they are stable exactly when $\lambda < 0$, by the remark after @prop:stability.
:::

::: lean cor:dyn-trace-det
:::

@fig:trace-det-stability puts the four kinds of portrait of @sec:linear-odes on the trace-determinant plane of @fig:trace-det-plane. Below the axis $\det A = 0$ lie the saddles. Above it, the parabola $\det A = (\operatorname{tr} A)^2/4$ separates the nodes from the spirals, and the positive $\det$ axis holds the centers. The stable systems fill the quarter on the left above the axis.

::: figure fig:trace-det-stability {fig=a1-trace-det-stability width=0.75}
The trace-determinant plane of $2 \times 2$ systems $\mathbf{x}' = A\mathbf{x}$. The stable systems fill the tinted quarter, $\operatorname{tr} A < 0$ and $\det A > 0$. The parabola $\det A = (\operatorname{tr} A)^2/4$ separates the nodes (real eigenvalues) from the spirals (complex eigenvalues), saddles lie below the trace axis, and centers lie on the positive determinant axis. The dots mark the four matrices of @fig:phase-gallery.
:::

::: example ex:dyn-spring (A damped spring)
A mass on a spring with friction obeys $y'' + cy' + ky = 0$ with $k > 0$ and $c \ge 0$. As a system, $A = \begin{bmatrix} 0 & 1 \\ -k & -c \end{bmatrix}$, with $\operatorname{tr} A = -c$ and $\det A = k > 0$. The system is stable exactly when $c > 0$: any friction brings the mass to rest. For $c^2 < 4k$ the point $(\operatorname{tr} A, \det A)$ lies above the parabola, the portrait is a spiral, and the mass swings with decreasing amplitude. For $c^2 > 4k$ it is a node, and the mass creeps back without a swing. For $c = 0$ it is a center, and the mass swings for ever.
:::

## Iterations

For an iteration the line $\operatorname{Re}\lambda = 0$ is replaced by the circle $|\lambda| = 1$. A Markov chain is never stable in the sense of @def:stable, because it has the eigenvalue 1, and indeed its states tend to $\mathbf{q}$, not to $\mathbf{0}$. But the error $\mathbf{e}_k = \mathbf{x}_k - \mathbf{q}$ satisfies $\mathbf{e}_{k+1} = P\mathbf{e}_k$ and has the entry sum 0. On the subspace of such vectors, the eigenvalues of a regular chain have $|\lambda| < 1$, by @thm:perron-positive, and the iteration of the errors is stable.

A computer that solves $\mathbf{x}' = A\mathbf{x}$ replaces it by an iteration. The simplest method, [Euler's method]{.idx}, takes a small time step $h$ and follows the arrow $A\mathbf{x}$ for that time:
$$ \mathbf{x}_{k+1} = \mathbf{x}_k + hA\mathbf{x}_k = (I + hA)\mathbf{x}_k . $$
The matrix $I + hA$ is made of the first two terms of the series of $e^{hA}$, and $e^{hA}$ gives the exact step by @sec:matrix-exponential. Its eigenvalues are $1 + h\lambda_i$, so by @prop:stability the method is stable exactly when each $|1 + h\lambda_i| < 1$. This can fail when the system itself is stable, and it can hold when it is not. A program compares the two iterations.

::: algorithm alg:phase-portrait (Euler steps against the exact solution)
1. from $\mathbf{x}_0$, compute the Euler steps $\mathbf{x}_{k+1} = \mathbf{x}_k + hA\mathbf{x}_k$ for $k = 0, \dots, n - 1$
2. compute $E = e^{hA}$ once by @alg:expm, and the exact samples $\mathbf{y}_{k+1} = E\mathbf{y}_k$ from $\mathbf{y}_0 = \mathbf{x}_0$
3. return both lists of points
:::

```go file=examples/A1/ode/phase.go region=euler
pts := [][]float64{x0}
x := x0
for range n {
    ax := mulVec(a, x)
    y := make([]float64, len(x))
    for i := range x {
        y[i] = x[i] + h*ax[i] // one step along the arrow Ax
    }
    x = y
    pts = append(pts, x)
}
return pts
```

```go file=examples/A1/ode/phase.go region=exact
step := Expm(a, h) // computed once
pts := [][]float64{x0}
for k := range n {
    pts = append(pts, mulVec(step, pts[k]))
}
return pts
```

::: example ex:dyn-euler-center (Euler's method on a center)
For $J = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ the solutions are circles. The Euler matrix $I + hJ = \begin{bmatrix} 1 & -h \\ h & 1 \end{bmatrix}$ is a rotation-scaling matrix with the eigenvalues $1 \pm hi$ of size $\sqrt{1 + h^2} > 1$. So each Euler step multiplies the length by $\sqrt{1 + h^2}$, and the points spiral out. With $h = 0.25$, the 25 steps up to $t = 6.25$, about one turn, multiply the length by $(1.0625)^{12.5} \approx 2.13$. @fig:euler-vs-exact shows the spiral.
:::

::: figure fig:euler-vs-exact {fig=a1-euler-vs-exact width=0.6}
Euler's method for $\mathbf{x}' = J\mathbf{x}$ from $(1, 0)$ with the steps $h = 0.25$ (dots, 25 steps) and $h = 0.1$ (the inner spiral, 63 steps), against the exact samples $e^{khJ}\mathbf{x}_0$ on the unit circle (in the accent colour). The exact steps stay on the circle; the Euler steps leave it.
:::

For a stable system the danger is a large step. For $x' = -10x$ the Euler step multiplies by $1 - 10h$, and the iteration is stable only for $h < 0.2$. A step $h = 0.3$ gives the factor $-2$, and the numbers explode in sign-changing jumps, although each true solution decays. A system with eigenvalues of widely different sizes, a [stiff system]{.idx}, forces a tiny $h$ on Euler's method, and numerical analysis uses other methods for it.

::: pitfall pit:dyn-transient (Stable does not mean small)
The matrix $A = \begin{bmatrix} -1 & 20 \\ 0 & -1 \end{bmatrix}$ has the double eigenvalue $-1$, and $\mathbf{x}' = A\mathbf{x}$ is stable. But $e^{tA} = e^{-t}\begin{bmatrix} 1 & 20t \\ 0 & 1 \end{bmatrix}$, and from $(0, 1)$ the first entry $20te^{-t}$ reaches $20/e \approx 7.4$ at $t = 1$ before it decays. The eigenvalues decide the long run, not the size of the solutions on the way.
:::

::: check chk:dyn-stability
1. Is $\mathbf{x}' = A\mathbf{x}$ stable for $A = \begin{bmatrix} -3 & 2 \\ 1 & -2 \end{bmatrix}$? Is $\mathbf{u}_{k+1} = A\mathbf{u}_k$ stable for the same $A$?
2. For which steps $h > 0$ is Euler's method stable for $x' = -4x$?
3. A $2 \times 2$ matrix has the trace $-1$ and the determinant $-6$. What kind of portrait does $\mathbf{x}' = A\mathbf{x}$ have?
:::
