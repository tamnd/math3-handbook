---
title: Holonomy
---

Stand at the north pole with an arrow that points along the meridian of longitude $0^\circ$. Walk down this meridian to the equator and keep the arrow parallel, so that it always points south. Walk east along the equator to the longitude $90^\circ$: the arrow still points south, at a right angle to your path. Walk back up to the pole: the arrow points south, now straight behind you. At the pole it points along the meridian of $90^\circ$, so it has turned by a right angle, although you never turned it. @fig:lgb-holonomy shows the walk. The angle $\pi/2$ is the area of the triangle that the walk goes around, and this section proves that this is no accident.

::: figure fig:lgb-holonomy {fig=g3-lgb-holonomy width=0.7}
A vector moved by parallel transport around the geodesic triangle with the vertices at the north pole and at the longitudes $0^\circ$ and $90^\circ$ of the equator (dark arrows). It starts at the pole along the first meridian (coloured arrow) and comes back along the second (coloured arrow), turned by $\pi/2$, the area of the triangle.
:::

## The holonomy angle

Chapter 8 defines the parallel transport along a curve: for each tangent vector $\mathbf{w}_0$ at the start there is exactly one parallel field $\mathbf{w}$ along the curve with $\mathbf{w}(0) = \mathbf{w}_0$. Along a curvilinear polygon we transport along each side in turn, and start on each side with the vector that the side before it ends with. The result is a continuous field $\mathbf{w}$ along the whole curve that is parallel on each side.

A parallel field keeps its length, since $(\mathbf{w} \cdot \mathbf{w})' = 2\,\mathbf{w}' \cdot \mathbf{w} = 2\,\frac{D\mathbf{w}}{dt} \cdot \mathbf{w} = 0$, because $\mathbf{w}' - D\mathbf{w}/dt$ is normal to the surface. It also keeps angles: if $\mathbf{v}$ and $\mathbf{w}$ are unit parallel fields along a side and $\varphi$ is an angle from $\mathbf{v}$ to $\mathbf{w}$, then $\varphi' = 0$ by @thm:lgb-angle-derivative. Along a curvilinear polygon $\varphi$ is continuous, by @thm:gpc-lifting, and constant on each side, so it is constant.

Now let $\boldsymbol{\alpha} \colon [0, \ell] \to S$ be a closed curvilinear polygon on an oriented surface, with $\boldsymbol{\alpha}(0) = \boldsymbol{\alpha}(\ell) = \mathbf{p}$. Let $\mathbf{v}$ be the parallel field along it with a unit vector $\mathbf{v}(0)$. Let $\Delta$ be an angle from $\mathbf{v}(0)$ to $\mathbf{v}(\ell)$ in the tangent plane $T_{\mathbf{p}}S$, so that $\mathbf{v}(\ell)$ is $\mathbf{v}(0)$ turned by $\Delta$. For a second unit parallel field $\mathbf{w}$, the angle from $\mathbf{v}$ to $\mathbf{w}$ is the same at $0$ and at $\ell$. So $\mathbf{w}(\ell)$ is $\mathbf{w}(0)$ turned by the same $\Delta$. Since parallel transport keeps lengths, this holds for every tangent vector at $\mathbf{p}$, whatever its length.

::: definition def:lgb-holonomy (Holonomy angle)
Let $\boldsymbol{\alpha}$ be a closed curvilinear polygon on an oriented surface, with $\boldsymbol{\alpha}(0) = \boldsymbol{\alpha}(\ell) = \mathbf{p}$. The **holonomy angle** of $\boldsymbol{\alpha}$ is the number $\Delta$ such that parallel transport along $\boldsymbol{\alpha}$ maps each tangent vector at $\mathbf{p}$ to the same vector turned by $\Delta$ in $T_{\mathbf{p}}S$. It is defined up to a multiple of $2\pi$.
:::

::: lean def:lgb-holonomy
:::

In the plane a parallel field is constant, so every closed curve has the holonomy angle $0$. On a surface the holonomy angle measures how far the surface is from a plane inside the curve.

## The holonomy theorem

::: theorem thm:lgb-holonomy (Holonomy and curvature)
Let $R$ be a simple region of an oriented surface, and let $\boldsymbol{\alpha}$ be its positively oriented boundary. Then the holonomy angle of $\boldsymbol{\alpha}$ is
$$ \Delta = \iint_R K\,dA \pmod{2\pi} . $$ {#eq:lgb-holonomy}
:::

::: proof
Let $\mathbf{x} \colon U \to S$ be the positive chart and $D \subseteq U$ the region of @def:lgb-simple-region, with the frame $\mathbf{e}_1$, $\mathbf{e}_2$ and the functions $a$ and $b$ of @sec:lgb-angles. Let $\mathbf{w}$ be a unit parallel field along $\boldsymbol{\alpha}(s) = \mathbf{x}(u(s), v(s))$. The map $s \mapsto (\mathbf{w} \cdot \mathbf{e}_1, \ \mathbf{w} \cdot \mathbf{e}_2)$ is continuous on $[0, \ell]$, so by @thm:gpc-lifting it has a continuous angle function $\psi$. On each side $\psi$ is differentiable, and $\psi' = -(au' + bv')$ by @eq:lgb-parallel. So
$$ \psi(\ell) - \psi(0) = -\oint_{\boldsymbol{\beta}} a\,du + b\,dv = \iint_R K\,dA , $$
where the second step is Green's theorem with @eq:lgb-frame-curvature, as in the proof of @thm:lgb-gauss-bonnet. At $s = 0$ and $s = \ell$ the curve is at the same point $\mathbf{p}$, where the frame is the same. So $\mathbf{w}(\ell)$ is $\mathbf{w}(0)$ turned by $\psi(\ell) - \psi(0)$.
:::

This proof is shorter than the proof of @thm:lgb-gauss-bonnet: it does not need the theorem of turning tangents, since a parallel field, unlike the tangent of the boundary, does not turn at the vertices. The holonomy angle does not depend on the corners of the curve at all.

For the walk at the start of the section, the triangle is an eighth of the unit sphere, with the area $\pi/2$, so $\Delta = \pi/2$. For the latitude $v = v_0$ of the unit sphere, run to the east, the region on the left is the cap north of it, with the area $2\pi(1 - \sin v_0)$. So $\Delta = 2\pi(1 - \sin v_0) = -2\pi\sin v_0 \pmod{2\pi}$, which is the turn that @ex:lgb-latitude found from the frame. When $v_0$ is close to $\pi/2$, the cap is small and so is $\Delta$. On the equator the turn is $0$, and the hemisphere has the area $2\pi$.

## Foucault's pendulum

In 1851 Léon Foucault hung a heavy ball on a long wire in Paris and let it swing [@foucault1851]. A pendulum of this kind is a **Foucault pendulum**. Over the hours the plane of the swing turned slowly against the floor, clockwise when seen from above. The Earth turns under the pendulum, and the parallel transport along a latitude explains the rate.

::: proposition prop:lgb-foucault (Transport around a latitude)
Let $\mathbf{w}$ be a parallel field along the latitude $v = v_0$ of the unit sphere, run once to the east. Its angle against the east direction $\mathbf{e}_1$ decreases at the constant rate $\sin v_0$ per radian of longitude, and after one turn it has decreased by $2\pi\sin v_0$.
:::

::: proof
This is @eq:lgb-parallel with $a = \sin v_0$, $b = 0$ and $v' = 0$, as in @ex:lgb-latitude: $\psi' = -\sin v_0 \, u'$.
:::

In the model, the point of suspension moves with the Earth along the latitude of the place, once in a sidereal day of $23.93$ hours. The direction in which the pendulum swings is a horizontal vector, tangent to the sphere. The forces on the ball, gravity and the pull of the wire, lie in the vertical plane of the swing, so nothing turns this plane about the vertical. Its direction changes only as much as the vertical changes, which means that its derivative is normal to the sphere: it is a parallel field. The floor, with its directions east and north, turns with the Earth. So by @prop:lgb-foucault the plane of the swing turns clockwise against the floor in the northern hemisphere, by $360^\circ\sin v_0$ in a sidereal day. At the north pole this is a full turn in a day: there the Earth turns under the pendulum. On the equator the plane does not turn. In between, a full turn takes $23.93/\sin v_0$ hours. @fig:lgb-foucault shows the turn in a day for each latitude, and @exr:lgb-paris asks for the numbers in Paris.

::: figure fig:lgb-foucault {fig=g3-lgb-foucault width=1.0}
Foucault's pendulum. (a) The angle by which the plane of the swing turns in one sidereal day, $360^\circ \sin v_0$, against the latitude $v_0$; the dot marks Paris, at $48.85^\circ$ north. Negative values mean a counterclockwise turn, in the southern hemisphere. (b) The hours for one full turn, $23.93/\lvert \sin v_0 \rvert$.
:::

## Holonomy by computer

The holonomy theorem can be tested by a program that moves a vector along a curve and compares the turn with the integral of $K$. A tangent field $\mathbf{w}$ along a curve $\boldsymbol{\alpha}(t)$ is parallel when $\mathbf{w}'$ is normal to the surface. Since $\mathbf{w} \cdot \mathbf{N} = 0$, the normal part of $\mathbf{w}'$ is $(\mathbf{w}' \cdot \mathbf{N})\mathbf{N} = -(\mathbf{w} \cdot \mathbf{N}')\mathbf{N}$, so a parallel field solves the linear equation
$$ \mathbf{w}' = -(\mathbf{w} \cdot \mathbf{N}')\,\mathbf{N} , $$ {#eq:lgb-transport-ode}
where $\mathbf{N}(t)$ is the unit normal at $\boldsymbol{\alpha}(t)$.

::: algorithm alg:lgb-holonomy (The holonomy of a closed curve)
Input: a chart $\mathbf{x}$, a closed curve given as pieces $t \mapsto (u(t), v(t))$, $0 \le t \le 1$, and a number $n$ of steps on each piece.

1. Start with $\mathbf{w} = \mathbf{x}_u/\lVert \mathbf{x}_u \rVert$ at the first point.
2. On each piece, take $n$ steps of the classical Runge-Kutta method for @eq:lgb-transport-ode, with $\mathbf{N}'$ from central differences. After each step, take away the normal part of $\mathbf{w}$ at the new point and restore its length.
3. Return the angle from the first vector $\mathbf{w}_0$ to the last vector $\mathbf{w}_1$, as $\operatorname{atan2}(\mathbf{N} \cdot (\mathbf{w}_0 \times \mathbf{w}_1), \ \mathbf{w}_0 \cdot \mathbf{w}_1)$.
:::

::: lean alg:lgb-holonomy
:::

```go file=examples/G3/holonomy/holonomy.go region=transport
// normal returns the unit normal x_u x x_v / |x_u x x_v| of x at the point c(t) of the piece c.
func normal(x surface.Patch, c Piece, t, h float64) Vec {
    u, v := c(t)
    n, _, _ := surface.Normal(x, u, v, h, 0)
    return n
}

// rate returns w' = -<w, N'> N at the parameter t of the piece c, the equation of a parallel field along a curve
// on a surface: the derivative of a parallel field is normal to the surface. N' comes from central differences
// with the step h.
func rate(x surface.Patch, c Piece, t float64, w Vec, h float64) Vec {
    n := normal(x, c, t, h)
    dn := normal(x, c, t+h, h).Sub(normal(x, c, t-h, h)).Scale(1 / (2 * h))
    return n.Scale(-w.Dot(dn))
}

// Transport moves the tangent vector w along the pieces of a closed curve on x, with n steps of the classical
// Runge-Kutta method on each piece. After each step it takes away the normal part of w and restores the length,
// which the exact solution keeps. It returns the vector at the end of the last piece.
func Transport(x surface.Patch, pieces []Piece, w Vec, n int, h float64) Vec {
    length := w.Norm()
    dt := 1 / float64(n)
    for _, c := range pieces {
        for i := 0; i < n; i++ {
            t := float64(i) * dt
            k1 := rate(x, c, t, w, h)
            k2 := rate(x, c, t+dt/2, w.Add(k1.Scale(dt/2)), h)
            k3 := rate(x, c, t+dt/2, w.Add(k2.Scale(dt/2)), h)
            k4 := rate(x, c, t+dt, w.Add(k3.Scale(dt)), h)
            w = w.Add(k1.Add(k2.Scale(2)).Add(k3.Scale(2)).Add(k4).Scale(dt / 6))
            nn := normal(x, c, t+dt, h)
            w = w.Sub(nn.Scale(w.Dot(nn)))
            w = w.Scale(length / w.Norm())
        }
    }
    return w
}

// Holonomy returns the angle in (-pi, pi] by which parallel transport along the closed curve turns the unit
// vector x_u/|x_u| at its start, measured in the tangent plane with the orientation of x_u x x_v.
func Holonomy(x surface.Patch, pieces []Piece, n int, h float64) float64 {
    u, v := pieces[0](0)
    xu, _ := surface.Partials(x, u, v, h)
    w0 := xu.Scale(1 / xu.Norm())
    w1 := Transport(x, pieces, w0, n, h)
    nn := normal(x, pieces[0], 0, h)
    return math.Atan2(nn.Dot(w0.Cross(w1)), w0.Dot(w1))
}
```

The tests run the algorithm on the latitudes of the unit sphere and on rectangles $[u_0, u_1] \times [v_0, v_1]$ in the chart $\mathbf{x}(u, v) = ((2 + \cos v)\cos u, \ (2 + \cos v)\sin u, \ \sin v)$ of a torus. There $K\,dA = \cos v\,du\,dv$, so the integral of $K$ over the image of the rectangle is $(u_1 - u_0)(\sin v_1 - \sin v_0)$. With $300$ steps on each side:

| rectangle | holonomy angle | $\iint K\,dA$ |
|:--|--:|--:|
| $[0, 1] \times [-0.5, 0.7]$ | $1.123643$ | $1.123643$ |
| $[0.3, 2.5] \times [1, 2.8]$ | $-1.114262$ | $-1.114262$ |
| $[1, 1.8] \times [2, 4]$ | $-1.332880$ | $-1.332880$ |
| $[0, 0.6] \times [-2, 2]$ | $1.091157$ | $1.091157$ |

The two columns agree to nine digits. The third rectangle lies on the inner half of the torus, where $K < 0$, and the vector turns clockwise. The second rectangle reaches a little into the outer half, and the fourth reaches over both halves.

::: check chk:lgb-holonomy
1. Find the holonomy angle of the boundary of the cap $z \ge \frac12$ of the unit sphere.
2. On a cylinder, a vector is moved around a circle $v = \text{const}$. By how much does it turn? Why does @thm:lgb-holonomy not apply?
3. Where on the Earth does a Foucault pendulum take two days for a full turn?
:::
