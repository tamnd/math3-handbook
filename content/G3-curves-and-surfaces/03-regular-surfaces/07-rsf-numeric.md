---
title: Surfaces by computer
---

A program sees a surface through a chart: a function that returns the point $\mathbf{x}(u, v)$. From such a function it can find the partial derivatives, the unit normal and the area element, test the chart for regularity, and cover a piece of the surface by triangles. This section does these four things. Chapters 4 to 8 and 11 extend the Go package `surface` that it builds.

## Normals and regularity

A central difference with the step $h$ gives $\mathbf{x}_u$ and $\mathbf{x}_v$ with an error of order $h^2$, as for curves in Chapter 1.

::: algorithm alg:rsf-surface (Normal, area element and regularity of a chart)
Input: a chart $\mathbf{x}$, a point $(u, v)$, a step $h$ and a tolerance $\epsilon$.

1. Compute $\mathbf{x}_u \approx (\mathbf{x}(u + h, v) - \mathbf{x}(u - h, v))/2h$ and $\mathbf{x}_v$ in the same way.
2. Compute $\mathbf{c} = \mathbf{x}_u \times \mathbf{x}_v$ and the area element $a = \lVert \mathbf{c} \rVert$.
3. If $a \le \epsilon$, report that the chart is not regular at $(u, v)$ to this tolerance. Otherwise return $\mathbf{c}/a$ and $a$.
4. To test a rectangle, run steps 1 and 2 on a grid of points and return the least $a$ and the point where it occurs.
:::

::: lean alg:rsf-surface
:::

```go file=examples/G3/surface/surface.go region=normal
// Partials returns central difference approximations of x_u and x_v at (u, v) with the step h. The errors are
// of order h^2.
func Partials(x Patch, u, v, h float64) (xu, xv Vec) {
    xu = x(u+h, v).Sub(x(u-h, v)).Scale(1 / (2 * h))
    xv = x(u, v+h).Sub(x(u, v-h)).Scale(1 / (2 * h))
    return xu, xv
}

// Normal returns the unit normal x_u x x_v / |x_u x x_v| at (u, v) and the area element |x_u x x_v|. The third
// result is false when the area element is at most eps, so that x is not regular there to this tolerance.
func Normal(x Patch, u, v, h, eps float64) (Vec, float64, bool) {
    xu, xv := Partials(x, u, v, h)
    c := xu.Cross(xv)
    a := c.Norm()
    if a <= eps {
        return Vec{}, a, false
    }
    return c.Scale(1 / a), a, true
}
```

A grid test cannot prove regularity, since $a$ could vanish between the grid points. It finds the places where a chart is close to singular, and it checks the formulas of this chapter. For the sphere chart by longitude and latitude, the tests get $\mathbf{N} = \mathbf{p}$ and $a = \cos v$ to $10^{-8}$, and the third result is false at the poles. For the torus with $A = 2$ and $R = 0.8$ the least area element on a $60 \times 60$ grid is $R(A - R) = 0.96$, on the inner circle $v = \pi$, as @prop:rsf-revolution says.

Regularity does not give a one to one chart. The [Enneper surface]{.idx}
$$ \mathbf{x}(u, v) = \Big( u - \frac{u^3}{3} + uv^2, \ v - \frac{v^3}{3} + vu^2, \ u^2 - v^2 \Big) $$ {#eq:rsf-enneper}
has the area element $(1 + u^2 + v^2)^2 \ge 1$, and the test finds the least value $1$ at the origin. But on large squares it meets itself. The function `MinSeparation` of the package finds the least distance between the images of two grid points whose parameters are at least $0.5$ apart. It is $0.49$ on $[-1, 1]^2$ and $0.005$ on $[-2.5, 2.5]^2$. @exr:rsf-enneper finds where the self-intersection starts.

## Meshes and area

A [triangle mesh]{.idx} of a chart samples it on a grid, cuts each cell along a diagonal and keeps the triangles. Its area approximates the area of the piece of the surface.

::: algorithm alg:rsf-mesh (Triangle mesh and its area)
Input: a chart $\mathbf{x}$, a rectangle $[u_0, u_1] \times [v_0, v_1]$ and numbers $n_u$, $n_v$.

1. Let $\mathbf{p}_{ij} = \mathbf{x}(u_i, v_j)$ on the grid of $(n_u + 1)(n_v + 1)$ equally spaced points.
2. Cut each cell into the triangles $\mathbf{p}_{ij}\mathbf{p}_{i+1,j}\mathbf{p}_{i+1,j+1}$ and $\mathbf{p}_{ij}\mathbf{p}_{i+1,j+1}\mathbf{p}_{i,j+1}$.
3. Return the sum of the triangle areas $\tfrac12 \lVert (\mathbf{b} - \mathbf{a}) \times (\mathbf{c} - \mathbf{a}) \rVert$.
:::

::: lean alg:rsf-mesh
:::

```go file=examples/G3/surface/surface.go region=mesh
// Mesh is a grid of points of a patch: P[i][j] = x(u_i, v_j) with u_i and v_j equally spaced.
type Mesh struct {
    P [][]Vec
}

// Grid samples x on the grid of (nu+1)(nv+1) points of the rectangle [u0, u1] x [v0, v1].
func Grid(x Patch, u0, u1, v0, v1 float64, nu, nv int) Mesh {
    p := make([][]Vec, nu+1)
    for i := range p {
        u := u0 + (u1-u0)*float64(i)/float64(nu)
        p[i] = make([]Vec, nv+1)
        for j := range p[i] {
            p[i][j] = x(u, v0+(v1-v0)*float64(j)/float64(nv))
        }
    }
    return Mesh{P: p}
}

// triangle returns the area of the triangle a, b, c.
func triangle(a, b, c Vec) float64 {
    return b.Sub(a).Cross(c.Sub(a)).Norm() / 2
}

// Area returns the area of the mesh: each cell of the grid is cut along a diagonal into two triangles, and the
// areas of the triangles are added.
func (m Mesh) Area() float64 {
    s := 0.0
    for i := 0; i+1 < len(m.P); i++ {
        for j := 0; j+1 < len(m.P[i]); j++ {
            a, b, c, d := m.P[i][j], m.P[i+1][j], m.P[i+1][j+1], m.P[i][j+1]
            s += triangle(a, b, c) + triangle(a, c, d)
        }
    }
    return s
}
```

@fig:rsf-mesh shows such a mesh on the sphere. With $2n \times n$ cells in longitude and latitude the error of the sphere's area $4\pi$ is $4.13 \cdot 10^{-2}$, $1.03 \cdot 10^{-2}$, $2.58 \cdot 10^{-3}$ and $6.46 \cdot 10^{-4}$ for $n = 25, 50, 100, 200$. Each doubling divides it by $4$, so the error is of order $1/n^2$. The torus with $A = 2$, $R = 0.8$ on a $200 \times 100$ grid gives $63.1486$, against the exact $4\pi^2AR = 63.1655$.

::: figure fig:rsf-mesh {fig=g3-rsf-mesh width=1.0}
Left: a mesh of the sphere with $16 \times 8$ cells cut into triangles. Right: the error of the mesh area against $n$, on logarithmic axes, with a dashed line of slope $-2$.
:::

The grid must stay a good grid. The Schwarz lantern of N2 (@prop:schwarz-lantern) puts its vertices on a cylinder. When the circles come closer much faster than the points on each circle, as for $L(m, m^3)$, the triangles fold and the area tends to infinity. In @alg:rsf-mesh each triangle has two sides along coordinate curves, of lengths of order $1/n$, and the angle between them tends to the angle between $\mathbf{x}_u$ and $\mathbf{x}_v$. This keeps the triangles close to the tangent planes.

::: check chk:rsf-numeric
1. Why does a grid test with $a > 0$ at each grid point not prove that a chart is regular?
2. The error of the sphere's area is of order $1/n^2$. How many cells give an error below $10^{-6}$?
:::
