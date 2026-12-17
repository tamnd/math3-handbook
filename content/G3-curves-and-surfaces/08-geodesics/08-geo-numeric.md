---
title: Geodesics by computer
---

Except on the simplest surfaces, the geodesic equations have no solution in closed form. A computer solves them step by step, and the same method carries vectors by parallel transport. The harder problem is to find a geodesic between two given points. We solve it by shooting: we change the initial velocity until the geodesic hits the target.

## Integrating the equations

With the state $\mathbf{y} = (u, v, u', v') \in \mathbb{R}^4$, the system @eq:geo-equations is $\mathbf{y}' = \mathbf{f}(\mathbf{y})$, where
$$ \mathbf{f}(u, v, u', v') = \Big( u', \ v', \ -\sum_{i, j} \Gamma^1_{ij}\,(x^i)'(x^j)', \ -\sum_{i, j} \Gamma^2_{ij}\,(x^i)'(x^j)' \Big) . $$ {#eq:geo-first-order}
The sums run over $i, j = 1, 2$, so the mixed symbol appears twice, as $2\Gamma^k_{12}$ in @eq:geo-equations. The program needs the Christoffel symbols as a function of $(u, v)$. For a surface of revolution they come from @eq:geo-revolution-symbols. For a general chart they come from the metric by the differences of @alg:egr-christoffel in Chapter 7.

::: algorithm alg:geo-equations (The right side of the geodesic equations)
Input: a function that returns the eight symbols $\Gamma^k_{ij}(u, v)$, and a state $(u, v, u', v')$.

1. Compute the symbols at $(u, v)$, and let $d = (u', v')$.
2. For $k = 1, 2$, set $a_k = -\sum_{i, j} \Gamma^k_{ij}\,d_i d_j$.
3. Return $(u', v', a_1, a_2)$.
:::

```go file=examples/G3/geodesic/geodesic.go region=equations
// Rate is the right side of the geodesic equations written as a system of order one: the second derivative of
// the k-th coordinate is -Gamma^k_ij d^i d^j, summed over i and j, where d = (u', v') is the velocity.
func Rate(g Symbols, y State) State {
    gam := g(y[0], y[1])
    d := [2]float64{y[2], y[3]}
    var acc [2]float64
    for k := 0; k < 2; k++ {
        for i := 0; i < 2; i++ {
            for j := 0; j < 2; j++ {
                acc[k] -= gam[k][i][j] * d[i] * d[j]
            }
        }
    }
    return State{y[2], y[3], acc[0], acc[1]}
}
```

We solve $\mathbf{y}' = \mathbf{f}(\mathbf{y})$ with the classical Runge-Kutta method, as in @sec:scv-numeric. It makes an error of order $h^4$ with the step $h$.

::: algorithm alg:geo-integrate (A geodesic by the Runge-Kutta method)
Input: the symbols, an initial state $\mathbf{y}_0 = (u_0, v_0, u_0', v_0')$, a time $T$ and a number $n$ of steps.

1. Set $h = T/n$.
2. For $i = 0, 1, \dots, n - 1$, compute $\mathbf{k}_1 = \mathbf{f}(\mathbf{y}_i)$, $\mathbf{k}_2 = \mathbf{f}(\mathbf{y}_i + h\mathbf{k}_1/2)$, $\mathbf{k}_3 = \mathbf{f}(\mathbf{y}_i + h\mathbf{k}_2/2)$ and $\mathbf{k}_4 = \mathbf{f}(\mathbf{y}_i + h\mathbf{k}_3)$, and set $\mathbf{y}_{i+1} = \mathbf{y}_i + h(\mathbf{k}_1 + 2\mathbf{k}_2 + 2\mathbf{k}_3 + \mathbf{k}_4)/6$.
3. Return $\mathbf{y}_0, \dots, \mathbf{y}_n$.
:::

```go file=examples/G3/geodesic/geodesic.go region=integrate
// Integrate solves y' = f(y) from y0 over [0, T] by n steps of the classical Runge-Kutta method of order four,
// and returns the n + 1 states.
func Integrate(f func(State) State, y0 State, T float64, n int) []State {
    h := T / float64(n)
    ys := make([]State, n+1)
    ys[0] = y0
    for s := 0; s < n; s++ {
        y := ys[s]
        k1 := f(y)
        k2 := f(axpy(y, h/2, k1))
        k3 := f(axpy(y, h/2, k2))
        k4 := f(axpy(y, h, k3))
        for i := range y {
            y[i] += h / 6 * (k1[i] + 2*k2[i] + 2*k3[i] + k4[i])
        }
        ys[s+1] = y
    }
    return ys
}

func axpy(y State, c float64, k State) State {
    for i := range y {
        y[i] += c * k[i]
    }
    return y
}

// Geodesic returns the states of the geodesic with y0 = (u, v, u', v') at the times kT/n, k = 0, ..., n.
func Geodesic(g Symbols, y0 State, T float64, n int) []State {
    return Integrate(func(y State) State { return Rate(g, y) }, y0, T, n)
}
```

The tests check the program against answers that we know. On the unit sphere, the geodesic from $(u, v) = (0, 0)$ with the unit velocity $(\cos 0.7, \sin 0.7)$ is a great circle by @prop:geo-sphere. Over $0 \le t \le 2.5$ with $2500$ steps the largest error in space is $2.9 \times 10^{-14}$. On the torus with $A = 2$ and $R = 0.8$, three geodesics run for the time $40$ with $40000$ steps. Their Clairaut constants $r\cos\theta$ are $1.683506$, $1.843813$ and $2.361451$, and they stay constant to about $10^{-14}$, as @thm:geo-clairaut says. The same geodesic with the exact symbols and with the symbols from differences of the metric ends at points $9.3 \times 10^{-7}$ apart after the time $5$. The differences cost accuracy but not much.

## Shooting

To find a geodesic from $\mathbf{p} = \mathbf{x}(p_1, p_2)$ to $\mathbf{q} = \mathbf{x}(q_1, q_2)$, let $\mathbf{e}(\mathbf{w})$ be the point, in the chart, at the time $1$ of the geodesic from $\mathbf{p}$ with the initial velocity $\mathbf{w} = (u_0', v_0')$. We solve the two equations $\mathbf{F}(\mathbf{w}) = \mathbf{e}(\mathbf{w}) - (q_1, q_2) = \mathbf{0}$ in the two unknowns by [[newton-method|Newton's method]]. When $\mathbf{q}$ is near $\mathbf{p}$, the guess $\mathbf{w} = (q_1 - p_1, q_2 - p_2)$ is good, since $\exp_{\mathbf{p}}$ is close to the identity near $\mathbf{0}$ by @thm:geo-exp-diffeo.

::: algorithm alg:geo-shooting (A geodesic between two points by shooting)
Input: the symbols, the points $(p_1, p_2)$ and $(q_1, q_2)$ in the chart, a first guess $\mathbf{w}$, the number $n$ of steps, a step $\delta$ for the differences, a tolerance and a largest number of iterations.

1. Compute $\mathbf{F}(\mathbf{w})$ with @alg:geo-integrate, from the state $(p_1, p_2, w_1, w_2)$ to the time $1$.
2. If $\lVert \mathbf{F}(\mathbf{w}) \rVert$ is below the tolerance, or the iterations are used up, return $\mathbf{w}$ and $\lVert \mathbf{F}(\mathbf{w}) \rVert$.
3. For $j = 1, 2$, form the $j$-th column of the matrix $J$ of $\mathbf{F}'(\mathbf{w})$ as $(\mathbf{F}(\mathbf{w} + \delta\mathbf{e}_j) - \mathbf{F}(\mathbf{w} - \delta\mathbf{e}_j))/(2\delta)$.
4. Replace $\mathbf{w}$ by $\mathbf{w} - J^{-1}\mathbf{F}(\mathbf{w})$, and go to step 1.
:::

```go file=examples/G3/geodesic/geodesic.go region=shooting
// Shoot looks for the velocity w at p for which the geodesic reaches q at t = 1. It applies Newton's method to
// F(w) = end(w) - q from the guess w, where end(w) is the point at t = 1 found with n steps, and the 2 x 2 matrix
// of F' is formed by central differences with the step dw. It returns the velocities that Newton's method
// visits, ending with the last one, and the distance from the last end point to q in the chart.
func Shoot(g Symbols, p, q, w [2]float64, n int, dw, tol float64, maxIter int) ([][2]float64, float64) {
    end := func(w [2]float64) [2]float64 {
        ys := Geodesic(g, State{p[0], p[1], w[0], w[1]}, 1, n)
        y := ys[n]
        return [2]float64{y[0] - q[0], y[1] - q[1]}
    }
    trials := [][2]float64{w}
    F := end(w)
    for it := 0; it < maxIter && math.Hypot(F[0], F[1]) > tol; it++ {
        var J [2][2]float64
        for j := 0; j < 2; j++ {
            wp, wm := w, w
            wp[j] += dw
            wm[j] -= dw
            Fp, Fm := end(wp), end(wm)
            J[0][j] = (Fp[0] - Fm[0]) / (2 * dw)
            J[1][j] = (Fp[1] - Fm[1]) / (2 * dw)
        }
        det := J[0][0]*J[1][1] - J[0][1]*J[1][0]
        w[0] -= (J[1][1]*F[0] - J[0][1]*F[1]) / det
        w[1] -= (J[0][0]*F[1] - J[1][0]*F[0]) / det
        trials = append(trials, w)
        F = end(w)
    }
    return trials, math.Hypot(F[0], F[1])
}
```

The test shoots on the torus with $A = 2$ and $R = 0.8$ from $\mathbf{p} = \mathbf{x}(0, 0.3)$ to $\mathbf{q} = \mathbf{x}(1.5, 2.0)$, with $400$ steps and $\delta = 10^{-6}$. The guess $\mathbf{w} = (1.5, 1.7)$ is poor, and the first Newton step overshoots to $(0.0147, 14.32)$. Then Newton's method recovers. After seven steps it stops at $\mathbf{w} = (0.687829470, 3.442596155)$, and the geodesic misses $\mathbf{q}$ by $6.7 \times 10^{-15}$ in the chart. Its length is the speed $\sqrt{E u_0'^2 + G v_0'^2} = 3.346648$. @fig:geo-shooting shows the trials and the miss. In the last steps the number of correct digits about doubles at each step, as Newton's method promises near a simple root.

::: figure fig:geo-shooting {fig=g3-geo-shooting width=1.0}
Shooting on the torus with $A = 2$ and $R = 0.8$ from $\mathbf{p} = \mathbf{x}(0, 0.3)$ to $\mathbf{q} = \mathbf{x}(1.5, 2.0)$. Left: the geodesics on $[0, 1]$ with the initial velocities that Newton's method tries, from the guess $\mathbf{w} = \mathbf{q} - \mathbf{p}$ in the chart. The last one hits $\mathbf{q}$. Right: the miss in the chart on a scale of powers of $10$, against the step of Newton's method. The computer checked that the method ends at the value of the Go program to $10^{-8}$, with a miss below $10^{-12}$.
:::

Shooting finds a geodesic, not the shortest one. Points of the torus are joined by infinitely many geodesics, which wind round the tube or round the axis in different ways, and the guess decides which one Newton's method finds. If the guess is poor, the method may fail to converge at all (@exr:geo-shooting-compute).

## Parallel transport

The system @eq:geo-transport-system for a parallel field along a given curve $(u(t), v(t))$ is linear in $(a, b)$, and the same Runge-Kutta method solves it. We put the time into the state, so that the program for $\mathbf{y}' = \mathbf{f}(\mathbf{y})$ applies without change.

::: algorithm alg:geo-transport (Parallel transport along a curve)
Input: the symbols, a curve $c(t) = (u(t), v(t))$ with its derivative, the components $(a_0, b_0)$ of a tangent vector in the basis $\mathbf{x}_u$, $\mathbf{x}_v$ at $c(0)$, a time $T$ and a number $n$ of steps.

1. Let $\mathbf{f}(t, 0, a, b) = (1, 0, r_1, r_2)$, where $r_k = -\sum_{i, j} \Gamma^k_{ij}(c(t))\,c_i'(t)\,w_j$ with $w = (a, b)$.
2. Solve $\mathbf{y}' = \mathbf{f}(\mathbf{y})$ from $(0, 0, a_0, b_0)$ by @alg:geo-integrate with the time $T$ and $n$ steps.
3. Return the last two components of $\mathbf{y}_n$.
:::

```go file=examples/G3/geodesic/geodesic.go region=transport
// Transport carries the tangent vector with the components w = (a, b) in the basis x_u, x_v along the curve
// c(t) = (u(t), v(t)), t in [0, T], whose derivative is dc. It solves the linear system
// a' = -Gamma^1_ij x^i' w^j, b' = -Gamma^2_ij x^i' w^j by n Runge-Kutta steps and returns (a, b) at t = T.
func Transport(g Symbols, c, dc func(t float64) [2]float64, w [2]float64, T float64, n int) [2]float64 {
    // The state holds (t, 0, a, b), so that the system has no explicit time.
    f := func(y State) State {
        p, d := c(y[0]), dc(y[0])
        gam := g(p[0], p[1])
        wv := [2]float64{y[2], y[3]}
        var r [2]float64
        for k := 0; k < 2; k++ {
            for i := 0; i < 2; i++ {
                for j := 0; j < 2; j++ {
                    r[k] -= gam[k][i][j] * d[i] * wv[j]
                }
            }
        }
        return State{1, 0, r[0], r[1]}
    }
    ys := Integrate(f, State{0, 0, w[0], w[1]}, T, n)
    return [2]float64{ys[n][2], ys[n][3]}
}
```

The test carries the unit vector $\mathbf{x}_u/\lVert \mathbf{x}_u \rVert$ around circles of latitude of the unit sphere, with $4000$ steps, and compares the result with @eq:geo-latitude-rotation. For $v_0 = 0.3$ the vector comes back as $(-0.282128, -0.959377)$ in the frame of @ex:geo-transport-latitude, with an error of $1.8 \times 10^{-15}$. For $v_0 = \pi/6$ the angle $-2\pi\sin v_0$ is $-\pi$, and the vector comes back as its negative. For $v_0 = 1.2$ the error is $2.2 \times 10^{-13}$.

Chapter 9 transports vectors in another way, in space. Its program follows the field $\mathbf{w}' = -\langle \mathbf{w}, \mathbf{N}' \rangle\,\mathbf{N}$, which is the condition $D\mathbf{w}/dt = \mathbf{0}$ for a field that stays tangent, and it needs no Christoffel symbols. A test compares the two programs. Both carry $\mathbf{x}_u/\lVert \mathbf{x}_u \rVert$ once around the circle of radius $0.5$ about $(0.4, 0.7)$ in the chart of the torus. They turn it by the same angle $0.582128125$, to $3.8 \times 10^{-12}$. The local Gauss-Bonnet theorem of Chapter 9 explains this angle: it is the integral of $K$ over the region inside the curve.

::: check chk:geo-numeric
1. How many evaluations of the symbols does one step of @alg:geo-integrate need? How many does one iteration of @alg:geo-shooting need, with $n$ steps per geodesic?
2. Why is the speed $\sqrt{E u'^2 + 2F u'v' + G v'^2}$ of a computed geodesic a good test of the program?
3. Shooting from $\mathbf{p}$ to $\mathbf{q} = \mathbf{p}$ with the guess $\mathbf{w} = \mathbf{0}$: what does Newton's method return, and what geodesic is it?
:::
