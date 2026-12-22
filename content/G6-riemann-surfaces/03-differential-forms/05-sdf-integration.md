---
title: Integration and periods
---

A holomorphic function has an integral along a path that depends only on the endpoints and the homotopy class of the path. The reason is Cauchy's theorem. On a surface the reason is that a holomorphic differential is closed. Its integrals round closed loops, the periods, depend only on the homology classes of the loops.

## Closed forms and local primitives

A path in $X$ is a piecewise smooth map $\gamma \colon [a, b] \to X$ in this section, unless we say that it is only continuous. The integral of a $1$-form $\omega$ along $\gamma$ is
$$ \int_\gamma \omega = \int_a^b \omega_{\gamma(t)} (\gamma'(t)) \, dt . $$
In a chart it is the integral $\int f \, dz + g \, d\bar{z}$ along a path in $\mathbb{C}$. If $\omega = dF$ for a smooth function $F$, then $\int_\gamma dF = F(\gamma(b)) - F(\gamma(a))$. For a region $D \subseteq X$, compact with smooth boundary, @thm:stk-stokes gives
$$ \int_{\partial D} \omega = \int_D d\omega , $$ {#eq:sdf-stokes}
applied to the real and imaginary parts. The boundary $\partial D$ has the boundary orientation, with $D$ on its left. If $d\omega = 0$ on $D$, the integral over $\partial D$ is $0$.

::: theorem thm:sdf-closed (Holomorphic differentials are closed)
Let $\omega$ be a $1$-form of type $(1, 0)$ on a Riemann surface. Then $d\omega = 0$ if and only if $\omega$ is a holomorphic differential. In that case each point has a neighbourhood on which $\omega = dF$ with a holomorphic function $F$.
:::

::: proof
In a chart $\omega = f \, dz$, and $d\omega = \bar{\partial} \omega = \frac{\partial f}{\partial \bar{z}} \, d\bar{z} \wedge dz$ by Section 3.2. This is $0$ if and only if $\partial f/\partial \bar{z} = 0$, that is, if and only if $f$ is holomorphic. A holomorphic $f$ has a primitive $F$ on a disc in the chart (@cor:cint-primitive-star), and $dF = f \, dz$ there.
:::

More generally, each closed $1$-form $\omega$ on $X$ is $dF$ with a smooth $F$ on each open set that a chart maps onto a disc, by @thm:drc-poincare-lemma for the real and imaginary parts. Two such primitives on a connected set differ by a constant. A primitive on all of $X$ need not exist: on $\mathbb{C} \setminus \{ 0 \}$ the form $dz/z$ has the integral $2 \pi i$ round the unit circle.

## Periods

Local primitives give a closed form $\omega$ an integral along a path $\gamma$ that is only continuous. Cut $[a, b]$ at $a = t_0 < \dots < t_n = b$ so that $\gamma([t_{j-1}, t_j])$ lies in a chart disc $U_j$, on which $\omega = dF_j$, and set
$$ \int_\gamma \omega = \sum_{j=1}^{n} \big( F_j(\gamma(t_j)) - F_j(\gamma(t_{j-1})) \big) . $$ {#eq:sdf-continuous-path}
The sum does not depend on the discs. If $\gamma([t_{j-1}, t_j])$ lies in two discs, the two primitives differ by a constant on this connected set. It does not change when the subdivision is refined, so it does not depend on the subdivision. For a piecewise smooth path it is the integral above.

::: lemma lem:sdf-homotopy (Homotopy invariance)
Let $\omega$ be a closed $1$-form on $X$. If two continuous paths $\gamma_0$ and $\gamma_1$ with the same endpoints are homotopic with fixed endpoints, then $\int_{\gamma_0} \omega = \int_{\gamma_1} \omega$.
:::

::: proof
Let $H \colon [0, 1]^2 \to X$ be a homotopy. By the Lebesgue number lemma (@thm:cpt-lebesgue-number) cut the square into $N^2$ equal squares, each mapped by $H$ into a chart disc. On each small square take one primitive. Then the integral of $\omega$ along the image of its boundary is a sum of differences of values at the four corners that cancel, so it is $0$. Add these equations over all the small squares. An inner edge occurs twice, in opposite directions, and cancels. What remains is the integral along the image of the boundary of $[0, 1]^2$. The two sides where $H$ is constant contribute $0$, and the other two contribute $\int_{\gamma_0} \omega - \int_{\gamma_1} \omega$.
:::

So a closed form gives a number to each element of $\pi_1(X, x_0)$. The Hurewicz theorem turns this into a map on homology.

::: theorem thm:sdf-period-map (The period map of a closed form)
Let $X$ be a Riemann surface and $\omega$ a closed $1$-form on $X$. There is exactly one homomorphism
$$ \operatorname{per}_\omega \colon H_1(X, \mathbb{Z}) \to \mathbb{C} \quad \text{with} \quad \operatorname{per}_\omega([\gamma]) = \int_\gamma \omega $$ {#eq:sdf-period-map}
for each closed path $\gamma$. It is $0$ if and only if $\omega = dF$ for a smooth function $F$ on $X$. If $\omega$ is a holomorphic differential, such an $F$ is holomorphic.
:::

::: proof
Fix $x_0 \in X$. By @lem:sdf-homotopy, $[\gamma] \mapsto \int_\gamma \omega$ is a well-defined map $\pi_1(X, x_0) \to \mathbb{C}$. It is a homomorphism, since the integral along a product of paths is the sum of the integrals. The group $\mathbb{C}$ is commutative, so commutators go to $0$. By @thm:shom-hurewicz the map factors through $H_1(X, \mathbb{Z}) = H_1(X)$ in exactly one way. A closed path $\gamma$ with another base point $x_1$ is homologous to $\delta \gamma \delta^{-1}$ for a path $\delta$ from $x_0$ to $x_1$, and the two integrals agree.

If $\omega = dF$, all integrals round closed paths are $0$. Conversely, let all of them be $0$. Then $F(x) = \int_{x_0}^x \omega$ does not depend on the path. Near each point $F$ differs from a local primitive by a constant, so $F$ is smooth and $dF = \omega$. If $\omega$ has type $(1, 0)$, then $\bar{\partial} F = 0$, and $F$ is holomorphic by @prop:sdf-holomorphic-dbar.
:::

::: definition def:sdf-period (Period)
Let $\omega$ be a closed $1$-form on $X$ and $c \in H_1(X, \mathbb{Z})$. The number $\operatorname{per}_\omega(c)$ is the **period of a closed 1-form** $\omega$ along $c$, written $\int_c \omega$.
:::

Forms $\omega$ and $\omega + dF$ have the same periods. By @thm:drc-de-rham the periods determine the class of $\omega$ in de Rham cohomology with complex coefficients, and each homomorphism $H_1(X, \mathbb{Z}) \to \mathbb{C}$ is the period map of a closed form. For holomorphic differentials on a compact surface more is true. If all periods of $\omega \in \Omega(X)$ are $0$, then $\omega = dF$ with $F$ holomorphic on $X$, so $F$ is constant (@thm:rsurf-compact-constant) and $\omega = 0$.

::: example ex:sdf-torus-periods (The periods of $dz$ on a torus)
Let $X = \mathbb{C}/\Lambda$. A closed path $\gamma$ at $[0]$ lifts to a path $\tilde{\gamma}$ in $\mathbb{C}$ from $0$ to some $\lambda \in \Lambda$, and $\int_\gamma dz = \int_{\tilde{\gamma}} dz = \lambda$. Each $\lambda$ occurs. So the set of the periods of $dz$ is the lattice $\Lambda$, and the torus can be recovered from its holomorphic differential. The period map is an isomorphism $H_1(X, \mathbb{Z}) \to \Lambda$. Two loops with the same $\lambda$ are homologous, as in @fig:sdf-cycles.
:::

::: figure fig:sdf-cycles {fig=g6-sdf-cycles width=0.9}
Two loops $\gamma$ and $\gamma'$ on $\mathbb{C}/\Lambda$, drawn (a) in a parallelogram of $\Lambda$ and (b) on the torus. Each lifts to a path with the difference $\omega_1$ between its ends, so $\int_\gamma dz = \int_{\gamma'} dz = \omega_1$. Together they bound the shaded region, on which $dz$ is closed.
:::

## A period by the arithmetic-geometric mean

Let $e_1 > e_2 > e_3$ be real, and let $X$ be the compact surface $y^2 = (x - e_1)(x - e_2)(x - e_3)$, which has genus $1$. For real $x \geq e_1$ both values of $y$ are real. The points over $[e_1, \infty]$ form a closed loop through $(e_1, 0)$ and $\infty$. On its two halves $y$ has opposite signs and $x$ runs in opposite directions, so
$$ \Big| \int_\gamma \frac{dx}{y} \Big| = 2 \int_{e_1}^\infty \frac{dx}{\sqrt{(x - e_1)(x - e_2)(x - e_3)}} . $$
Substitute $x = e_1 + t^2$, so $dx = 2t \, dt$. The integral becomes one that Gauss computed with the [[arithmetic-geometric-mean]] $M$ (@def:ell-agm, @thm:ell-agm-period):
$$ \int_{e_1}^\infty \frac{dx}{\sqrt{(x - e_1)(x - e_2)(x - e_3)}} = \int_0^\infty \frac{2 \, dt}{\sqrt{(t^2 + e_1 - e_2)(t^2 + e_1 - e_3)}} = \frac{\pi}{M(\sqrt{e_1 - e_3}, \sqrt{e_1 - e_2})} . $$ {#eq:sdf-agm-period}

For $y^2 = x^3 - x$ the roots are $1, 0, -1$, and the integral is $\pi/M(\sqrt{2}, 1)$. The means are
$$ \begin{aligned} (a_0, b_0) &= (1.4142135624, \; 1) , & (a_1, b_1) &= (1.2071067812, \; 1.1892071150) , \\ (a_2, b_2) &= (1.1981569481, \; 1.1981235215) , & (a_3, b_3) &= (1.1981402348, \; 1.1981402347) . \end{aligned} $$
So $M(\sqrt{2}, 1) = 1.19814023 \ldots$, the integral is $2.62205755 \ldots$, and the real period is $\varpi_1 = 5.24411510 \ldots$ (@fig:sdf-agm).

::: figure fig:sdf-agm {fig=g6-sdf-agm width=0.95}
(a) The real points of $y^2 = x^3 - x$. The branch over $x \geq 1$ closes up at $\infty$, and the integral of $dx/y$ along it is the real period. (b) The means $a_n$ and $b_n$ from $a_0 = \sqrt{2}$ and $b_0 = 1$. (c) The gap $a_n - b_n$ on a logarithmic scale. The number of correct digits about doubles at each step.
:::

::: algorithm alg:sdf-agm (Periods of a cubic with three real roots)
Input: real numbers $e_1 > e_2 > e_3$ and a tolerance $\varepsilon > 0$.

1. Set $a = \sqrt{e_1 - e_3}$ and $b = \sqrt{e_1 - e_2}$.
2. While $a - b > \varepsilon a$, replace $(a, b)$ by $\big( (a + b)/2, \sqrt{ab} \big)$.
3. Output the real period $2\pi/a$ of $dx/y$ on $y^2 = (x - e_1)(x - e_2)(x - e_3)$.
4. Repeat steps 1 and 2 with $b = \sqrt{e_2 - e_3}$. Output the purely imaginary period $2 \pi i/a$, for the loop over $[e_2, e_1]$ (@exr:sdf-imaginary-period).
:::

```go file=examples/G6/periods/periods.go region=agm
// AGM returns the arithmetic-geometric mean of a >= b > 0.
func AGM(a, b float64) float64 {
    for i := 0; i < 64 && a-b > 1e-15*a; i++ {
        a, b = (a+b)/2, math.Sqrt(a*b)
    }
    return (a + b) / 2
}

// RealPeriod returns twice the integral of dx/y from e1 to infinity on
// y^2 = (x - e1)(x - e2)(x - e3) with e1 > e2 > e3.
func RealPeriod(e1, e2, e3 float64) float64 {
    return 2 * math.Pi / AGM(math.Sqrt(e1-e3), math.Sqrt(e1-e2))
}

// ImagPeriod returns the number T > 0 such that i T is twice the integral of
// dx/y from e2 to e1, up to sign.
func ImagPeriod(e1, e2, e3 float64) float64 {
    return 2 * math.Pi / AGM(math.Sqrt(e1-e3), math.Sqrt(e2-e3))
}
```

For $x^3 - x$ both numbers $e_1 - e_2$ and $e_2 - e_3$ are $1$, so the two periods are $\varpi_1$ and $i \varpi_1$.

## Loops round pairs of branch points

On $y^2 = h(x)$, a loop in the $x$-plane that goes round two roots of $h$ and avoids all roots changes the sign of $y$ twice. So it lifts to a closed loop on the surface (@fig:sdf-hyperelliptic-cycles). The integral of $x^j \, dx/y$ along the lift is computed by a quadrature that follows $y$ along the loop, as Section 1.6 did.

::: figure fig:sdf-hyperelliptic-cycles {fig=g6-sdf-hyperelliptic-cycles width=0.7}
Four loops $c_1, \dots, c_4$ in the $x$-plane, each round two consecutive roots of $x^5 - 1$. Each one lifts to a closed loop on $y^2 = x^5 - 1$. The rotation $x \mapsto e^{2 \pi i/5} x$ takes each loop to the next, and it multiplies the period of $dx/y$ by $e^{2 \pi i/5}$, up to the sign that the choice of the lift gives.
:::

::: algorithm alg:sdf-loop-integral (Integral along a closed polygon)
Input: a polynomial $h$ and a function $f(x, y)$; vertices $c_0, \dots, c_{m - 1}$ of a closed polygon that avoids the roots of $h$ and the poles of $f$; a value $y_0$ with $y_0^2 = h(c_0)$; a number $N$ of parts.

1. Set $S = 0$ and $y = y_0$. Take the sides $[c_i, c_{i + 1}]$ in order, with $c_m = c_0$, and cut each into $N$ equal parts.
2. On each part take the $8$ nodes $x_k$ and weights of the Gauss-Legendre rule in order. At each node replace $y$ by the square root of $h(x_k)$ that is nearer to $y$. If $y$ is almost as near to the other root, stop: $N$ is too small. Otherwise add the weight times $f(x_k, y)$ to $S$.
3. Follow $y$ to the end of the side.
4. Output $S$ and the last value of $y$. If it is $y_0$, the lift is closed and $S$ approximates $\int f(x, y) \, dx$ along it.
:::

```go file=examples/G6/periods/periods.go region=loop
// Loop integrates f(x, y) dx on y^2 = h(x) along the closed polygon c, lifted
// to start at the point (c[0], y0). Each side is cut into parts pieces, with
// an 8-point Gauss-Legendre rule on each. It returns the integral and the
// value of y at the end, which is y0 if the lift is closed.
func Loop(f func(x, y complex128) complex128, h func(x complex128) complex128,
    y0 complex128, c []complex128, parts int) (sum, y complex128, err error) {
    node, weight := Gauss(8)
    y = y0
    follow := func(x complex128) bool { // move y to the nearer root over x
        r := cmplx.Sqrt(h(x))
        if cmplx.Abs(r-y) > cmplx.Abs(r+y) {
            r = -r
        }
        ok := cmplx.Abs(r-y) < cmplx.Abs(r+y)/2
        y = r
        return ok
    }
    for i, a := range c {
        step := (c[(i+1)%len(c)] - a) / complex(float64(parts), 0)
        for k := 0; k < parts; k++ {
            mid := a + step*complex(float64(k)+0.5, 0)
            for j, t := range node {
                x := mid + step*complex(t/2, 0)
                if !follow(x) {
                    return 0, 0, ErrBranch
                }
                sum += f(x, y) * step * complex(weight[j]/2, 0)
            }
        }
        if !follow(c[(i+1)%len(c)]) {
            return 0, 0, ErrBranch
        }
    }
    return sum, y, nil
}
```

With $h = 1$ and $y_0 = 1$ this is the integral of a differential $f(z) \, dz$ on $\mathbb{C}$. For $dz/z$ and a square round $0$ it gives $2 \pi i$ to $12$ decimals. On $y^2 = x^5 - 1$, the loop round $1$ and $\zeta = e^{2 \pi i/5}$ gives a period of $dx/y$ of absolute value $2.9476974865$. Shrinking the loop to the two segments from $0$ to $1$ and to $\zeta$ explains it. The integral from $0$ to $\zeta$ is $\zeta$ times the one from $0$ to $1$, up to sign, so the period has the absolute value $2 |1 - \zeta| \int_0^1 dx/\sqrt{1 - x^5}$. By $s = x^5$ this is $\frac{4}{5} \sin \frac{\pi}{5} \, B(\frac{1}{5}, \frac{1}{2})$ with the beta function of @def:gz-beta.

::: check chk:sdf-integration
1. Show that $d\bar{z}$ on $\mathbb{C}/\Lambda$ is closed, and find its periods.
2. Let $f$ be a holomorphic function without zeros on $X$. Show that the periods of $df/f$ are integral multiples of $2 \pi i$.
3. Find $\int_2^\infty dx/\sqrt{(x - 2)(x - 1)(x + 2)}$ as a value of $1/M$, with two steps of the mean.
:::
