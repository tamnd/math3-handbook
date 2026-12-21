---
title: Plateau's problem
---

A wire frame dipped in soap solution comes out with a film on it, and the film is a minimal surface. This section states the theorem of Douglas and Radó that every closed curve bounds such a surface, studies the film between two rings, states Bernstein's theorem, and computes minimal graphs by relaxation.

## Soap films

The surface tension of a soap film is a force per unit length in the film, the same in all directions. The energy of the film is this tension times its area. In equilibrium the area is critical for all small deformations that keep the frame fixed, so the film is minimal by @cor:msf-critical. The pressure is the same on both sides of an open film. A soap bubble has a higher pressure inside, and it has a constant mean curvature that is not $0$.

Plateau made many such experiments and published them in 1873 [@plateau1873]. The question that carries his name is older; Lagrange had asked it for graphs.

::: definition def:msf-plateau-problem (Plateau's problem)
**Plateau's problem** asks, for a given simple closed curve $\Gamma$ in $\mathbb{R}^3$, for a minimal surface of the type of a disc with the boundary $\Gamma$.
:::

::: lean def:msf-plateau-problem
:::

For a curve in a plane the answer is the plane region inside it. For a space curve no formula is known in general. Douglas and Radó solved the problem in 1930 and 1931 in the following form [@douglas1931; @rado1930].

::: theorem thm:msf-douglas-rado (Douglas and Radó)
Let $\Gamma$ be a simple closed curve in $\mathbb{R}^3$ of finite length. There is a continuous map $\mathbf{x}$ of the closed unit disc into $\mathbb{R}^3$ that maps the unit circle one to one onto $\Gamma$. Its coordinates are harmonic in the open disc, and $E = G$ and $F = 0$ there. Among all such maps of the disc with the boundary $\Gamma$, it has the least area.
:::

The map can fail to be regular at isolated points of the open disc, where $E = G = 0$. By @eq:msf-laplace it is a minimal surface away from these points. Later work showed that a solution of least area has no such points inside the disc. The proof of Douglas minimizes the energy $\frac12 \iint (\lVert \mathbf{x}_u \rVert^2 + \lVert \mathbf{x}_v \rVert^2) \, du \, dv$ in place of the area, and @exr:msf-douglas-source explains why.

## Two rings

Let two circles of radius $1$ lie in the planes $z = -c$ and $z = c$ with the $z$-axis as their common axis. The surface of revolution of a catenary $r = a\cosh(z/a)$ contains both circles when $a\cosh(c/a) = 1$. With $t = c/a$ this is
$$ \frac{t}{\cosh t} = c . $$ {#eq:msf-rings}
The function $t/\cosh t$ increases from $0$ to its largest value at the root $t^* \approx 1.1997$ of $t\tanh t = 1$, and then decreases to $0$. Its largest value is $c^* = t^*/\cosh t^* \approx 0.6627$. So for $c < c^*$ there are two catenoids through the rings, for $c = c^*$ one, and for $c > c^*$ none (@exr:msf-critical-distance). By @thm:msf-catenoid there is then no minimal surface of revolution that joins the rings.

::: algorithm alg:msf-catenoid (The catenoids through two rings)
Input: the half distance $c > 0$ of two rings of radius $1$.

1. Find the root $t^*$ of $t\tanh t = 1$ in $[0.5, 2]$ by bisection, and put $c^* = t^*/\cosh t^*$.
2. If $c > c^*$, report that no catenoid joins the rings.
3. Otherwise find the roots $t_1 \le t^* \le t_2$ of @eq:msf-rings by bisection in $[0, t^*]$ and in $[t^*, 50]$, and return $a_1 = c/t_1$ and $a_2 = c/t_2$.
:::

::: lean alg:msf-catenoid
:::

```go file=examples/G3/minimal/minimal.go region=catenoid
// Critical returns the root t* of t tanh t = 1 and the largest half distance c* = t*/cosh t* of two rings of
// radius 1 that a catenoid can join, by bisection.
func Critical() (t, c float64) {
    lo, hi := 0.5, 2.0
    for k := 0; k < 100; k++ {
        m := (lo + hi) / 2
        if m*math.Tanh(m) < 1 {
            lo = m
        } else {
            hi = m
        }
    }
    t = (lo + hi) / 2
    return t, t / math.Cosh(t)
}

// Catenoids returns the parameters a1 > a2 of the two catenoids r = a cosh(z/a) through the rings r = 1 at
// z = -c and z = c. It solves t/cosh t = c for t = c/a on each side of t*, by bisection. The result ok is
// false when c > c*, and then no catenoid joins the rings.
func Catenoids(c float64) (a1, a2 float64, ok bool) {
    ts, cs := Critical()
    if c <= 0 || c > cs {
        return 0, 0, false
    }
    root := func(lo, hi float64, up bool) float64 {
        for k := 0; k < 200; k++ {
            m := (lo + hi) / 2
            if (m/math.Cosh(m) < c) == up {
                lo = m
            } else {
                hi = m
            }
        }
        return (lo + hi) / 2
    }
    t1 := root(0, ts, true)
    t2 := root(ts, 50, false)
    return c / t1, c / t2, true
}

// CatenoidArea returns the area pi a (2c + a sinh(2c/a)) of the catenoid r = a cosh(z/a) for -c <= z <= c.
func CatenoidArea(a, c float64) float64 {
    return math.Pi * a * (2*c + a*math.Sinh(2*c/a))
}
```

The tests find $t^* = 1.199679$ and $c^* = 0.662743$. For $c = 0.5$ they find $a_1 = 0.848338$ and $a_2 = 0.235095$, and central differences give $\lvert H \rvert < 10^{-5}$ on both catenoids. The area of the piece between the rings is $\pi a(2c + a\sinh(2c/a))$, since $\sqrt{EG - F^2} = a\cosh^2(z/a)$ in the chart @eq:msf-revolution. For $c = 0.5$ the wide catenoid has the area $5.9918$ and the narrow one $6.8457$.

Both catenoids are minimal, but only the wide one can be a soap film. The film can also be two flat discs, one in each ring, with the area $2\pi$. The three areas are in @fig:msf-catenoid-break. For $c$ below $c_G \approx 0.5277$ the wide catenoid has less area than the discs. Between $c_G$ and $c^*$ it is critical and stable, but the two discs have less area. As the rings move apart past $c^*$, the film becomes thin at its waist and breaks, and two discs remain.

::: figure fig:msf-catenoid-break {fig=g3-msf-catenoid-break width=0.7}
The areas of the wide catenoid, of the narrow catenoid and of the two discs, against the half distance $c$ of the rings. The wide catenoid has the least area for $c < c_G \approx 0.5277$. The two catenoids meet at $c^* \approx 0.6627$, and beyond it only the discs remain.
:::

## Bernstein's theorem

Harmonic functions on the whole plane can grow in many ways, as $x^2 - y^2$ or $e^x\cos y$ do. Solutions of the minimal surface equation on the whole plane cannot.

::: theorem thm:msf-bernstein (Bernstein's theorem)
Let $h$ be a smooth function on all of $\mathbb{R}^2$ whose graph is minimal. Then $h$ is affine, and the graph is a plane.
:::

Bernstein proved this in 1915 [@bernstein1915]. **Bernstein's theorem** needs the whole plane. Scherk's surface is a minimal graph over $(-\pi/2, \pi/2)^2$ that is not a plane. The same question in higher dimensions asks whether a minimal graph over all of $\mathbb{R}^n$ is a hyperplane. The answer is yes for $n \le 7$, and Bombieri, De Giorgi and Giusti showed in 1969 that it is no for $n \ge 8$ [@bombieri1969].

For complete minimal surfaces that are embedded and have finite total curvature, the plane and the catenoid were the only examples known for two centuries. Costa found in 1984 a new one of genus one with three ends [@costa1984], and Hoffman and Meeks proved that it has no self-intersections [@hoffman1985]. Since then many such surfaces have been found, and @exr:msf-costa-source computes the total curvature of Costa's surface.

## Minimal graphs by relaxation

For a frame that is a graph over the boundary of a square, we can look for the film as a graph $z = h(x, y)$ that solves @eq:msf-minimal-equation with the given boundary values. On a grid of step $d$ the central differences replace $h_x$, $h_y$, $h_{xx}$, $h_{yy}$ and $h_{xy}$. Solve the resulting equation at the grid point $(i, j)$ for $h_{ij}$, with the other values fixed. With $p$, $q$ and $d^2 h_{xy}$ from the neighbours, $A = 1 + q^2$ and $C = 1 + p^2$, this gives
$$ h_{ij} = \frac{A(h_{i+1,j} + h_{i-1,j}) + C(h_{i,j+1} + h_{i,j-1}) - 2pq \, d^2 h_{xy}}{2(A + C)} . $$ {#eq:msf-relax}
For $p = q = 0$ this is the average of the four neighbours, the five point formula of @prop:hder-five-point for the Laplacian.

::: algorithm alg:msf-relax (A minimal graph by relaxation)
Input: the values of $h$ on the boundary of a grid of $(n + 1) \times (n + 1)$ points of step $d$, a first guess inside, and the number of sweeps.

1. In each sweep, visit the inner points in order, and replace $h_{ij}$ by the right side of @eq:msf-relax with the current values of the neighbours.
2. Record the largest change of a value in the sweep.
3. Return the grid and the list of the changes.
:::

::: lean alg:msf-relax
:::

```go file=examples/G3/minimal/minimal.go region=relax
// Relax solves the minimal surface equation (1 + h_y^2) h_xx - 2 h_x h_y h_xy + (1 + h_x^2) h_yy = 0 on the
// grid of (n+1) x (n+1) points (x0 + i d, y0 + j d) of a square of side n d. The grid h holds the boundary
// values on its edges and a first guess inside. Each sweep visits the inner points in order and sets h[i][j]
// to the value that solves the equation of central differences at that point, with h_x, h_y and h_xy taken
// from the neighbours. Relax runs the given number of sweeps and returns, after each sweep, the largest
// change of a value in that sweep.
func Relax(h [][]float64, d float64, sweeps int) []float64 {
    n := len(h) - 1
    changes := make([]float64, 0, sweeps)
    for s := 0; s < sweeps; s++ {
        worst := 0.0
        for i := 1; i < n; i++ {
            for j := 1; j < n; j++ {
                p := (h[i+1][j] - h[i-1][j]) / (2 * d)
                q := (h[i][j+1] - h[i][j-1]) / (2 * d)
                pq := (h[i+1][j+1] - h[i+1][j-1] - h[i-1][j+1] + h[i-1][j-1]) / 4
                a, c := 1+q*q, 1+p*p
                next := (a*(h[i+1][j]+h[i-1][j]) + c*(h[i][j+1]+h[i][j-1]) - 2*p*q*pq) / (2 * (a + c))
                worst = math.Max(worst, math.Abs(next-h[i][j]))
                h[i][j] = next
            }
        }
        changes = append(changes, worst)
    }
    return changes
}
```

The tests take the boundary values of Scherk's surface on the square $[-1.2, 1.2]^2$ and start from $0$ inside. With $n = 16$ the largest error against @eq:msf-scherk is $1.20 \cdot 10^{-3}$, and with $n = 32$ it is $3.03 \cdot 10^{-4}$. The ratio $3.94$ shows an error of order $d^2$. The number of sweeps grows with $n$: the largest change falls below $10^{-10}$ after $647$ sweeps for $n = 16$ and after $1968$ sweeps for $n = 32$. The plot in @fig:msf-relaxation shows how the error falls.

::: figure fig:msf-relaxation {fig=g3-msf-relaxation width=0.7}
The largest error against Scherk's surface (solid) and the largest change in a sweep (dashed) against the number of sweeps, for $n = 8$, $16$ and $32$ on the square $[-1.2, 1.2]^2$. The error stops at the error of the differences, of order $d^2$, while the change keeps falling.
:::

::: check chk:msf-plateau
1. What does Plateau's problem give for a circle in a plane? For two circles in parallel planes, is the answer of the type of a disc?
2. For $c = 0.6$, which has the smaller area: the wide catenoid or the two discs?
3. Why does @eq:msf-relax reduce to the average of the four neighbours when $h$ is constant near the point?
:::
