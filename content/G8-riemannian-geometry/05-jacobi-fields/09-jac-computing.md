---
title: Computing conjugate points
---

## Jacobi's equation along a computed geodesic

In a chart the equation of geodesics, the parallel fields $E_1, \dots, E_{n-1}$ and the matrix $A$ of @eq:jac-matrix form one system of first order. We solve it with steps of order $4$, as in @alg:rgeo-flow.

::: algorithm alg:jac-integrate (Jacobi fields in a parallel frame)
Input: a metric $g$, a point $x$, a unit vector $v$, a time $t$ and the number $N$ of steps.

1. Choose vectors $E_1, \dots, E_{n-1}$ at $x$ that form an orthonormal basis of $v^\perp$. Put $A = 0$ and $B = 1$.
2. Compute the tensor $R$ at the present point with @alg:rcur-riemann, and the symmetric matrix $r_{ab} = R(E_b, v, v, E_a)$.
3. Apply the rule of Runge and Kutta to the system
$$ \dot{x}^k = v^k , \quad \dot{v}^k = -\Gamma^k_{ij} v^i v^j , \quad \dot{E}_a^k = -\Gamma^k_{ij} v^i E_a^j , \quad \dot{A} = B , \quad \dot{B} = -rA . $$ {#eq:jac-program}
4. Return $x, v, E_a, A, B$ at the time $t$.
:::

```go file=examples/G8/jacobi/jacobi.go region=integrate

// State is a geodesic at one time: the point X, the velocity V, parallel fields E[a] that form an orthonormal basis
// of the complement of V, and n - 1 fields J_c = sum_a A[a][c] E[a] with the derivatives sum_a B[a][c] E[a].
type State struct {
    X, V    []float64
    E, A, B [][]float64
}

// rate returns the time derivative of s: x' = v, the equations of a parallel field for v and the E[a], A' = B, and
// B' = -R_v A with the matrix R_v = (<R(E_a, v)v, E_b>).
func rate(g Metric, s State) State {
    _, inv, R := curvature.Riemann(g, s.X)
    G := christoffel(g, s.X, inv)
    d := State{X: s.V, V: turn(G, s.V, s.V), A: s.B, B: zero(len(s.A), len(s.A[0]))}
    for a := range s.E {
        d.E = append(d.E, turn(G, s.V, s.E[a]))
        for b := range s.E {
            r := value(R, s.E[a], s.V, s.V, s.E[b])
            for c := range s.B[a] {
                d.B[a][c] -= r * s.A[b][c]
            }
        }
    }
    return d
}

// Integrate follows the state s for the time t, by n steps of order 4.
func Integrate(g Metric, s State, t float64, n int) State {
    h := t / float64(n)
    for range n {
        k1 := rate(g, s)
        k2 := rate(g, s.plus(h/2, k1))
        k3 := rate(g, s.plus(h/2, k2))
        k4 := rate(g, s.plus(h, k3))
        s = s.plus(h/6, k1).plus(h/3, k2).plus(h/3, k3).plus(h/6, k4)
    }
    return s
}
```

The matrix $B$ is $A'$. The identity $B^{\mathsf{T}} A = A^{\mathsf{T}} B$ of @eq:jac-lagrange is a check of a result, since the program does not use it.

::: algorithm alg:jac-conjugate (First conjugate point)
Input: $g$, $x$, $v$ as before, a time $b$ and a number $N$ of steps.

1. Let $h = b/N$, and compute $A(h)$. There $\det A > 0$ if $h$ is small.
2. For $i = 1, 2, \dots$ make one step from $ih$ to $(i+1)h$, until $\det A$ changes its sign.
3. Bisect in this step. For each trial time $m \in [0, h]$ make one step of length $m$ from the state at $ih$. Stop when the interval is shorter than $10^{-12}$.
4. Return the time. If there is no change of sign up to $b$, say so.
:::

```go file=examples/G8/jacobi/jacobi.go region=conjugate

// Conjugate looks for the first t in (0, end] at which det A changes its sign, along the geodesic with the point x
// and the unit velocity v. It takes n steps, and halves the step with the change until its length is below 1e-12.
func Conjugate(g Metric, x, v []float64, end float64, n int) (float64, bool) {
    h := end / float64(n)
    s := Integrate(g, Start(g, x, v), h, 4)
    for i := 1; i < n; i++ {
        next := Integrate(g, s, h, 1)
        if det(next.A)*det(s.A) <= 0 {
            a, b := 0.0, h
            for b-a > 1e-12 {
                m := (a + b) / 2
                if det(Integrate(g, s, m, 1).A)*det(s.A) > 0 {
                    a = m
                } else {
                    b = m
                }
            }
            return float64(i)*h + b, true
        }
        s = next
    }
    return 0, false
}
```

::: pitfall pit:jac-even (Even multiplicity)
By @eq:jac-order the determinant changes its sign at $t_0$ only if the multiplicity is odd. On $S^3$ we have $\det A = \sin^2 t$. The algorithm passes the conjugate point at $\pi$ and reports nothing, although the program finds $|\det A(\pi)| < 10^{-18}$. So "no change of sign" is not a proof that there is no conjugate point. In dimension $2$ the multiplicity is always $1$, and the test is safe if the steps are short.
:::

## Tests

In constant curvature the matrix $A$ agrees with $\mathrm{sn}_k(t) \cdot 1$ up to $t = 2$ with an error below $6 \cdot 10^{-10}$, in dimensions $2$ and $3$. For the spheroid of @ex:jac-spheroid with $c = 2$ the first conjugate point on the equator is found at $6.28318531$, which is $2\pi$. In $\mathbb{C}P^2$ the determinant agrees with $\sin^3 t \cos t$ (@eq:jac-cpn) up to $4 \cdot 10^{-9}$, and the first conjugate point is at $1.570796$. The constants of @lem:jac-wronskian change by less than $10^{-9}$ up to $t = 2$, on a spheroid, on a Berger sphere and on $\mathbb{C}P^2$.

## The conjugate locus of a point of an ellipsoid

The coordinates $\varphi, \theta$ fail at the poles. So for the ellipsoid $\frac{x^2}{a^2} + \frac{y^2}{b^2} + \frac{z^2}{c^2} = 1$ the program follows the geodesic $\gamma = (x, y, z)$ in $\mathbb{R}^3$. The acceleration is the multiple of $m = (\frac{x}{a^2}, \frac{y}{b^2}, \frac{z}{c^2})$ that keeps the curve on the surface:
$$ \gamma'' = -\frac{\frac{x'^2}{a^2} + \frac{y'^2}{b^2} + \frac{z'^2}{c^2}}{|m|^2} \, m , \qquad K = \frac{1}{a^2 b^2 c^2 |m|^4} , \qquad f'' + Kf = 0 . $$ {#eq:jac-ellipsoid}
The ellipsoid is compact, so each geodesic runs for all times (@thm:rgeo-geodesic-flow). Since $K$ has a positive minimum, $f$ has a zero on it (see @exr:jac-hundred). The first zero $\rho(\alpha)$ in the direction $\alpha$ gives the point $c(\alpha)$ of the conjugate locus. By @eq:jac-envelope the cusps are the changes of sign of $\rho'$.

```go file=examples/G8/jacobi/ellipsoid.go region=locus

// Lengths returns the lengths to the first conjugate points of x in n directions with equal angles between them.
func (e Ellipsoid) Lengths(x [3]float64, n int, h float64) []float64 {
    var rho []float64
    for i := range n {
        t, _ := e.First(x, e.Direction(x, 2*math.Pi*float64(i)/float64(n)), h)
        rho = append(rho, t)
    }
    return rho
}

// Cusps counts the cusps of the conjugate locus: the changes of sign of the differences of the lengths.
func Cusps(rho []float64) int {
    n, last, count := len(rho), 0.0, 0
    for i := range 2 * n { // the first round only finds the last difference that is not 0
        if d := rho[(i+1)%n] - rho[i%n]; d != 0 {
            if i >= n && d*last < 0 {
                count++
            }
            last = d
        }
    }
    return count
}
```

For the half axes $1, 1.2, 1.5$ and the point $(0.7821, 0.5127, 0.6804)$ the lengths go from $2.92683$ to $4.69344$, and the program counts four cusps (@fig:jac-conjugate). It also finds four for the half axes $2, 1.5, 1$ and $1, 1.1, 3$ at points that are not umbilic. For the umbilic point $(0.59330, 0, 1.20748)$ all lengths agree with $3.96635990$ up to rounding, and all computed geodesics meet at the opposite point, up to $10^{-9}$. There the conjugate locus is one point, as on a sphere.

::: check chk:jac-computing
1. For which $n$ does @alg:jac-conjugate find the first conjugate point on $S^n$?
2. The first conjugate point in $\mathbb{C}P^n$ has multiplicity $1$. Does $\det A$ change its sign at $\pi$ too?
3. How would you change the algorithm to find focal points of a hypersurface?
:::
