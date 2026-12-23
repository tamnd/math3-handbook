---
title: How thick can a tube be?
---

@thm:tubn-tubular gives a tube, and it does not say how thick it is. For a compact submanifold of $\mathbb{R}^n$ there is a largest thickness. It is a number that we can compute, and that a program can bound from a finite set of points.

## The reach

Let $S \subset \mathbb{R}^n$ be a compact submanifold without boundary, not empty. Let $d(y)$ be the distance from $y$ to $S$, and let $U_r$ be the set of the points $y$ with $d(y) < r$. Each $y$ has a nearest point $z \in S$, since $S$ is compact. Then $y - z$ is orthogonal to $T_zS$, because $z$ is a critical point of the distance to $y$ on $S$. A point $y$ can have several nearest points: all points of a circle are nearest to its centre.

The **reach of a submanifold** $S$ is the supremum $\tau$ of the numbers $r > 0$ such that each point of $U_r$ has only one nearest point in $S$. For a one-point set $\tau = \infty$. Let
$$ E(z, v) = z + v , \qquad N_r = \{ (z, v) : z \in S, \ v \perp T_zS, \ |v| < r \} . $$ {#eq:tubn-normal-discs}

For two different points $x$ and $y$ of $S$ let $d(y - x, T_xS)$ be the length of the part of $y - x$ that is orthogonal to $T_xS$. Let
$$ \varrho(x, y) = \frac{|y - x|^2}{2 \, d(y - x, T_xS)} , $$ {#eq:tubn-federer}
and $\varrho(x, y) = \infty$ if the denominator is $0$. This number has a meaning in the plane that contains $x$, $y$ and the normal part of $y - x$. It is the radius of the circle through $y$ that touches $T_xS$ at $x$.

::: theorem thm:tubn-reach (Reach) {lean="none: Mathlib has no reach of a set"}
Let $S \subset \mathbb{R}^n$ be compact, not empty and without boundary, with the reach $\tau$.

1. $\tau > 0$.
2. The map $E \colon N_\tau \to U_\tau$ is a diffeomorphism.
3. For no $r > \tau$ is $E$ injective on $N_r$. So $\tau$ is the largest constant radius of a tube by normal discs.
4. $\tau$ is the infimum of $\varrho(x, y)$ over all pairs of different points of $S$. This is a formula of Federer [@federer1959].
:::

::: proof
*Part 1.* By @thm:vbd-tubular $E$ is injective on $N_\varepsilon$ for some $\varepsilon > 0$. If $z$ and $z'$ are nearest points of $y$ and $d(y) < \varepsilon$, then $E(z, y - z) = E(z', y - z')$, so $z = z'$. Hence $\tau \geq \varepsilon$.

*Part 2.* For $w \in U_\tau$ let $\pi(w)$ be the nearest point. The map $\pi$ is continuous: if $w_j \to w$, each limit point of the sequence $\pi(w_j)$ in the compact $S$ is a nearest point of $w$, so it is $\pi(w)$. The map $G(w) = (\pi(w), w - \pi(w))$ from $U_\tau$ to $N_\tau$ is continuous with $E \circ G = \mathrm{id}$. So it is injective, and since both sides are $n$-manifolds, it is open (@thm:exc-invariance-domain).

$G$ is onto. Let $z \in S$, and let $u$ be a unit vector orthogonal to $T_zS$. Let $T$ be the set of $t \in [0, \tau)$ with $(z, tu) \in G(U_\tau)$. It contains $0$, and it is open. It is also closed in $[0, \tau)$. To see this, let $t_j \to t$ with $t_j \in T$. Then $|z + t_ju - s| \geq t_j$ for all $s \in S$, so $|z + tu - s| \geq t$. Hence $z$ is a nearest point of $z + tu$, and it is the only one since $t < \tau$. So $T = [0, \tau)$. Thus $G$ is bijective, and $E$ is its inverse.

The differential of $E$ is invertible. Let $a \mapsto x(a)$ be a local parametrization of $S$ with $x(\mathbf{0}) = z$, and let $(z, v) \in N_\tau$. The function $a \mapsto |z + v - x(a)|^2$ has a minimum at $\mathbf{0}$, so its matrix of second derivatives is positive semidefinite there:
$$ g_{ij} - \langle x_{ij}, v \rangle \geq 0 , \qquad g_{ij} = \langle x_i, x_j \rangle . $$ {#eq:tubn-focal}
Here the indices are partial derivatives at $\mathbf{0}$. This holds for all normal vectors of length less than $\tau$, so also for $\lambda v$ with some $\lambda > 1$. The matrix for $v$ is $(1 - \frac1\lambda) \, g$ plus $\frac1\lambda$ times the matrix for $\lambda v$, so it is positive definite. Let $n_1(a), n_2(a), \dots$ be a basis of the normal space at $x(a)$ that depends smoothly on $a$, and use the coordinates $(a, c)$ for $E = x(a) + \sum c_k n_k(a)$. The derivatives in the directions $c_k$ span the normal space. The derivative in the direction $a_i$ has the inner product with $x_j$
$$ g_{ij} + \sum_k c_k \langle \partial_i n_k, x_j \rangle = g_{ij} - \langle v, x_{ij} \rangle , $$ {#eq:tubn-focal-differential}
since $\langle n_k, x_j \rangle = 0$ for all $a$. This matrix is invertible, so $dE$ is invertible at $(z, v)$. Hence $E$ is a diffeomorphism.

*Part 3.* If $r > \tau$, there is a point $w \in U_r$ with two nearest points $z$ and $z'$. Then $E(z, w - z) = E(z', w - z')$.

*Part 4.* Let $x \neq y$ and $\varrho = \varrho(x, y) < \infty$. Let $u$ be the unit vector in the direction of the normal part of $y - x$, and $a = \langle y - x, u \rangle = d(y - x, T_xS)$. For $t > 0$
$$ |x + tu - y|^2 = t^2 - 2ta + |y - x|^2 , $$ {#eq:tubn-ball}
and this is less than $t^2$ exactly if $t > \varrho$. So for $t > \varrho$ the point $x$ is not nearest to $x + tu$. If $\varrho < \tau$, take $t$ between them: this contradicts part 2, in which $x = \pi(x + tu)$. So $\tau \leq \varrho(x, y)$ for all pairs.

Now let $r > \tau$. There is a point $w$ with $d(w) < r$ and two nearest points $x$ and $y$. Let $v = w - x$. It is normal to $S$ at $x$, and $|v| = |w - y| = d(w) > 0$. So $|y - x|^2 = 2 \langle y - x, v \rangle \leq 2 \, d(w) \, d(y - x, T_xS)$, and $\varrho(x, y) \leq d(w) < r$. Hence the infimum is at most $\tau$.
:::

## Curvature and bottlenecks

Two things limit a tube: $S$ can bend too much at one point, or two parts of $S$ can come close to each other. @fig:tubn-reach shows both on an ellipse.

::: figure fig:tubn-reach {fig=g9-tubn-reach width=0.95}
The ellipse with the half axes $2$ and $1$. (a) Normal segments of length $1/2$. They do not meet, and only the two on the long axis touch the limit. (b) Longer normals of points near the end of the long axis: neighbours meet at distance about $1/2$. (c) The short axis is a bottleneck, and its normals meet at distance $1$.
:::

Let $\dim S \geq 1$. For a unit vector $e \in T_zS$ take a curve $\gamma$ in $S$ with $\gamma(0) = z$ and $\gamma'(0) = e$, and let $k_z(e)$ be the part of $\gamma''(0)$ that is orthogonal to $T_zS$. In a local parametrization with $e = \sum e_i x_i$ it is the normal part of $\sum e_ie_j x_{ij}$, so it does not depend on $\gamma$. Let $\kappa$ be the maximum of $|k_z(e)|$ over all $z$ and $e$. For a curve it is the largest curvature. A *bottleneck* is a segment between two different points of $S$ that is orthogonal to $S$ at both ends. The two points with the largest distance give one. Let $\beta$ be the infimum of the lengths of the bottlenecks.

::: proposition prop:tubn-bottleneck (Reach, curvature and bottlenecks) {lean="none: Mathlib has no reach of a set"}
Let $S \subset \mathbb{R}^n$ be compact without boundary, with $\dim S \geq 1$. Then $\kappa > 0$, $\beta > 0$, and
$$ \tau = \min \Bigl( \frac{1}{\kappa}, \ \frac{\beta}{2} \Bigr) . $$ {#eq:tubn-reach-formula}
:::

::: proof
*The curvature is not zero.* Let $z$ be a point of $S$ with the largest $|z|$. It is not $\mathbf{0}$, since $S$ has more than one point. For a curve $\gamma$ as above the function $|\gamma(s)|^2$ has a maximum at $s = 0$. So its first derivative $2\langle e, z \rangle$ is $0$ for all $e$, and $z$ is normal to $S$ at $z$. The second derivative gives $2 + 2\langle k_z(e), z \rangle \leq 0$. Hence $|k_z(e)| \geq 1/|z|$, and $\kappa > 0$.

*The reach is not larger.* For a bottleneck with the ends $x$ and $y$ the vector $y - x$ is normal at $x$, so $\varrho(x, y) = |y - x|/2$, and $\tau \leq \beta/2$. Let $\gamma$ be a curve in $S$ as above. Then $|\gamma(s) - z|^2 = s^2 + O(s^3)$, and the distance from $\gamma(s) - z$ to $T_zS$ is $\frac12 s^2 |k_z(e)| + O(s^3)$. So $\varrho(z, \gamma(s))$ tends to $1/|k_z(e)|$ for $s \to 0$, and $\tau \leq 1/\kappa$. In particular $\beta > 0$.

*A minimizing sequence.* Let $(x_j, y_j)$ be pairs with $\varrho(x_j, y_j) \to \tau$. By compactness we may suppose that $x_j \to x$ and $y_j \to y$.

*Case $x = y$.* Near $x$ write $S$ as a graph over each of its tangent spaces $T_{x'}S$: the points are $x' + w + \phi_{x'}(w)$ with $w \in T_{x'}S$. The Taylor formula gives $|\phi_{x'}(w)| \leq \frac12 \kappa |w|^2 + c|w|^3$, with one constant $c$ for all $x'$ near $x$. So
$$ \varrho(x_j, y_j) \geq \frac{|w_j|^2}{\kappa |w_j|^2 + 2c|w_j|^3} . $$ {#eq:tubn-near-diagonal}
Hence $\tau \geq 1/\kappa$.

*Case $x \neq y$.* Then $\varrho(x, y) = \tau$, since $\varrho$ is continuous where its denominator is not $0$, and the denominators stay away from $0$. Let $u$ be as in @eq:tubn-ball, and $w = x + \tau u$. By this formula $|w - y| = \tau = |w - x|$, and by part 2 of @thm:tubn-reach and continuity $d(w) = \tau$. So $x$ and $y$ are nearest points of $w$, and $w - x$ and $w - y$ are normal to $S$.

If $\tau \geq 1/\kappa$, we are done. If not, the matrix @eq:tubn-focal is positive definite for all normal vectors of length $\tau$, since $|\langle k_z(e), v \rangle| \leq \kappa\tau < 1$ for unit vectors $e$. So $E$ is a local diffeomorphism at $(x, w - x)$ and at $(y, w - y)$. There are smooth maps $x(w')$ and $y(w')$ to $S$ for $w'$ near $w$, such that $w' - x(w')$ is normal to $S$ at $x(w')$, and the same for $y$. The lengths $d_x$ and $d_y$ of these normal vectors have at $w$ the gradients
$$ g_x = \frac{w - x}{\tau} , \qquad g_y = \frac{w - y}{\tau} , $$ {#eq:tubn-two-gradients}
because the derivatives of $x(w')$ and $y(w')$ are orthogonal to the normal vectors. Suppose that $g_x + g_y \neq \mathbf{0}$. In the direction $-(g_x + g_y)$ both functions have the derivative $-(1 + \langle g_x, g_y \rangle) < 0$. So there is a point $w'$ near $w$ with $d_x(w') < \tau$ and $d_y(w') < \tau$. It has the two preimages $(x(w'), w' - x(w'))$ and $(y(w'), w' - y(w'))$ in $N_\tau$, and this contradicts part 2 of @thm:tubn-reach. Hence $g_x = -g_y$. The point $w$ is the middle of $x$ and $y$, the segment is a bottleneck, and its length is $2\tau$. So $\tau \geq \beta/2$.
:::

::: example ex:tubn-ellipse (The ellipse)
Let $S$ be the ellipse $x(\theta) = (2 \cos \theta, \sin \theta)$. Its curvature is
$$ \kappa(\theta) = \frac{2}{(4 \sin^2 \theta + \cos^2 \theta)^{3/2}} . $$ {#eq:tubn-ellipse-curvature}
It is largest at the ends $(\pm 2, 0)$ of the long axis, with the value $2$. At the two ends of a bottleneck the tangents are parallel, so the ends are opposite points $P$ and $-P$, and the normal at $P$ goes through the centre. This happens only on the axes. The bottlenecks have the lengths $4$ and $2$, so $\beta/2 = 1$. Hence $\tau = \min(\frac12, 1) = \frac12$. The bend decides, and not the short axis.
:::

::: example ex:tubn-torus-reach (The torus)
Let $S$ be the torus of the points at distance $1$ from a circle of radius $2$. At the angle $\varphi$ of the small circle the two principal curvatures are $1$ and $\cos \varphi / (2 + \cos \varphi)$ up to signs. So $\kappa = 1$. The normal line at a point $x$ goes through the centre of its small circle, and it lies in the plane through $x$ and the axis of the torus. So both ends of a bottleneck lie in one plane through the axis. There $S$ consists of two circles of radius $1$ whose centres have the distance $4$. The segments that are orthogonal at both ends are the diameters of the two circles, of length $2$, and the segments on the line of the centres, of lengths $2$, $4$ and $6$. So $\beta = 2$. Hence $\tau = \min(1, 1) = 1$. On this torus the curvature, the thin body and the narrow hole give the same limit.
:::

## A bound from a sample

Suppose that we know finitely many points of $S$ and the tangent spaces there. By part 4 of @thm:tubn-reach each pair gives an upper bound for the reach.

::: algorithm alg:tubn-reach (Upper bound for the reach)
Input: points $x_1, \dots, x_m$ of $S$ with orthonormal bases of the tangent spaces $T_{x_i}S$.

1. For each ordered pair $(i, j)$ with $i \neq j$ compute $w = x_j - x_i$ and the normal part $w^\perp$, which is $w$ minus its projection to $T_{x_i}S$.
2. Let $\varrho_{ij} = |w|^2 / (2|w^\perp|)$, or $\infty$ if $w^\perp = \mathbf{0}$.

Output: the smallest $\varrho_{ij}$, and a pair for which it is attained.
:::

The work is proportional to $m^2$. The output is never less than $\tau$, up to rounding errors. If the samples become dense in $S$, the outputs converge to $\tau$: for $\varepsilon > 0$ there is a pair with $\varrho(x, y) < \tau + \varepsilon$, and sample points near $x$ and $y$ give almost the same value. No finite sample gives a lower bound, because $S$ can have a sharp bend between two sample points. The tangent spaces must be exact. If they are estimated from the points, the output can be less than $\tau$.

```go file=examples/G9/tubes/reach.go region=reach
// Sample is a point of a submanifold with an orthonormal basis of the
// tangent space at this point.
type Sample struct {
    Point   Vec
    Tangent []Vec
}

// Federer returns |y - x|^2 / (2 d), where d is the distance from y - x to
// the tangent space at the point x of p.
func Federer(p Sample, y Vec) float64 {
    w := y.Sub(p.Point)
    normal := w
    for _, e := range p.Tangent {
        normal = normal.Add(-w.Dot(e), e)
    }
    return w.Dot(w) / (2 * normal.Norm())
}

// Reach returns the smallest quotient over all ordered pairs, and the pair.
func Reach(s []Sample) (tau float64, i, j int) {
    tau = math.Inf(1)
    for k, p := range s {
        for l, q := range s {
            if k == l {
                continue
            }
            if r := Federer(p, q.Point); r < tau {
                tau, i, j = r, k, l
            }
        }
    }
    return tau, i, j
}
```

For $2000$ points on the ellipse of @ex:tubn-ellipse at equal steps of $\theta$ the program finds $0.5000037$, for the points $0$ and $1$. We can check this number by hand. The point $(2, 0)$ and the point $x(\theta)$ give
$$ \varrho = \frac{4(1 - \cos \theta)^2 + \sin^2 \theta}{4(1 - \cos \theta)} = \frac12 + \frac34 (1 - \cos \theta) , $$ {#eq:tubn-ellipse-pair}
and for the first step $\theta = \pi/1000$ this is $0.5000037$. For $1800$ points on the torus the output is $1$ up to rounding errors, since the sample contains opposite points of small circles.

## An ambient isotopy in numbers

The proof of @thm:tubn-isotopy-extension is also a method. Take a circle in the plane with the centre $c(t)$ and the radius $\rho(t)$. The isotopy is $F_t(u) = c(t) + \rho(t)u$ for $|u| = 1$. Its velocity at the point $y = F_t(u)$ is $c'(t) + \rho'(t)u$, and this formula extends to the plane:
$$ V_t(y) = \eta\Bigl( \frac{|y - c(t)|}{\rho(t)} \Bigr) \Bigl( c'(t) + \frac{\rho'(t)}{\rho(t)} \, (y - c(t)) \Bigr) . $$ {#eq:tubn-circle-field}
Here $\eta$ is a smooth function that is $1$ near $1$ and $0$ outside $[\frac12, \frac32]$.

::: algorithm alg:tubn-flow (Ambient isotopy by integration)
Input: an isotopy $F_t$ of $S$ in $\mathbb{R}^n$, a field $V_t$ with compact support that extends its velocity, a point $y$, the number $N$ of steps.

1. Let $y_0 = y$ and $\Delta = 1/N$.
2. For $j = 0, \dots, N - 1$ compute $y_{j+1}$ from $y_j$ by one step of length $\Delta$ of the method of Runge and Kutta for $y' = V_t(y)$ at the time $t = j\Delta$.

Output: $y_N$, an approximation of $\Phi_1(y)$. The same steps with $-\Delta$ and the times from $1$ to $0$ approximate $\Phi_1^{-1}(y)$.
:::

```go file=examples/G9/tubes/flow.go region=flow
// Field is the velocity of the moving circle, extended to the plane. The
// extension is the scaling around the centre near the circle, and it is zero
// at the distances from the centre outside [r/2, 3r/2].
func (m Moving) Field(y Vec, t float64) Vec {
    c, dc := m.Centre(t)
    r, dr := m.Radius(t)
    w := y.Sub(c)
    cut := 1 - step(4*math.Abs(w.Norm()/r-1)-1)
    return Vec{}.Add(cut, dc.Add(dr/r, w))
}

// Flow moves the point y from the time a to the time b with n steps of the
// method of Runge and Kutta. Its inverse is the flow from b to a.
func (m Moving) Flow(y Vec, a, b float64, n int) Vec {
    h := (b - a) / float64(n)
    for i := 0; i < n; i++ {
        t := a + float64(i)*h
        k1 := m.Field(y, t)
        k2 := m.Field(y.Add(h/2, k1), t+h/2)
        k3 := m.Field(y.Add(h/2, k2), t+h/2)
        k4 := m.Field(y.Add(h, k3), t+h)
        y = y.Add(h/6, k1).Add(h/3, k2).Add(h/3, k3).Add(h/6, k4)
    }
    return y
}
```

Let $c(t) = (3t, t)$ and $\rho(t) = 1 - t/2$. The unit circle around the origin moves to the circle of radius $\frac12$ around $(3, 1)$. The support of $V_t$ lies in the disc of radius $\frac32 \rho(t)$ around $c(t)$, so its points have at most the norm $\sqrt{10} \, t + \frac32 - \frac34 t$. This is largest for $t = 1$, with the value $\sqrt{10} + \frac34 < 4$. So all fields have their support in the ball of radius $4$ around the origin. The program moves $100$ points of the circle with $100$ steps. The largest error at the end is $2.5 \cdot 10^{-14}$. It also moves a grid of the square $[-5, 5]^2$ with the spacing $0.1$. The $5188$ grid points outside the ball do not move at all. The map backwards in time brings all grid points back, with $200$ steps and errors of at most $2.4 \cdot 10^{-7}$. So the program shows what the theorem says: a diffeomorphism of the whole plane carries the first circle to the second one, and far away nothing happens.

::: check chk:tubn-computing
1. What is the reach of the sphere of radius $r$ in $\mathbb{R}^n$? Compute $\varrho(x, y)$ for all pairs.
2. What is the reach of the union of two circles of radius $1$ in a plane, with the distance $3$ of the centres?
3. A program gets $10$ points of a curve with exact tangents and prints $0.7$. What do you know about the reach?
4. In @prop:tubn-bottleneck, which of the two numbers decides for the ellipse with the half axes $a > b$?
:::
