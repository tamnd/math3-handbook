---
title: Computing comparisons
---

We test the theorems on an ellipsoid, where the curvature is not constant. For a hinge we need two geodesics from one point, which is an initial value problem, and the distance of their ends, which is a boundary value problem. We solve the second one by shooting.

::: algorithm alg:rtop-hinge (A hinge on a surface)
Input: a surface $F = 0$ in $\mathbb{R}^3$, a point $p$, a direction $u$, the sides $a$, $b$, the angle $\alpha$ and a step $h$.

1. Follow the geodesics from $p$ with the directions $u$ and $\cos\alpha \, u + \sin\alpha \, Ju$ for the times $a$ and $b$, by a method of order $4$ with steps of at most $h$. Here $Ju$ is $u$ after a quarter turn. The ends are $x$ and $y$.
2. Start with the direction $v$ and the length $t$ of the chord from $x$ to $y$.
3. Follow the geodesic from $x$ with the direction $v$ for the time $t$, with the solution $j$ of $j'' + Kj = 0$, $j(0) = 0$, $j'(0) = 1$. By @prop:jac-dexp a turn of $v$ by $\beta$ moves the end by $\beta j(t)$ to the side, up to $O(\beta^2)$. Correct $t$ and $v$ by Newton's method, and repeat this step until the end is $y$.
:::

```go file=examples/G8/comparison/hinge.go region=hinge

// Shoot looks for a geodesic from x to y by Newton's method, from the unit vector v at x and the length t. The
// derivative of the end is the velocity for t, and j times the normal vector for the angle of v.
func (s Surface) Shoot(x, y, v [3]float64, t, h float64) (float64, [3]float64, bool) {
    for range 30 {
        q := s.flow(x, v, t, h)
        d := add(y, -1, q.x)
        along, across := dot(d, q.v), dot(d, s.turn(q.x, q.v))/q.j
        if math.Abs(along)+math.Abs(across) < 1e-11 {
            return t, v, dot(d, d) < 1e-10
        }
        a := max(-0.5, min(0.5, across))
        v = s.tangent(x, add(add([3]float64{}, math.Cos(a), v), math.Sin(a), s.turn(x, v)))
        t = max(t/2, t+max(-0.5, min(0.5, along)))
    }
    return 0, v, false
}

// Hinge returns the ends x and y of the geodesics from p with the lengths a, b. The first has the direction u, and
// the angle at p is g. The last result is the length of a geodesic from x to y, which starts near the chord.
func (s Surface) Hinge(p, u [3]float64, a, b, g, h float64) (x, y [3]float64, d float64, ok bool) {
    u = s.tangent(p, u)
    w := add(add([3]float64{}, math.Cos(g), u), math.Sin(g), s.turn(p, u))
    x, y = s.flow(p, u, a, h).x, s.flow(p, w, b, h).x
    c := add(y, -1, x)
    d, _, ok = s.Shoot(x, y, s.tangent(x, c), math.Sqrt(dot(c, c)), h)
    return x, y, d, ok
}
```

Shooting finds a geodesic from $x$ to $y$, but is it a shortest one? On the ellipsoid with the half axes $1$, $1.2$, $1.5$ the largest curvature is $1.5625$, so the injectivity radius is at least $\frac{\pi}{1.25} = 2.5133$ by @thm:rtop-klingenberg. If $a + b < 2.5133$, then $d(x, y) < 2.5133$. And a geodesic from $x$ that is shorter than $2.5133$ is the only shortest one to its end.

::: example ex:rtop-ellipsoid (A hinge on an ellipsoid)
Take the point $p = (0.7821, 0.5127, 0.6804)$ with $K(p) = 0.44812$, and the hinge with the sides $1$, $1$ and the angle $60°$ whose first side starts towards the pole $(0, 0, 1.5)$. With $h = 0.01$ the program finds the triangle of @fig:rtop-toponogov. The table compares it with the models for the least and the largest curvature. In each line the true value lies between the two models. For the least curvature this is Toponogov's theorem. For the largest it is @cor:rtop-ball.

| | $k = 0.30864$ | ellipsoid | $k = 1.5625$ |
| --- | --- | --- | --- |
| end distance of the hinge | $0.96071$ | $0.92143$ | $0.79102$ |
| angle at $p$ of the triangle | $57.37°$ | $60°$ | $70.04°$ |
| angle at $x$ | $65.07°$ | $69.60°$ | $77.54°$ |
| angle at $y$ | $65.07°$ | $68.15°$ | $77.54°$ |
:::

::: check chk:rtop-computing
1. In step 3, why is $j(t) \ne 0$ for $a + b < 2.5133$?
2. The model triangles in the table have the same sides as the true one. Why are two of their angles equal?
3. Take a hinge with long sides on the ellipsoid. What can go wrong with step 3?
:::
