---
title: Exact counts
---

A computer has a surface as a list of triangles. Is a given point inside? The parity of the crossings with a ray answers, but a ray through an edge or a corner spoils the count. This section makes the count exact and shows how to avoid the bad rays without a search.

## A point and a mesh

A *mesh* is a finite list of triangles in $\mathbb{R}^3$, whose corners are not on one line. It is *closed* if each edge belongs to an even number of triangles. Edges count as equal only if both have the same two ends. Triangles may cross each other. Let $\mathbf{y}$ be a point on no triangle. We call a direction $\mathbf{v}$ *good* for $\mathbf{y}$ if the ray $\mathbf{y} + s\mathbf{v}$, $s > 0$, meets no edge. The bad directions lie on finitely many planes through $\mathbf{0}$.

::: proposition prop:mint-mesh (Good rays agree) {lean="none: Mathlib has no triangle meshes"}
Let $\mathbf{y}$ lie on no triangle of a closed mesh.

1. The number of triangles that a ray from $\mathbf{y}$ in a good direction meets has the same parity for all good directions.
2. Let the mesh come from a continuous map $f \colon X \to \mathbb{R}^3$ of a compact surface $X$ without boundary, with a smooth triangulation, such that $f$ is affine on each triangle of $X$. Then this parity is $W_2(f, \mathbf{y})$.
:::

::: proof
1. Let $\mathbf{v}_0$ and $\mathbf{v}_1$ be good. For a direction $\mathbf{w}$ let $E_i$ be the plane through $\mathbf{y}$ with the directions $\mathbf{v}_i$ and $\mathbf{w}$, for $i = 0, 1$. Almost every $\mathbf{w}$ is good and has a second property: $E_i$ contains no corner of the mesh, except corners on the line $\mathbf{y} + \mathbb{R}\mathbf{v}_i$. Those lie behind $\mathbf{y}$, since $\mathbf{v}_i$ is good. Turn the ray in $E_i$ from $\mathbf{v}_i$ to $\mathbf{w}$ through the angle less than $\pi$. It meets no corner. It meets an edge only at single moments, and there the edge goes through the plane $E_i$.

Consider such a moment and a triangle $T$ that has one of the edges on the ray. If the plane of $T$ does not contain $\mathbf{y}$, then $T \cap E_i$ is a segment that begins at the edge and leaves the ray to one side. So $T$ is met on one side of the moment and not on the other, and it has one edge on the ray. If the plane of $T$ contains $\mathbf{y}$, then $T \cap E_i$ lies on the ray and joins two edges of $T$, and the rays before and after miss $T$. So modulo $2$ the change is the number of pairs of an edge on the ray and a triangle with this edge. This number is even, because the mesh is closed.

2. Let $\mathbf{v}$ be good. Over the ray, $f$ is affine near each point and transverse to the ray, since a triangle whose plane contains the ray is not met. So the direction $u$ of @def:mint-winding-number is smooth near $u^{-1}(\mathbf{v})$ and regular there, and the number of points is the number of triangles met.
:::

The set where the parity is $1$ is the *inside* of a closed mesh. @fig:mint-ray shows a good and a bad ray for a polygon in the plane.

::: figure fig:mint-ray {fig=g9-mint-ray width=0.8}
A polygon and a point $\mathbf{y}$ inside. The good ray meets three edges. The horizontal ray goes through two corners, and a count of the closed edges that it meets gives a wrong parity. The dashed ray is the push of the horizontal ray by a small angle.
:::

How do we find a good direction? Take $\mathbf{v}(\varepsilon) = (1, \varepsilon, \varepsilon^2)$. An edge with the ends $\mathbf{y} + \mathbf{a}$ and $\mathbf{y} + \mathbf{b}$ can spoil the ray only if $\det(\mathbf{a}, \mathbf{b}, \mathbf{v}(\varepsilon)) = 0$. With $\mathbf{n} = \mathbf{a} \times \mathbf{b}$ this determinant is
$$ \det(\mathbf{a}, \mathbf{b}, \mathbf{v}(\varepsilon)) = n_0 + n_1\varepsilon + n_2\varepsilon^2 . $$ {#eq:mint-push}
If $\mathbf{n} \neq \mathbf{0}$, it is not $0$ for all small $\varepsilon > 0$, and its sign is the sign of the first $n_i$ that is not $0$. If $\mathbf{n} = \mathbf{0}$, the edge lies on a line through $\mathbf{y}$, and for small $\varepsilon > 0$ the ray is not on this line. So $\mathbf{v}(\varepsilon)$ is good for all small $\varepsilon > 0$, and we never need a value of $\varepsilon$.

::: algorithm alg:mint-ray-parity (Is the point inside?)
Input: a closed mesh and a point $\mathbf{y}$, all coordinates integers.

1. For each triangle move $\mathbf{y}$ to $\mathbf{0}$. Let $\mathbf{a}, \mathbf{b}, \mathbf{c}$ be the corners. If $\mathbf{0}$ lies in the triangle, stop: the point is on the mesh.
2. Let $d$ be the sign of $\det(\mathbf{a}, \mathbf{b}, \mathbf{c})$. If $d = 0$, the triangle is not crossed.
3. Compute the signs of @eq:mint-push for $(\mathbf{a}, \mathbf{b})$, $(\mathbf{b}, \mathbf{c})$ and $(\mathbf{c}, \mathbf{a})$. The triangle is crossed exactly if all three are $d$.
4. The point is inside exactly if the number of crossed triangles is odd.
:::

Step 3 is Cramer's rule. If $d \neq 0$ and $\mathbf{v} = \alpha\mathbf{a} + \beta\mathbf{b} + \gamma\mathbf{c}$, then $\det(\mathbf{a}, \mathbf{b}, \mathbf{v}) = \gamma\det(\mathbf{a}, \mathbf{b}, \mathbf{c})$, and so on, and the ray meets the triangle exactly if $\alpha, \beta, \gamma > 0$. The time is linear in the number of triangles. With coordinates up to $2^{19}$ the differences are at most $2^{20}$ and the determinants at most $6 \cdot 2^{60} < 2^{63}$, so integers of 64 bits are enough and nothing is rounded.

```go file=examples/G9/intersection/mesh.go region=ray
// side returns the sign of det(a, b, v) for the direction v = (1, e, e*e),
// for all small e > 0. With n = a x b the determinant is n0 + n1 e + n2 e e,
// so the first coordinate of n that is not 0 decides.
func side(a, b Vec) int {
    for _, x := range a.cross(b) {
        if x != 0 {
            return sign(x)
        }
    }
    return 0
}

// crossed reports whether the ray from the origin in the direction
// (1, e, e*e) crosses the triangle abc, for all small e > 0.
func crossed(a, b, c Vec) bool {
    d := sign(a.cross(b).dot(c))
    return d != 0 && side(a, b) == d && side(b, c) == d && side(c, a) == d
}

// Inside returns the number modulo 2 of the triangles that the ray from y
// crosses. For a closed mesh this is the winding number modulo 2 at y.
func (m Mesh) Inside(y Vec) (bool, error) {
    odd := false
    for _, t := range m {
        if !(y.fits() && t[0].fits() && t[1].fits() && t[2].fits()) {
            return false, ErrSize
        }
        a, b, c := t[0].sub(y), t[1].sub(y), t[2].sub(y)
        if onTriangle(a, b, c) {
            return false, ErrOnMesh
        }
        if crossed(a, b, c) {
            odd = !odd
        }
    }
    return odd, nil
}
```

The test compares the program with the exact answer for a cube and for a square ring of eight cubes, which is a torus, at $1000$ points. The coordinates are small integers, so many rays in the direction $(1, 0, 0)$ go through edges and corners.

## Two loops on the torus

The same push decides the crossings of two closed polygons on $T^2 = \mathbb{R}^2/\mathbb{Z}^2$.

::: algorithm alg:mint-torus-parity (Crossings on the torus)
Input: two closed polygons $P$ and $Q$ on the torus, given by corners in the plane, where the last corner is the first one plus the class $(a, b)$ or $(c, d)$.

1. For each side of $P$ and each side of $Q$ list the shifts by $\mathbb{Z}^2$ for which the two can meet.
2. Push the side of $Q$ by $(\varepsilon, \varepsilon^2)$. Count a crossing if the ends of each side lie on different sides of the line through the other one, for all small $\varepsilon > 0$.
3. The parity of the count is $I_2(P, Q)$.
:::

For small $\varepsilon > 0$ no corner of one polygon lies on the other one after the push, so all crossings are transverse. A polygon is a smooth map after a new parametrization that slows down to a stop at each corner, and the push is a homotopy. So the count has the parity of @eq:mint-two-maps, and by @prop:mint-torus-loops this is $ad - bc$ modulo $2$.

```go file=examples/G9/intersection/torus.go region=torus
// turn returns the sign of det(d, w + k t) for t = (e, e*e) and all small
// e > 0. The determinant is d0 w1 - d1 w0 - k d1 e + k d0 e e.
func turn(d, w Point, k int64) int {
    for _, x := range []int64{d[0]*w[1] - d[1]*w[0], -k * d[1], k * d[0]} {
        if x != 0 {
            return sign(x)
        }
    }
    return 0
}

// meet reports whether the segment pq crosses the segment rs, moved by
// (e, e*e), for all small e > 0.
func meet(p, q, r, s Point) bool {
    d, f := minus(q, p), minus(s, r)
    return turn(d, minus(r, p), 1) != turn(d, minus(s, p), 1) &&
        turn(f, minus(p, r), -1) != turn(f, minus(q, r), -1)
}
```

The test counts the crossings of straight loops of the four classes of @ex:mint-torus and finds $1, 1, 1, 1, 2, 1$, the numbers of the table. For $200$ pairs of random closed polygons the counts are larger, and the parity is that of $ad - bc$ each time, as @prop:mint-torus-loops says.

::: check chk:mint-computing
1. What does @alg:mint-ray-parity answer for a cube without its top face?
2. Two equal cubes are in the same mesh list. Which points are inside?
3. Compute the sign of @eq:mint-push for $\mathbf{a} = (1, 0, 0)$ and $\mathbf{b} = (2, 0, 1)$.
:::
