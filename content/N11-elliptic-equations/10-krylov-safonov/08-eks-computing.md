---
title: A scheme that keeps the maximum principle
---

## Weights that are not negative

Let $n = 2$ and $h = \frac1N$. We want to solve $-A : D^2 u = f$ on a grid with the step $h$. A second difference in the direction of a vector $e$ with integer entries is
$$ \delta_e^2 u(x) = u(x + he) - 2u(x) + u(x - he) . $$
For a smooth $u$ it is close to $h^2 \, D^2 u(x) e \cdot e$. So if $A = \sum_e w_e \, e \otimes e$, then
$$ L_h u(x) = - \frac{1}{h^2} \sum_e w_e(x) \, \delta_e^2 u(x) $$ {#eq:eks-scheme}
is close to $-A : D^2 u$. In the matrix of $L_h$ the entries off the diagonal are $-\frac{w_e}{h^2}$. By @prop:emx-discrete the discrete maximum principle holds if all $w_e \ge 0$. A scheme @eq:eks-scheme with $w_e \ge 0$ is a **monotone scheme**: the value at $x$ is an increasing function of the values at its neighbors.

For a matrix that is not diagonal, the directions $e_1$ and $e_2$ are not enough. The next choice uses the eight nearest points, with the four directions
$$ (1, 0) , \quad (0, 1) , \quad (1, 1) , \quad (1, -1) . $$

::: proposition prop:eks-nine-points (Which matrices have nine points)
1. A symmetric $2 \times 2$ matrix $A$ has a representation $A = \sum_e w_e \, e \otimes e$ with these four directions and with all $w_e \ge 0$ if and only if
$$ a_{11} \ge |a_{12}| \quad \text{and} \quad a_{22} \ge |a_{12}| . $$ {#eq:eks-dominant}
Then $a_{11} - |a_{12}|$, $a_{22} - |a_{12}|$, $\max(a_{12}, 0)$ and $\max(-a_{12}, 0)$ are such weights.
2. Let $\kappa \ge 1$. All matrices with the eigenvalues $1$ and $\kappa$ satisfy @eq:eks-dominant if and only if $\kappa \le 3 + 2 \sqrt2 = 5.828$.
:::

::: proof
*Part 1.* Call the weights $w_1, \dots, w_4$ in the order of the directions. The equation $A = \sum_e w_e \, e \otimes e$ says
$$ a_{11} = w_1 + w_3 + w_4 , \qquad a_{22} = w_2 + w_3 + w_4 , \qquad a_{12} = w_3 - w_4 . $$
If all $w_e \ge 0$, then $|a_{12}| \le w_3 + w_4$, and this is at most $a_{11}$ and at most $a_{22}$. Conversely, the weights in the proposition satisfy the three equations.

*Part 2.* If the axis of $\kappa$ has the angle $\theta$, then $a_{11} = \frac{\kappa + 1}{2} + \frac{\kappa - 1}{2} \cos 2 \theta$ and $a_{12} = \frac{\kappa - 1}{2} \sin 2 \theta$. For $a_{22}$ the sign of the cosine changes. The largest value of $|\sin 2\theta| - \cos 2\theta$ over all $\theta$ is $\sqrt2$. So @eq:eks-dominant holds for all $\theta$ if and only if $\kappa + 1 \ge \sqrt2 \, (\kappa - 1)$. This says $\kappa \le \frac{\sqrt2 + 1}{\sqrt2 - 1} = (1 + \sqrt2)^2$.
:::

::: example ex:eks-hundred (Eigenvalues 1 and 100)
Let $A$ have the eigenvalue $100$ in the direction $(2, 1)$ and $1$ across it. Then
$$ A = I + \tfrac{99}{5} \, (2, 1) \otimes (2, 1) = \begin{pmatrix} 80.2 & 39.6 \\ 39.6 & 20.8 \end{pmatrix} . $$
Here $a_{22} < a_{12}$. The formula of the proposition gives the weights $40.6$, $-18.8$, $39.6$ and $0$. What happens if we use them? Take one interior point with $f = 0$, the boundary value $1$ above and below it, and $0$ at the other neighbors. The scheme gives $u = \frac{-18.8}{61.4} = -0.306$. A probability or a temperature would be negative. By part 1 no other choice of weights on the nine points helps. But the first formula for $A$ is itself a representation: the weights $1$, $1$ and $19.8$ in the directions $(1, 0)$, $(0, 1)$ and $(2, 1)$. The neighbors in the direction $(2, 1)$ are farther away. For the axis $(1, 1)$ there is no trouble: the matrix with the eigenvalues $1$ and $100$ has $a_{11} = a_{22} = 50.5$ and $a_{12} = 49.5$.
:::

@fig:eks-stencil shows this stencil and two others.

::: figure fig:eks-stencil {fig=n11-eks-stencil width=0.95}
Directions and weights for three matrices. (a) The identity. (b) The matrix with the rows $(3, 2)$ and $(2, 3)$, with the eigenvalues $1$ and $5$. (c) The matrix of @ex:eks-hundred needs a neighbor at two steps to the right and one step up.
:::

Motzkin and Wasow showed that a wide enough stencil exists for all matrices with given bounds $a_0$ and $a_1$ [@motzkinwasow1952]. The width grows with $\frac{a_1}{a_0}$, and near the boundary the far neighbors need care.

## The program

::: algorithm alg:eks-scheme (Nine points with a test of signs)
Input: a number $N$, a matrix $A(x)$ at each interior point of the grid on the unit square, functions $f$ and $g$, and a tolerance. Output: the solution of $L_h u = f$ with $u = g$ on the boundary, or a failure. At each interior point compute the four weights of @prop:eks-nine-points. If one is negative, stop with a failure. Start with $u = 0$ inside. Visit the interior points row by row, and replace $u(x)$ by
$$ \frac{h^2 f(x) + \sum_e w_e \, \big( u(x + he) + u(x - he) \big)}{2 \sum_e w_e} . $$
Repeat until no value changes by more than the tolerance.
:::

```go file=examples/N11/nondivergence/nondivergence.go region=scheme
// Weights returns the weights of the nine-point scheme for m in the directions
// (1,0), (0,1), (1,1), (1,-1), and false if one of them is negative.
func Weights(m Matrix) (w [4]float64, ok bool) {
    d := math.Abs(m.A12)
    w = [4]float64{m.A11 - d, m.A22 - d, math.Max(m.A12, 0), math.Max(-m.A12, 0)}
    return w, w[0] >= 0 && w[1] >= 0
}

// Solve finds the solution of -a:D^2 u = f at the points (i/n, j/n) of the unit
// square, with u = g on the boundary, by sweeps until no value changes by more
// than tol. It returns false if a weight is negative.
func Solve(n int, a func(i, j int) Matrix, f, g func(i, j int) float64, tol float64) ([][]float64, bool) {
    u, w := make([][]float64, n+1), make([][][4]float64, n+1)
    for i := range u {
        u[i], w[i] = make([]float64, n+1), make([][4]float64, n+1)
        for j := range u[i] {
            if i == 0 || j == 0 || i == n || j == n {
                u[i][j] = g(i, j)
                continue
            }
            var ok bool
            if w[i][j], ok = Weights(a(i, j)); !ok {
                return nil, false
            }
        }
    }
    h2 := 1 / float64(n*n)
    for change := math.Inf(1); change > tol; {
        change = 0
        for i := 1; i < n; i++ {
            for j := 1; j < n; j++ {
                c := w[i][j]
                s := h2*f(i, j) + c[0]*(u[i+1][j]+u[i-1][j]) + c[1]*(u[i][j+1]+u[i][j-1]) +
                    c[2]*(u[i+1][j+1]+u[i-1][j-1]) + c[3]*(u[i+1][j-1]+u[i-1][j+1])
                v := s / (2 * (c[0] + c[1] + c[2] + c[3]))
                change = math.Max(change, math.Abs(v-u[i][j]))
                u[i][j] = v
            }
        }
    }
    return u, true
}
```

Each step replaces a value by a mean of its neighbors, and this explains the speed. Near the boundary the sweeps settle fast, and in the middle the news from the boundary needs about $N^2$ sweeps. For large $N$ a direct solver is better.

How good is the solution? If $u$ is smooth, monotonicity turns a small error in the equation into a small error in $u$, with a constant that knows only $a_0$ and $a_1$.

::: proposition prop:eks-convergence (Error of the scheme)
Let $U = (0, 1)^2$, let $A(x)$ satisfy @eq:eks-dominant at each $x \in U$ and have the bounds $a_0$ and $a_1$. Let $u$ be of class $C^4$ on $\bar U$ with $-A : D^2 u = f$, and let $D$ be the largest absolute value of a fourth derivative of $u$ in a direction of length $1$. The solution $u_h$ of @alg:eks-scheme for exact arithmetic and the tolerance $0$ satisfies
$$ |u_h - u| \le \frac{a_1 D}{24 \, a_0} \, h^2 \qquad \text{at all grid points.} $$ {#eq:eks-convergence}
:::

::: proof
*The error in the equation.* Taylor's formula on the segment from $x - he$ to $x + he$ gives $|\delta_e^2 u - h^2 D^2 u \, e \cdot e| \le \frac{h^4}{12} |e|^4 D$. We have $|e|^2 \le 2$ and $\sum_e w_e |e|^2 = \operatorname{tr} A \le 2 a_1$. So $|L_h u - f| \le \frac{h^2}{12} \cdot 2 \cdot 2 a_1 D = \frac{a_1 D}{3} h^2 = T$.

*A comparison function.* The weights are not all $0$, because $A \ne 0$. If $w_e > 0$ at $x$, we can move from $x$ to $x + he$. In each of the four directions either the first coordinate grows, or it stays and the second one grows. So after finitely many moves we reach the boundary, and @prop:emx-discrete holds. Let $\psi(x) = |x - (\frac12, \frac12)|^2$. For a polynomial of degree $2$ the difference quotients are exact, so $L_h \psi = -2 \operatorname{tr} A \le -4 a_0$. The functions $W = \pm (u_h - u) + \frac{T}{4 a_0} \psi$ satisfy $L_h W \le T - T = 0$, and on the boundary $0 \le W \le \frac{T}{4 a_0} \cdot \frac12$. So $W \le \frac{T}{8 a_0}$ everywhere, and this is @eq:eks-convergence.
:::

For $u = \sin(2x_1 + x_2) \, e^{x_2}$ and a matrix with the eigenvalues $1$ and $5$ whose axis turns with $x$, the tests find the largest errors $0.00375$, $0.00091$ and $0.000226$ for $N = 8$, $16$ and $32$. The quotients are close to $4$. If $A$ is rough, $u$ is not of class $C^4$, and the proposition says nothing. The maximum principle still holds, and @exr:eks-compute looks at the Hölder continuity.

## Contact sets by computer

The second program finds the contact set of a function in the plane, in the sense of @def:eks-contact. In dimension $1$ the smallest concave function above the points of a graph is the upper edge of a convex hull, and one pass from left to right finds it. In dimension $2$ we use slopes: for each $p$ of a list let $\beta(p) = \max_x (u(x) - p \cdot x)$. The plane $\beta(p) + p \cdot x$ touches the graph from above. The minimum over all $p$ of the list is a concave function above $u$, and where it is equal to $u$, up to the step of the list, there are contact points.

::: algorithm alg:eks-contact (Upper contact set and slopes)
Input: the values of $u$ on a grid and at points of the boundary, and two lists of numbers $p_1$ and $p_2$. Output: the function $E(x) = \min_p (\beta(p) + p \cdot x)$, and the number of slopes $p$ for which the maximum $\beta(p)$ is larger inside than on the boundary. For each $p_1$ compute first $\max_{x_1} (u(x) - p_1 x_1)$ for each $x_2$. Then for each $p_2$ the maximum over $x_2$ needs only one pass through a column.
:::

```go file=examples/N11/nondivergence/nondivergence.go region=contact
// Point is a point of the plane with the value of a function there.
type Point struct{ X, Y, U float64 }

// Contact takes the values u[i][j] at the points (xs[i], ys[j]), with NaN
// outside the domain, values on the boundary, and lists of slopes. It returns
// the smallest function env[i][j] >= u[i][j] that is a minimum of planes with
// these slopes, and the number of slopes for which the maximum of u(x) - p x is
// larger inside than on the boundary.
func Contact(xs, ys []float64, u [][]float64, edge []Point, ps, qs []float64) (env [][]float64, inner int) {
    env = make([][]float64, len(xs))
    for i := range env {
        env[i] = make([]float64, len(ys))
        for j := range env[i] {
            env[i][j] = math.Inf(1)
        }
    }
    row, low := make([]float64, len(ys)), make([]float64, len(ys))
    for _, p := range ps {
        for j := range ys { // the maximum over x for each y
            row[j], low[j] = math.Inf(-1), math.Inf(1)
            for i, x := range xs {
                if v := u[i][j] - p*x; v > row[j] {
                    row[j] = v
                }
            }
        }
        for _, q := range qs {
            in, out := math.Inf(-1), math.Inf(-1)
            for j, y := range ys {
                if v := row[j] - q*y; v > in {
                    in = v
                }
            }
            for _, e := range edge {
                if v := e.U - p*e.X - q*e.Y; v > out {
                    out = v
                }
            }
            if in > out {
                inner++
            }
            top := math.Max(in, out) // the plane top + p x + q y lies above u
            for j, y := range ys {
                if v := top + q*y; v < low[j] {
                    low[j] = v
                }
            }
        }
        for i, x := range xs {
            for j := range ys {
                env[i][j] = math.Min(env[i][j], low[j]+p*x)
            }
        }
    }
    return env, inner
}
```

The first loop makes the program fast: $m$ values of $p_1$ and $m$ values of $p_2$ on a grid with $m^2$ points need about $m^3$ steps, and not $m^4$.

This gives a test of @sec:eks-abp in numbers. For $u = 1 - |x|^2$ on the unit disc the area of the slopes that are counted is $12.485$, and the exact value is $4 \pi = 12.566$. For the function of @fig:eks-slopes the area of the slopes is $61.9$ and the integral of $|\det D^2 u|$ over the contact set is $63.2$, on a grid of $200 \times 200$ cells. The program counts $63$ percent of the disc as the contact set. The exact part is $1 - \frac{1.2}{2.2 \sqrt2}$, about $61$ percent.

## A random walk {#sec:eks-p4-link link=P4}

This optional section links the chapter to P4 Stochastic Processes. The rest of the book does not depend on it.

The weights give probabilities. Let a point walk on the grid. From $x$ it steps to $x + he$ or to $x - he$, each with the probability
$$ P(x, x \pm he) = \frac{w_e(x)}{2 S(x)} , \qquad S(x) = \sum_e w_e(x) . $$ {#eq:eks-walk}
It stops at the first time $\tau$ at which it is on the boundary. For $A = I$ this is the simple random walk. The equation $L_h u = f$ is the same as
$$ u(x) = \sum_y P(x, y) \, u(y) + \frac{h^2 f(x)}{2 S(x)} . $$
For $f = 0$ this says that $u$ is harmonic for the walk (@def:drift-harmonic). For $f \ge 0$ and $g \ge 0$ @thm:drift-minimal-solution gives a formula for the solution, as an expected value over the paths that start at $x$:
$$ u(x) = \mathbb{E}_x \Big[ g(X_\tau) + \sum_{k < \tau} \frac{h^2 f(X_k)}{2 S(X_k)} \Big] . $$ {#eq:eks-expectation}
@ex:drift-two-ends is this formula in dimension $1$ with $f = 0$. A weight that is negative is not a probability. So the condition @eq:eks-dominant decides also if the walk exists. @fig:eks-walk shows paths for two matrices.

::: figure fig:eks-walk {fig=n11-eks-walk width=0.9}
Three paths of the walk @eq:eks-walk from the center of a disc to its boundary. (a) $A = I$. (b) $A$ has the rows $(3, 2)$ and $(2, 3)$, and the paths prefer the direction $(1, 1)$, which belongs to the eigenvalue $5$.
:::

One step has the mean $0$ and the matrix of second moments $\frac{h^2}{S(x)} A(x)$. For $A = I$ the paths approach a Brownian motion (@def:bmc-brownian-rd) as $h \to 0$. For general $A$ the limit is a diffusion, and P6 constructs it from a stochastic equation. For such a process $X_t$ with $A = \frac12 \sigma \sigma^T$ the theorems of this chapter are statements about paths.

- *The Alexandrov maximum principle.* Let $f = \mathbf{1}_E$ and $g = 0$. Then $u(x)$ is the expected time that the path spends in $E$ before it leaves $U$. So this time is at most $C d \, |E|^{1/n}$. A set of measure $0$ gets no time, whatever the matrix does. Krylov proved such estimates for processes.
- *The measure estimate.* Each set of almost full measure in $Q_1$ is hit with a probability of at least $\frac1M$ before the path leaves $Q_{4 \sqrt n}$, if it starts in $Q_3$. The paper of Krylov and Safonov from 1979 has this in its title [@krylovsafonov1979].
- *The Hölder estimate.* Two paths that start close to each other have almost the same chances. This answers the question from the start of the chapter, with $\frac{a_1}{a_0} = 5$.

::: check chk:eks-computing
1. Find the four weights for the matrix with the rows $(2, -1)$ and $(-1, 3)$.
2. Let $A$ have the eigenvalues $1$ and $\kappa$ with the axis $(1, 1)$. For which $\kappa$ are nine points enough?
3. In @prop:eks-convergence let $u$ be a polynomial of degree $3$. What is the error?
4. In @alg:eks-contact let the list of slopes have only $p = 0$. What are $E$ and the count?
:::
