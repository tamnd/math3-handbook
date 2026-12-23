---
title: Computing
---

## Eigenvalues on a sphere of revolution

Let $S$ be a sphere with the metric $W(s)^2 ds^2 + A(s)^2 d\theta^2$, where $A = 0$ exactly at the two poles. We use the variable $t$ with $dt = \frac{W}{A} \, ds$. It runs from $-\infty$ to $\infty$, and the metric is $A^2(dt^2 + d\theta^2)$. For $f = u(t) \cos m\theta$ with $m = 0, 1, 2, \dots$
$$ \Delta f = \frac{1}{A^2} (u'' - m^2 u) \cos m\theta , \qquad -\Delta f = \lambda f \iff u'' = (m^2 - \lambda A^2) u . $$ {#eq:boch-shooting}
Each eigenfunction is a sum of such functions and those with $\sin m\theta$, because its Fourier coefficients in $\theta$ satisfy the same equation. So we need the eigenvalues for each *frequency* $m$. The least one for a given $m$ has an eigenfunction $u_m > 0$, a fact of Sturm's theory. From @eq:boch-shooting we get $(\lambda - \lambda') \int A^2 u_m u_l \, dt = (m^2 - l^2) \int u_m u_l \, dt$ for the least eigenvalues $\lambda$ of $m$ and $\lambda'$ of $l$. So it grows with $m$. For $m = 0$ it is $0$. Hence $\lambda_1$ is the second eigenvalue for $m = 0$ or the first for $m = 1$.

::: algorithm alg:boch-eigenvalue (First eigenvalue by shooting)
Input: the functions $A$ and $W$, a step $h$, a frequency $m$ and an index $j$.

1. Compute $A^2$ at the times $0, \frac{h}{2}, h, \dots$ from a point near the first pole to a point near the second one.
2. For a number $\lambda$ solve @eq:boch-shooting with $u = 1$ and $u' = m$ at the start. This is the solution that is bounded at the pole. Count its zeros. Beyond the last point $A$ is almost $0$. So $u$ is linear there or a sum of $e^{mt}$ and $e^{-mt}$. Add one zero if $(u' + mu)u < 0$.
3. The number of zeros is the number of eigenvalues below $\lambda$. Bisect to find the $j$-th eigenvalue.
:::

```go file=examples/G8/bochner/eigenvalue.go region=below

// Below returns the number of eigenvalues less than lam for the frequency m.
// The slice a2 has A^2 at the times 0, h/2, h, ... and v is the derivative of u.
func Below(a2 []float64, h, m, lam float64) int {
    u, v, zeros := 1.0, m, 0
    for i := 0; i+2 < len(a2); i += 2 {
        q0, q1, q2 := m*m-lam*a2[i], m*m-lam*a2[i+1], m*m-lam*a2[i+2]
        u1, v1 := v, q0*u
        u2, v2 := v+h/2*v1, q1*(u+h/2*u1)
        u3, v3 := v+h/2*v2, q1*(u+h/2*u2)
        u4, v4 := v+h*v3, q2*(u+h*u3)
        old := u
        u += h / 6 * (u1 + 2*u2 + 2*u3 + u4)
        v += h / 6 * (v1 + 2*v2 + 2*v3 + v4)
        if (u < 0) != (old < 0) {
            zeros++
        }
    }
    if (v+m*u)*u < 0 {
        zeros++
    }
    return zeros
}
```

In step 3 we use a second fact of this theory, also without a proof. If $\lambda$ grows, then the zeros of $u$ move to the first pole. When $\lambda$ passes an eigenvalue, one more zero comes in at the second pole.

For the unit sphere with $h = 0.02$ the program gives $\lambda_1 = 2$ up to $10^{-8}$. We take the spheroids with the half axes $1, 1, c$. By @ex:rcur-spheroid $K$ lies between $c^2$ and $c^{-2}$, so $nk = 2\min(c^2, c^{-2})$.

| $c$ | $m = 0$, second | $m = 1$, first | $\lambda_1$ | $nk$ |
| --- | --- | --- | --- | --- |
| $0.5$ | $3.7407$ | $2.5751$ | $2.5751$ | $0.5$ |
| $1$ | $2$ | $2$ | $2$ | $2$ |
| $2$ | $0.7288$ | $1.5336$ | $0.7288$ | $0.5$ |

On the long spheroid the first eigenfunction depends only on the height. On the flat one there are two independent ones, with $m = 1$ (@fig:boch-eigenvalue). Among the three only the sphere reaches the bound, as @thm:boch-obata says.

::: figure fig:boch-eigenvalue {fig=g8-boch-eigenvalue width=1.0}
First eigenfunctions on the spheroids with $c = 0.5$, $1$ and $2$, with level lines at $0$ (thick) and at multiples of $\frac14$ of the maximum. The function is positive on the blue part. The numbers are $\lambda_1$.
:::

## A harmonic form on a torus

Now let a metric with the entries $E, F, G$ be given on $\mathbb{R}^2/\mathbb{Z}^2$. We copy @prop:boch-shortest on a grid.

::: algorithm alg:boch-harmonic (The harmonic form of a class)
Input: the metric, numbers $a, b$, and a grid of $N \times N$ points.

1. A $1$-form is a number for each edge, its integral over the edge. A function has a value at each node, and $df$ is the difference at the two ends. The form $\omega_0 = a \, dx + b \, dy$ is closed: the sum around each square is $0$.
2. Let $\|\omega\|^2$ be the sum over the nodes of $\sqrt{EG - F^2} \, |\omega|^2 / N^2$, where $|\omega|^2$ is the mean over the four pairs of edges at the node. The components of $\omega$ are the numbers of the edges times $N$. Let $\delta$ be the adjoint of $d$ on the grid.
3. Solve $\delta \, df = -\delta\omega_0$ by the method of conjugate gradients, until the error of the equation is below a given tolerance. Return $\omega_0 + df$.
:::

```go file=examples/G8/bochner/harmonic.go region=harmonic

// Harmonic returns the harmonic form w + df in the class of the closed form w,
// and the number of steps. It solves delta(df) = -delta(w) by the method of
// conjugate gradients.
func (t Torus) Harmonic(w Form, tol float64) (Form, int) {
    f := make([]float64, len(w.P))
    r := t.Delta(w)
    for i := range r {
        r[i] = -r[i]
    }
    d, rr, steps := append([]float64{}, r...), dot(r, r), 0
    for ; math.Sqrt(rr) > tol; steps++ {
        q := t.Delta(t.D(d))
        a := rr / dot(d, q)
        for i := range f {
            f[i] += a * d[i]
            r[i] -= a * q[i]
        }
        old := rr
        rr = dot(r, r)
        for i := range d {
            d[i] = r[i] + rr/old*d[i]
        }
    }
    return t.Plus(w, 1, t.D(f)), steps
}
```

The sum around each square stays $0$ for every $f$. The result is the shortest form of its class on the grid, up to rounding. That it is near the harmonic form of the smooth metric we test but do not prove.

As a test take the torus with the bump of @ex:hori-bump and the class of $dx$ (@fig:boch-torus-form). There $\|dx\|^2 = 1.06471$. The harmonic form $\eta$ has $\|\eta\|^2 = 1.00117$ for $N = 32$ and $1.00030$ for $N = 64$. The exact value is $1$. To see this let $\eta'$ be the harmonic form in the class of $dy$. The reflection $x \mapsto -x$ and the exchange of $x$ and $y$ are isometries, so $(\eta, \eta') = 0$ and $\|\eta\| = \|\eta'\|$. The form $\star\eta$ is harmonic (@exr:boch-star), orthogonal to $\eta$, and as long as $\eta$. So $\star\eta = \pm\eta'$, and $\|\eta\|^2 = \int \eta \wedge \star\eta = \pm\int \eta \wedge \eta' = \pm\int dx \wedge dy = 1$.

::: figure fig:boch-torus-form {fig=g8-boch-torus-form width=0.9}
(a) The torus with a bump as a graph over the unit square. (b) Level lines of $x$ (dashed) and of $x + f$, where $\eta = dx + df$ is the harmonic form in the class of $dx$. We have $\eta(v) = 0$ for each tangent vector $v$ of a line. They go around the bump.
:::

In dimension $2$ the star of a $1$-form is a rotation by $90°$. It does not change if we multiply the metric by $e^{2v}$. So the harmonic $1$-forms depend only on angles. In other dimensions this is false.

::: check chk:boch-computing
1. On the unit sphere $A = 1/\cosh t$. Check that $u = 1/\cosh t$ solves @eq:boch-shooting for $m = 1$ and $\lambda = 2$.
2. Which function $u$ belongs to $m = 0$ and $\lambda = 2$?
3. In @alg:boch-harmonic, for which forms $\omega_0$ is the result $0$?
:::
