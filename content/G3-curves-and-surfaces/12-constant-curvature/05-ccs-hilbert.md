---
title: Hilbert's theorem
---

The surfaces with $K = -1$ of @sec:ccs-revolution all have edges. Hilbert proved in 1901 that this is always so [@hilbert1901]: the hyperbolic plane, which has no edge, is not a surface in space. This is **Hilbert's theorem**. This section defines complete surfaces. It shows that the asymptotic curves of a surface with $K = -1$ form a net of rhombi whose angle solves the sine-Gordon equation. Then it proves the theorem from a bound on the areas of the rhombi. Two facts about complete surfaces are stated without proof.

## Complete surfaces

::: definition def:ccs-complete (Complete surface)
A connected regular surface $S$, or a connected abstract surface, is a **complete surface** when each geodesic $\gamma \colon (a, b) \to S$ with unit speed is the restriction of a geodesic defined on all of $\mathbb{R}$.
:::

::: lean def:ccs-complete
:::

The plane, the sphere and the cylinder are complete, and so is the hyperbolic plane, by @thm:ccs-hyperbolic-geodesics. The plane without the origin is not complete: the geodesic $t \mapsto (t, 0)$, $t < 0$, cannot be continued past $t = 0$. The pseudosphere is not complete, since a meridian reaches the edge after a finite length. The [intrinsic distance]{.idx} $d(p, q)$ of two points of a connected surface is the infimum of the lengths of the piecewise regular curves on $S$ from $p$ to $q$. It makes $S$ a metric space.

::: theorem thm:ccs-hopf-rinow (Hopf and Rinow)
For a connected regular or abstract surface $S$ the following are equivalent.

1. $S$ is complete.
2. $S$ with the intrinsic distance is a complete metric space.
3. For some point $p$, $\exp_p$ is defined on all of $T_pS$.
4. Each closed and bounded set of $(S, d)$ is compact.

When they hold, any two points $p$ and $q$ of $S$ are joined by a geodesic of length $d(p, q)$.
:::

We do not prove the theorem [@docarmo2016, Section 5-3]. It gives a large class of examples. A regular surface $S$ that is a closed subset of $\mathbb{R}^3$ is complete. Indeed, $\lVert p - q \rVert \le d(p, q)$, so a Cauchy sequence for $d$ is a Cauchy sequence in $\mathbb{R}^3$. It converges to a point of $S$, since $S$ is closed, and near this point $d$ and the distance of $\mathbb{R}^3$ give the same convergent sequences. So each compact surface, each graph over the whole plane and each level set of a regular value is complete.

The second fact concerns the exponential map when $K \le 0$. On the sphere, $\exp_p$ maps the circle of radius $\pi$ in $T_pS$ to the antipode of $p$, so it is not a local diffeomorphism there. When $K \le 0$ the geodesics from $p$ never focus in this way.

::: theorem thm:ccs-hadamard (Exponential map for $K \le 0$)
Let $S$ be a complete surface with $K \le 0$, and let $p \in S$. Then $\exp_p \colon T_pS \to S$ is a local diffeomorphism at each point of $T_pS$.
:::

We do not prove this either [@docarmo2016, Section 5-6]. The proof shows that $\sqrt{G}$ in polar coordinates never vanishes for $\rho > 0$, by @eq:ccs-jacobi and $K \le 0$. Hadamard proved more: $\exp_p$ is a covering map, and a diffeomorphism when $S$ is simply connected.

## The asymptotic net

At a point with $K < 0$ there are two asymptotic directions (@def:gmap-asymptotic), and by @lem:ccs-special-charts there is a chart whose coordinate curves are asymptotic curves. On a surface with $K = -1$ this chart has a property that a woven cloth also has.

::: definition def:ccs-chebyshev-net (Chebyshev net)
The coordinate curves of a chart $\mathbf{x}$ form a **Chebyshev net** when $E_v = 0$ and $G_u = 0$.
:::

::: lean def:ccs-chebyshev-net
:::

The length of the coordinate curve from $\mathbf{x}(u_1, v)$ to $\mathbf{x}(u_2, v)$ is $\int_{u_1}^{u_2} \sqrt{E}\,du$, and in a Chebyshev net it does not depend on $v$. So opposite sides of each coordinate quadrilateral have the same length, as in a fishing net or a cloth of threads that do not stretch. The new parameters $\bar u = \int \sqrt{E}\,du$ and $\bar v = \int \sqrt{G}\,dv$ measure arc length on the coordinate curves. In them
$$ E = G = 1 , \qquad F = \cos\theta , \qquad EG - F^2 = \sin^2\theta , $$ {#eq:ccs-chebyshev-metric}
where $0 < \theta < \pi$ is the angle between the coordinate curves. The cloth on a curved surface keeps the lengths of its threads and changes the angles between them. Chebyshev studied such nets in 1878 for the cutting of clothes [@chebyshev1878].

::: theorem thm:ccs-chebyshev (The asymptotic curves form a Chebyshev net)
Let $S$ have $K = -1$. Then near each point of $S$ there is a chart with the coefficients @eq:ccs-chebyshev-metric, whose coordinate curves are asymptotic curves, with $e = g = 0$ and $f = \sin\theta$ for one of the two unit normals.
:::

::: proof
Take a chart with $e = g = 0$ as in @lem:ccs-special-charts, and let $D = EG - F^2$. Then $-1 = K = -f^2/D$, so $f^2 = D$. The sign of $f$ does not change on a connected chart, and we choose the normal with $f = \sqrt{D}$.

First, $(\log\sqrt{D})_u = \Gamma^1_{11} + \Gamma^2_{12}$ and $(\log\sqrt{D})_v = \Gamma^1_{12} + \Gamma^2_{22}$. Let $\mathbf{n} = \mathbf{x}_u \times \mathbf{x}_v$, so $\lVert \mathbf{n} \rVert^2 = D$. In $\mathbf{n}_u = \mathbf{x}_{uu} \times \mathbf{x}_v + \mathbf{x}_u \times \mathbf{x}_{uv}$, write $\mathbf{x}_{uu} = \Gamma^1_{11}\mathbf{x}_u + \Gamma^2_{11}\mathbf{x}_v + e\mathbf{N}$ and $\mathbf{x}_{uv} = \Gamma^1_{12}\mathbf{x}_u + \Gamma^2_{12}\mathbf{x}_v + f\mathbf{N}$. The terms with $\mathbf{N}$ are tangent to $S$, so they are orthogonal to $\mathbf{n}$, and $\mathbf{n}_u \cdot \mathbf{n} = (\Gamma^1_{11} + \Gamma^2_{12})D$. So $D_u = 2(\Gamma^1_{11} + \Gamma^2_{12})D$, and the derivative in $v$ is the same.

The Codazzi-Mainardi equations (@thm:egr-codazzi) are
$$ e_v - f_u = e\Gamma^1_{12} + f(\Gamma^2_{12} - \Gamma^1_{11}) - g\Gamma^2_{11} , \qquad f_v - g_u = e\Gamma^1_{22} + f(\Gamma^2_{22} - \Gamma^1_{12}) - g\Gamma^2_{12} . $$
With $e = g = 0$ and $f = \sqrt{D} > 0$ they become
$$ -\frac{f_u}{f} = \Gamma^2_{12} - \Gamma^1_{11} , \qquad \frac{f_v}{f} = \Gamma^2_{22} - \Gamma^1_{12} . $$
By the first step, $f_u/f = \Gamma^1_{11} + \Gamma^2_{12}$ and $f_v/f = \Gamma^1_{12} + \Gamma^2_{22}$. Add the first pair and subtract the second pair. This gives $\Gamma^2_{12} = 0$ and $\Gamma^1_{12} = 0$. So $\mathbf{x}_{uv} = f\mathbf{N}$ is normal to $S$, and $E_v = 2\mathbf{x}_u \cdot \mathbf{x}_{uv} = 0$ and $G_u = 2\mathbf{x}_v \cdot \mathbf{x}_{uv} = 0$. The new parameters $\bar u$ and $\bar v$ give @eq:ccs-chebyshev-metric. They change $\mathbf{x}_u$ and $\mathbf{x}_v$ by positive factors, so the coordinate curves stay asymptotic, $e = g = 0$, and $f^2 = D = \sin^2\theta$ with $f > 0$.
:::

## The sine-Gordon equation

::: theorem thm:ccs-sine-gordon (The sine-Gordon equation)
In a chart with the coefficients @eq:ccs-chebyshev-metric,
$$ K = -\frac{\theta_{uv}}{\sin\theta} . $$
So the angle $\theta$ of the chart of @thm:ccs-chebyshev solves the **sine-Gordon equation**
$$ \theta_{uv} = \sin\theta . $$ {#eq:ccs-sine-gordon}
:::

::: proof
We use Brioschi's formula (@thm:egr-brioschi). Since $E$ and $G$ are constant, all their derivatives vanish. Let $c = \cos\theta$ and $s = \sin\theta$. Then $F_u = -s\,\theta_u$, $F_v = -s\,\theta_v$ and $F_{uv} = -c\,\theta_u\theta_v - s\,\theta_{uv}$. The second determinant of the formula has the first row $(0, E_v/2, G_u/2) = (0, 0, 0)$, so it is $0$. The first one is
$$ \begin{vmatrix} F_{uv} & 0 & F_u \\ F_v & 1 & c \\ 0 & c & 1 \end{vmatrix} = F_{uv}(1 - c^2) + F_u\,c\,F_v = -s^3\theta_{uv} - c\,s^2\theta_u\theta_v + c\,s^2\theta_u\theta_v = -s^3\theta_{uv} . $$
Divide by $(EG - F^2)^2 = s^4$.
:::

::: lean thm:ccs-sine-gordon
:::

In the variables $x = u + v$ and $t = u - v$ the equation becomes $\theta_{xx} - \theta_{tt} = \sin\theta$. With $\theta$ in place of $\sin\theta$ it would be the Klein-Gordon equation of physics, and the name is a joke on this. The equation describes, for example, a row of pendulums on a twisted wire.

The converse holds too. Let $\theta$ solve @eq:ccs-sine-gordon with $0 < \theta < \pi$ on a simply connected open set. Take @eq:ccs-chebyshev-metric with $e = g = 0$ and $f = \sin\theta$. The Gauss equation holds, since both sides are $-1$, and the Codazzi-Mainardi equations hold by the computation in the proof of @thm:ccs-chebyshev, read backwards. Bonnet's theorem (@thm:egr-bonnet) then gives a surface with these coefficients, and its curvature is $-1$. So the surfaces with $K = -1$ and the solutions of the sine-Gordon equation with $0 < \theta < \pi$ correspond to each other, up to rigid motions.

::: example ex:ccs-kink (The kink and the pseudosphere)
Let $w = u + v$ and $\theta = 4\arctan e^w$. With $t = \tan(\theta/4) = e^w$, the half-angle formulas give $\sin(\theta/2) = 2t/(1 + t^2) = \operatorname{sech} w$ and $\cos(\theta/2) = (1 - t^2)/(1 + t^2) = -\tanh w$. So
$$ \sin\theta = 2\sin\frac{\theta}{2}\cos\frac{\theta}{2} = -2\operatorname{sech} w\tanh w = \frac{d}{dw}\big( 2\operatorname{sech} w \big) = \frac{d^2\theta}{dw^2} = \theta_{uv} . $$
So $\theta$ solves @eq:ccs-sine-gordon, and $0 < \theta < \pi$ on the half-plane $w < 0$. On the line $w = 0$ it reaches $\pi$. The surface of this solution is the pseudosphere, and the line $w = 0$ goes to its edge (@exr:ccs-pseudosphere-net).
:::

@fig:ccs-chebyshev shows the asymptotic curves of the pseudosphere.

::: figure fig:ccs-chebyshev {fig=g3-ccs-chebyshev width=1.0}
Left: the two families of asymptotic curves on the pseudosphere, with one quadrilateral of the net shaded. Right: the same net in the half-plane picture of @ex:ccs-pseudosphere-map, where the curves are $u = c \pm \operatorname{arcosh} v$. Opposite sides of each quadrilateral have the same length.
:::

## The area of a quadrilateral

::: proposition prop:ccs-net-area (Quadrilaterals of the net) {lean="none: Lean shows only that the area element is the sine of the angle and that the four angles give a sum less than 2 pi, not the area formula of the quadrilateral"}
Let $\mathbf{x}$ be a chart as in @thm:ccs-chebyshev, and let $R = [u_1, u_2] \times [v_1, v_2]$ lie in its domain. Then the area of $\mathbf{x}(R)$ is
$$ A = \theta(u_2, v_2) - \theta(u_1, v_2) - \theta(u_2, v_1) + \theta(u_1, v_1) , $$
and $A < 2\pi$.
:::

::: proof
The area element is $\sqrt{EG - F^2} = \sin\theta = \theta_{uv}$, by @eq:ccs-sine-gordon. So
$$ A = \int_{v_1}^{v_2} \int_{u_1}^{u_2} \theta_{uv}\,du\,dv = \int_{v_1}^{v_2} \big( \theta_v(u_2, v) - \theta_v(u_1, v) \big)\,dv , $$
which is the given sum. Each value of $\theta$ lies in $(0, \pi)$, so $\theta(u_2, v_2) + \theta(u_1, v_1) < 2\pi$ and $\theta(u_1, v_2) + \theta(u_2, v_1) > 0$. So $A < 2\pi$.
:::

The bound does not depend on the size of $R$. A large square of the net has an area less than $2\pi$, while a disc of radius $r$ in the hyperbolic plane has the area $2\pi(\cosh r - 1)$, by @eq:ccs-polar-metric. @fig:ccs-net-area compares the two. Hilbert's proof turns this into a contradiction.

::: figure fig:ccs-net-area {fig=g3-ccs-net-area width=0.8}
The area of the square $[-L, 0]^2$ of the net of the kink, $\pi - 8\arctan e^{-L} + 4\arctan e^{-2L}$, stays below $\pi$ and below the bound $2\pi$ of @prop:ccs-net-area. The area $2\pi(\cosh r - 1)$ of a hyperbolic disc of radius $r$ passes $2\pi$ at $r = \operatorname{arcosh} 2 \approx 1.32$.
:::

## The theorem

The proof needs one more fact, which we state. It says that the asymptotic curves of a complete plane with $K = -1$ in space form one global chart.

::: lemma lem:ccs-global-net (The global asymptotic net)
Let $S'$ be the plane $\mathbb{R}^2$ with a complete metric of curvature $-1$, and let $\boldsymbol{\psi} \colon S' \to \mathbb{R}^3$ be smooth and a local isometry onto its image near each point. Then there is a diffeomorphism $\mathbf{x} \colon \mathbb{R}^2 \to S'$ such that $\boldsymbol{\psi} \circ \mathbf{x}$ has the coefficients @eq:ccs-chebyshev-metric and $e = g = 0$.
:::

The idea of the proof is to start at a point, run along an asymptotic curve for the length $u$, and then along the other asymptotic curve for the length $v$. The Chebyshev property and the completeness make this a well defined local diffeomorphism of $\mathbb{R}^2$, and a covering argument shows that it is one to one [@docarmo2016, Section 5-11].

::: theorem thm:ccs-hilbert (Hilbert)
There is no complete regular surface in $\mathbb{R}^3$ with constant curvature $K = -1$.
:::

::: proof
Suppose that $S$ is such a surface, and let $p \in S$.

*Step 1.* By @thm:ccs-hadamard, $\exp_p \colon T_pS \to S$ is a local diffeomorphism. Give the plane $T_pS$ the first fundamental form $\langle \mathbf{a}, \mathbf{b} \rangle_q = \langle d(\exp_p)_q\mathbf{a}, d(\exp_p)_q\mathbf{b} \rangle$, and call this abstract surface $S'$. Then $\exp_p$ is a local isometry of $S'$ into $S$, so $S'$ has $K = -1$ by the Theorema Egregium. The lines $t \mapsto t\mathbf{w}$ through $\mathbf{0}$ map to geodesics of $S$, so they are geodesics of $S'$, defined for all $t$. By @thm:ccs-hopf-rinow, part 3, $S'$ is complete.

*Step 2.* The exponential map of $S'$ at $\mathbf{0}$ is the identity of the plane, so polar coordinates on $T_pS$ are geodesic polar coordinates of $S'$ for all $\rho > 0$. By @eq:ccs-polar-metric, $\sqrt{G} = \sinh\rho$, and the disc $\rho < r$ has the area
$$ \int_0^{2\pi} \int_0^r \sinh\rho\,d\rho\,d\theta = 2\pi(\cosh r - 1) . $$
This is more than $2\pi$ for $r > \operatorname{arcosh} 2$.

*Step 3.* The map $\boldsymbol{\psi} = \exp_p \colon S' \to S \subseteq \mathbb{R}^3$ satisfies the hypotheses of @lem:ccs-global-net. So there is a diffeomorphism $\mathbf{x} \colon \mathbb{R}^2 \to S'$ whose angle $\theta$ satisfies @eq:ccs-sine-gordon with $0 < \theta < \pi$ on all of $\mathbb{R}^2$.

*Step 4.* Let $r > \operatorname{arcosh} 2$. The closed disc $\rho \le r$ is compact, so its preimage under $\mathbf{x}$ is compact and lies in a square $R = [-n, n]^2$. Then the area of $\mathbf{x}(R)$ is more than $2\pi$, against @prop:ccs-net-area.
:::

The proof uses $S$ only through the map $\boldsymbol{\psi}$ of Step 3. So no map of the whole hyperbolic plane into $\mathbb{R}^3$ keeps the first fundamental form, if the map is smooth enough to have a curvature. Each surface with $K = -1$ in space is incomplete, and the pseudosphere and the surfaces of @fig:ccs-sine-gordon show where it fails. The angle of the net reaches $0$ or $\pi$ on a curve, and there the surface has an edge.

## Surfaces by computer

By the converse of @thm:ccs-sine-gordon, a solution of @eq:ccs-sine-gordon gives a surface with $K = -1$. The equation fixes $\theta$ on a rectangle from its values on two sides, $\theta(u, v_0)$ and $\theta(u_0, v)$, which is a Goursat problem. A grid with the step $h$ closes each cell from three of its corners.

::: algorithm alg:ccs-goursat (The sine-Gordon equation on a grid)
Input: the values $a_i = \theta(u_0 + ih, v_0)$ and $b_j = \theta(u_0, v_0 + jh)$ for $0 \le i, j \le n$, with $a_0 = b_0$.

1. Put $\theta_{i0} = a_i$ and $\theta_{0j} = b_j$.
2. For $i$ and $j$ from $0$ to $n - 1$, find $\theta_{i+1, j+1}$ from $\theta_{i+1, j+1} = \theta_{i+1, j} + \theta_{i, j+1} - \theta_{ij} + h^2\sin m$, where $m$ is the mean of the four corners. Solve this by three steps of fixed-point iteration.
3. Return the grid $\theta_{ij}$.
:::

::: lean alg:ccs-goursat
:::

The left side minus the right side, divided by $h^2$, is a difference quotient of $\theta_{uv} - \sin\theta$ at the centre of the cell, so the error of the scheme is of order $h^2$.

```go file=examples/G3/sinegordon/sinegordon.go region=goursat
// Goursat solves theta_uv = sin theta on the grid of (n+1) x (n+1) points (u0 + i h, v0 + j h), from the
// values a[i] = theta(u0 + i h, v0) and b[j] = theta(u0, v0 + j h), with a[0] = b[0]. Each cell is closed by
// t = theta(i+1, j) + theta(i, j+1) - theta(i, j) + h^2 sin m, where m is the mean of the four corners of the
// cell; three fixed-point steps solve this for the new corner t. The error is of order h^2.
func Goursat(a, b []float64, h float64) [][]float64 {
    n := len(a) - 1
    th := make([][]float64, n+1)
    for i := range th {
        th[i] = make([]float64, n+1)
        th[i][0] = a[i]
    }
    for j := 0; j <= n; j++ {
        th[0][j] = b[j]
    }
    for i := 0; i < n; i++ {
        for j := 0; j < n; j++ {
            base := th[i+1][j] + th[i][j+1] - th[i][j]
            t := base
            for k := 0; k < 3; k++ {
                m := (th[i][j] + th[i+1][j] + th[i][j+1] + t) / 4
                t = base + h*h*math.Sin(m)
            }
            th[i+1][j+1] = t
        }
    }
    return th
}
```

The surface comes from the frame $\mathbf{x}_u$, $\mathbf{x}_v$, $\mathbf{N}$ along the grid. With @eq:ccs-chebyshev-metric, $e = g = 0$ and $f = \sin\theta$, the Christoffel symbols are $\Gamma^1_{11} = \theta_u\cot\theta$, $\Gamma^2_{11} = -\theta_u/\sin\theta$, $\Gamma^1_{22} = -\theta_v/\sin\theta$, $\Gamma^2_{22} = \theta_v\cot\theta$, and $\Gamma^1_{12} = \Gamma^2_{12} = 0$. The Gauss and Weingarten equations become
$$ \mathbf{x}_{uu} = \theta_u\Big( \cot\theta\,\mathbf{x}_u - \frac{\mathbf{x}_v}{\sin\theta} \Big) , \quad \mathbf{x}_{uv} = \sin\theta\,\mathbf{N} , \quad \mathbf{N}_u = \cot\theta\,\mathbf{x}_u - \frac{\mathbf{x}_v}{\sin\theta} , $$ {#eq:ccs-frame}
and the same with $u$ and $v$ and with $\mathbf{x}_u$ and $\mathbf{x}_v$ swapped.

::: algorithm alg:ccs-surface (The surface of a solution of the sine-Gordon equation)
Input: a grid $\theta_{ij}$ with step $h$ and $0 < \theta_{ij} < \pi$.

1. At the corner, start from $\mathbf{x} = \mathbf{0}$, $\mathbf{x}_u = \mathbf{e}_1$, $\mathbf{x}_v = (\cos\theta_{00}, \sin\theta_{00}, 0)$ and $\mathbf{N} = \mathbf{e}_3$.
2. Integrate the frame along the first row by @eq:ccs-frame and the midpoint method, with $\theta$ and $\theta_u$ at the middle of each step taken from the grid.
3. From each point of the first row, integrate the frame up the column in $v$ in the same way.
4. Return the points $\mathbf{x}_{ij}$.
:::

::: lean alg:ccs-surface
:::

```go file=examples/G3/sinegordon/sinegordon.go region=surface
// Surface builds the points x(u0 + i h, v0 + j h) of a surface whose coordinate curves are asymptotic curves
// parametrized by arc length at the angle th[i][j], with 0 < th < pi. It starts from the frame x = 0,
// x_u = e1, x_v = (cos t, sin t, 0), N = e3 at the corner, integrates the frame along the first row in u and
// then up each column in v, by the midpoint method with the angle and its derivative at the middle of each
// step taken from the grid.
func Surface(th [][]float64, h float64) [][]Vec {
    n := len(th) - 1
    t0 := th[0][0]
    start := frame{Vec{}, Vec{1, 0, 0}, Vec{math.Cos(t0), math.Sin(t0), 0}, Vec{0, 0, 1}}
    x := make([][]Vec, n+1)
    row := make([]frame, n+1)
    row[0] = start
    for i := 0; i < n; i++ {
        tm, tu := (th[i][0]+th[i+1][0])/2, (th[i+1][0]-th[i][0])/h
        half := row[i].add(alongU(row[i], th[i][0], tu), h/2)
        row[i+1] = row[i].add(alongU(half, tm, tu), h)
    }
    for i := 0; i <= n; i++ {
        x[i] = make([]Vec, n+1)
        f := row[i]
        x[i][0] = f.X
        for j := 0; j < n; j++ {
            tm, tv := (th[i][j]+th[i][j+1])/2, (th[i][j+1]-th[i][j])/h
            half := f.add(alongV(f, th[i][j], tv), h/2)
            f = f.add(alongV(half, tm, tv), h)
            x[i][j+1] = f.X
        }
    }
    return x
}
```

The tests of the package run the two algorithms on the square $[-2.2, -0.2]^2$ with $n = 200$, starting from the values of the kink. The largest error of $\theta$ against the kink is $3.7 \cdot 10^{-5}$. On the computed surface, central differences give $\lvert K + 1 \rvert \le 3.9 \cdot 10^{-4}$, $\lvert E - 1 \rvert$ and $\lvert G - 1 \rvert$ at most $1.4 \cdot 10^{-4}$, and $\lvert F - \cos\theta \rvert \le 1.2 \cdot 10^{-4}$. The chords between neighbours along each line $u + v = \text{const}$ agree to $2 \cdot 10^{-7}$, so these lines are circles about one axis, as on the pseudosphere. @fig:ccs-sine-gordon shows the solution, the surface, and Kuen's surface, which comes from a solution with two kinks.

::: figure fig:ccs-sine-gordon {fig=g3-ccs-sine-gordon width=1.0}
Left: the kink $\theta = 4\arctan e^{u + v}$ along the line $v = 0$. Middle: the surface that @alg:ccs-surface builds from it on $[-2.2, -0.2]^2$, a piece of the pseudosphere, with its asymptotic net. Right: Kuen's surface, a surface with $K = -1$ that comes from a solution with two kinks.
:::

::: check chk:ccs-hilbert
1. Which condition of @thm:ccs-hopf-rinow fails for the plane without the origin?
2. Why can the angle $\theta$ of a chart as in @thm:ccs-chebyshev not be constant?
3. In Step 4 of the proof of @thm:ccs-hilbert, why does the preimage of the disc lie in some square $[-n, n]^2$?
:::
