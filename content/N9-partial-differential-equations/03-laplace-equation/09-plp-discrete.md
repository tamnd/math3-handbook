---
title: The discrete Laplace equation
---

## Mean values on a grid

Let $Q = (0, 1)^2$ and $h = \frac1N$ with $N \ge 2$. The grid points are $(ih, jh)$ with $0 \le i, j \le N$. A grid point is interior if it lies in $Q$, and it is a boundary point if it lies on $\partial Q$ and is not a corner. Each interior point $P$ has four neighbors $P_{\mathrm e}, P_{\mathrm w}, P_{\mathrm n}, P_{\mathrm s}$ at the distance $h$ to the east, west, north and south. For a function $U$ on the grid let
$$ \Delta_h U(P) = \frac{U(P_{\mathrm e}) + U(P_{\mathrm w}) + U(P_{\mathrm n}) + U(P_{\mathrm s}) - 4U(P)}{h^2} . $$ {#eq:plp-discrete-laplacian}
The equation $\Delta_h U(P) = 0$ says that $U(P)$ is the mean of the values at the four neighbors. So the mean value property is the definition here, and the maximum principle follows as before.

::: lemma lem:plp-discrete-maximum (Discrete maximum principle)
Let $\Delta_h W \ge 0$ at all interior points. Then the maximum of $W$ over the interior points and the boundary points is attained at a boundary point.
:::

::: proof
Let $M$ be the maximum, attained at an interior point $P$. Then $M = W(P)$ is at most the mean of the values at the four neighbors, and none of them exceeds $M$. So all four are equal to $M$. Go from $P$ to the west and repeat the argument. After at most $N - 1$ steps we reach a boundary point with the value $M$.
:::

::: lean lem:plp-discrete-maximum
:::

The five-point equations for $-\Delta u = f$ on $Q$, $u = g$ on $\partial Q$, are
$$ -\Delta_h U = f \ \text{ at the interior points} , \qquad U = g \ \text{ at the boundary points} . $$ {#eq:plp-five-point}
They are $(N - 1)^2$ linear equations for $(N - 1)^2$ unknowns. If $f = 0$ and $g = 0$, the lemma for $U$ and $-U$ gives $U = 0$. A square linear system whose homogeneous system has only the solution $0$ has exactly one solution for all data. On the grid, uniqueness gives existence at once.

::: proposition prop:plp-five-point (The error of the five-point equations) {lean="none: needs the discrete maximum principle with a comparison function and Taylor bounds for the five-point stencil, a long computation not done here"}
Let $u$ be of class $C^4$ on an open set that contains $\bar Q$, let $-\Delta u = f$ on $Q$, and let $U$ be the solution of @eq:plp-five-point with $g = u$. Let $|u_{xxxx}| \le M$ and $|u_{yyyy}| \le M$ on $\bar Q$. Then at all interior and boundary points
$$ |U - u| \le \frac{M h^2}{48} . $$ {#eq:plp-five-point-error}
:::

::: proof
By @prop:hder-five-point, $|\Delta_h u - \Delta u| \le \tau$ with $\tau = \frac{M h^2}{6}$ at the interior points. Since $\Delta_h U = -f = \Delta u$ there, the error $E = U - u$ satisfies $|\Delta_h E| \le \tau$, and $E = 0$ at the boundary points.

Let $q(x) = \frac14 |x - c|^2$ with the center $c$ of the square. For polynomials of degree $2$ the operator $\Delta_h$ is exact, so $\Delta_h q = 1$. Then $W = \pm E + \tau q$ has $\Delta_h W \ge 0$. By @lem:plp-discrete-maximum, $W$ is at most its maximum over the boundary points, where $E = 0$ and $q \le \frac14 \cdot \frac12 = \frac18$. Since $q \ge 0$, we get $\pm E \le W \le \frac{\tau}{8} = \frac{M h^2}{48}$.
:::

This is the discrete form of @prop:plp-bound, with the same quadratic function. For $u = \sin(\pi x) \sinh(\pi y) / \sinh \pi$ we have $M = \pi^4$. The program finds these errors:

| $N$ | Largest error | Bound $\pi^4 h^2/48$ | Factor |
| --- | --- | --- | --- |
| $8$ | $4.32 \cdot 10^{-3}$ | $3.17 \cdot 10^{-2}$ | |
| $16$ | $1.11 \cdot 10^{-3}$ | $7.93 \cdot 10^{-3}$ | $3.90$ |
| $32$ | $2.78 \cdot 10^{-4}$ | $1.98 \cdot 10^{-3}$ | $3.99$ |
| $64$ | $6.96 \cdot 10^{-5}$ | $4.95 \cdot 10^{-4}$ | $3.99$ |

When $h$ is halved, the error falls by a factor near $4$.

::: example ex:plp-grid-center (One quarter on the grid)
Take the square with the top side at $1$ and the other sides at $0$, and let $N$ be even, so that the center is a grid point. The sum of the four rotated grid solutions has the boundary values $1$, so it is $1$ at all interior points. Hence $U(c) = \frac14$ exactly, for each even $N$. For $N = 2$ there is one unknown, the mean of $1, 0, 0, 0$.

This $u$ is not of class $C^4$ up to the corners, so @prop:plp-five-point does not apply to it. Near the two hot corners the error is larger.
:::

## Relaxation

One can solve the equations by repeated averages. Go through the interior points and replace $U(P)$ by the value that makes the equation at $P$ true. It is better to go too far on purpose, with a factor $\omega$ larger than $1$.

::: algorithm alg:plp-relax (Relaxation with a factor)
Input: $N$, the functions $f$ and $g$, a factor $\omega$ and a tolerance. Output: an approximate solution $U$ of @eq:plp-five-point.

1. Set $U = g$ at the boundary points and $U = 0$ at the interior points.
2. For each interior point $P$, row by row, compute $d$ as the mean of the four neighbors plus $\frac{h^2}{4} f(P)$ minus $U(P)$. Replace $U(P)$ by $U(P) + \omega d$ at once.
3. Repeat step 2 until all $|d|$ in one sweep are at most the tolerance.
:::

```go file=examples/N9/laplace/laplace.go region=sweep
// Sweep does one step of relaxation with the factor omega for
// -Laplace(u) = f, and returns the largest residual that it met.
func Sweep(u Grid, f func(x, y float64) float64, omega float64) float64 {
    n := len(u) - 1
    h := 1 / float64(n)
    worst := 0.0
    for i := 1; i < n; i++ {
        for j := 1; j < n; j++ {
            mean := (u[i+1][j] + u[i-1][j] + u[i][j+1] + u[i][j-1]) / 4
            d := mean + h*h/4*f(float64(i)*h, float64(j)*h) - u[i][j]
            u[i][j] += omega * d
            worst = math.Max(worst, math.Abs(d))
        }
    }
    return worst
}
```

::: proposition prop:plp-relax (Relaxation converges) {lean="none: Mathlib has no convergence of the Jacobi or Gauss-Seidel relaxation for the discrete Laplacian"}
For each $\omega$ with $0 < \omega < 2$ and each start, the values of @alg:plp-relax without the stopping rule converge to the solution of @eq:plp-five-point.
:::

::: proof
Fix the boundary values, and let
$$ J(U) = \frac12 \sum (U(P) - U(P'))^2 - h^2 \sum_P f(P) U(P) . $$ {#eq:plp-energy}
The first sum is over the pairs of neighbors of which at least one is interior, and the second over the interior points. As a function of $U(P)$ with the other values fixed, $J$ is $2U(P)^2$ plus terms of lower degree, and its derivative is $4U(P) - \sum U(P') - h^2 f(P) = -4d$. So the change of $U(P)$ by $\omega d$ changes $J$ by
$$ -4d \cdot \omega d + 2 (\omega d)^2 = -2\omega(2 - \omega) d^2 \le 0 . $$ {#eq:plp-energy-step}
The quadratic part of $J$ is positive for $U \ne 0$. Indeed, if it is $0$ for a grid function with the boundary values $0$, all neighbors have equal values, and $U = 0$. So $J$ is bounded below, and the sum of all $d^2$ over all steps is finite. Hence $d \to 0$.

In one sweep each value changes by at most $\omega \max |d|$. So after the sweep the residuals of all equations are small too, and they tend to $0$ from sweep to sweep. The matrix of the system is invertible, so the values converge to the solution.
:::

The steady state has the least energy $J$. Chapter 8 proves this for the Laplace equation itself. The speed depends strongly on $\omega$. For $N = 32$ and the square with one hot side, the program needs $1820$ sweeps until $|d| \le 10^{-10}$ with $\omega = 1$, but $626$ with $\omega = 1.5$ and $137$ with $\omega = 1.82$. With $\omega = 1.9$ it needs $226$. @fig:plp-relax shows how the error falls.

::: figure fig:plp-relax {fig=n9-plp-relax width=0.8}
The square with one hot side, $N = 32$, with three factors $\omega$: the largest difference from the solution of the five-point equations, against the number of sweeps. The vertical scale is logarithmic.
:::

::: pitfall pit:plp-small-change (A small change is not a small error)
With $\omega = 1$ the changes $d$ become small long before the error does. For $N = 32$ the error is about $100$ times $|d|$ after many sweeps. A safe test uses the largest value $\tau$ of $|\Delta_h U + f|$ after the sweep. By the proof of @prop:plp-five-point, the error is at most $\frac{\tau}{8}$.
:::

::: check chk:plp-discrete
1. Solve @eq:plp-five-point by hand for $N = 3$, with $f = 0$, the value $1$ at the top boundary points and $0$ at the others.
2. For which $N$ does @eq:plp-five-point-error guarantee an error of at most $10^{-6}$ if $M = \pi^4$?
3. What does relaxation with $\omega = 2$ do to $J$? Can it converge from a start that is not the solution?
:::
