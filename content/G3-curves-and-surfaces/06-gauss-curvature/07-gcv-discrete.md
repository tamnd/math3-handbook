---
title: Curvature of a mesh
---

A computer stores a surface as a mesh of triangles: a list of vertices $\mathbf{x}_i$ in $\mathbb{R}^3$ and a list of triangles, each given by three vertices. A mesh is not smooth. Its normal is constant on each triangle and jumps across the edges, so its shape operator is $0$ inside the triangles and is not defined on the edges. Its curvature sits on the edges and at the vertices, and we must measure it there.

## The angle defect

Around an interior vertex $\mathbf{x}_i$ lie triangles with the angles $\theta_1, \ldots, \theta_m$ at $\mathbf{x}_i$. If the mesh is flat near $\mathbf{x}_i$, the angles add up to $2\pi$.

::: definition def:gcv-angle-defect (Angle defect)
The **angle defect** of a mesh at the vertex $\mathbf{x}_i$ is $D_i = 2\pi - (\theta_1 + \cdots + \theta_m)$. Let $A_i$ be a third of the total area of the triangles at $\mathbf{x}_i$. The quotient $D_i/A_i$ is the discrete Gauss curvature at $\mathbf{x}_i$.
:::

::: lean def:gcv-angle-defect
:::

Cut the triangles at $\mathbf{x}_i$ along one edge and lay them flat in the plane, each with its own side lengths, as in @fig:gcv-angle-defect. If $D_i > 0$ they leave a gap, and the vertex is the top of a cone. If $D_i < 0$ they overlap, and the vertex is a saddle. If $D_i = 0$ they close up, and the triangles can be laid flat without stretching.

::: figure fig:gcv-angle-defect {fig=g3-gcv-angle-defect width=0.85}
Left: a vertex of a mesh with five triangles around it. Right: the five triangles cut along one edge and laid flat with their side lengths kept. The angles at the vertex add up to $2\pi - D_i$, and the gap is the angle defect $D_i \approx 1.26$.
:::

At a convex vertex the angle defect is a total curvature, as in @thm:gcv-area-ratio. The unit normals of the planes that touch the mesh at $\mathbf{x}_i$ from outside fill a polygon on $S^2$. Its corners are the normals of the triangles, and its angle at the normal of a triangle is $\pi - \theta_j$. The area of a spherical polygon with $m$ corners is the sum of its angles minus $(m - 2)\pi$, a formula of Girard. So the area of this polygon is $\sum (\pi - \theta_j) - (m - 2)\pi = D_i$.

A corner of a cube has three right angles, so its angle defect is $\pi/2$. The eight corners give $4\pi$, the total curvature of a sphere. The tests of @alg:gcv-discrete check this, and they also find that the defects of each mesh of the torus add up to $0$, the total curvature of the torus. Chapter 10 explains both sums.

## The cotangent formula

The mean curvature of a surface tells how its area changes when it moves along the normals (@thm:gcv-steiner). On a mesh we move one vertex and watch the area of the triangles around it.

::: proposition prop:gcv-cotangent (The gradient of the area)
Let $\mathbf{x}_i$ be an interior vertex of a mesh, and let $A$ be the total area of the triangles at $\mathbf{x}_i$, as a function of $\mathbf{x}_i$ with the other vertices fixed. For each edge from $\mathbf{x}_i$ to $\mathbf{x}_j$, let $\alpha_{ij}$ and $\beta_{ij}$ be the angles opposite to it in the two triangles that contain it. Then
$$ \nabla_{\mathbf{x}_i} A = \frac{1}{2}\sum_j \big( \cot\alpha_{ij} + \cot\beta_{ij} \big) (\mathbf{x}_i - \mathbf{x}_j) . $$ {#eq:gcv-cotangent}
:::

::: proof
Take one triangle $\mathbf{x}_i\mathbf{x}_j\mathbf{x}_k$, with the angles $\theta_j$ at $\mathbf{x}_j$ and $\theta_k$ at $\mathbf{x}_k$. Its area is half the base $b = \lVert \mathbf{x}_k - \mathbf{x}_j \rVert$ times the height $h$, the distance from $\mathbf{x}_i$ to the line through $\mathbf{x}_j$ and $\mathbf{x}_k$. A motion of $\mathbf{x}_i$ along this line or out of the plane of the triangle does not change $h$ to first order. So the gradient is $\frac{b}{2h}(\mathbf{x}_i - \mathbf{f})$, where $\mathbf{f}$ is the foot of the altitude from $\mathbf{x}_i$.

The foot divides the base into the signed lengths $h\cot\theta_j$ from $\mathbf{x}_j$ and $h\cot\theta_k$ from $\mathbf{x}_k$. So $b = h(\cot\theta_j + \cot\theta_k)$ and
$$ \mathbf{f} = \frac{\cot\theta_k\,\mathbf{x}_j + \cot\theta_j\,\mathbf{x}_k}{\cot\theta_j + \cot\theta_k} . $$
Then the gradient is $\frac12(\cot\theta_j + \cot\theta_k)(\mathbf{x}_i - \mathbf{f}) = \frac12\big( \cot\theta_k(\mathbf{x}_i - \mathbf{x}_j) + \cot\theta_j(\mathbf{x}_i - \mathbf{x}_k) \big)$. The angle $\theta_k$ is opposite to the edge $\mathbf{x}_i\mathbf{x}_j$. Add over the triangles: each edge from $\mathbf{x}_i$ lies in two of them, with the opposite angles $\alpha_{ij}$ and $\beta_{ij}$.
:::

Let $\mathbf{L}_i = -\nabla_{\mathbf{x}_i} A = \frac12\sum_j (\cot\alpha_{ij} + \cot\beta_{ij})(\mathbf{x}_j - \mathbf{x}_i)$. On a smooth surface, the proof of @thm:gcv-steiner shows that a small piece of the area $A_i$ about a point, moved by the distance $t$ along its normals, changes its area by about $-2HA_i\,t$. On the mesh, a move of $\mathbf{x}_i$ by $t\,\mathbf{N}_i$, with a unit normal $\mathbf{N}_i$ at the vertex, changes the area by about $-t\,\langle \mathbf{L}_i, \mathbf{N}_i \rangle$. So $\langle \mathbf{L}_i, \mathbf{N}_i \rangle/(2A_i)$ is the **discrete mean curvature**, and $\mathbf{L}_i/A_i$ is a discrete form of the vector $2H\mathbf{N}$. On a flat star of triangles $\mathbf{L}_i = \mathbf{0}$. A move of $\mathbf{x}_i$ in the plane keeps the area of the outer polygon, and a move out of the plane does not change the area to first order.

## Curvatures by computer

::: algorithm alg:gcv-discrete (Discrete curvatures of a mesh)
Input: a closed mesh, with the vertices $\mathbf{x}_i$ and the triangles.

1. Set $D_i = 2\pi$, $A_i = 0$ and $\mathbf{L}_i = \mathbf{0}$ for each vertex.
2. For each triangle and each of its three corners $\mathbf{x}_l$, with the opposite edge $\mathbf{x}_i\mathbf{x}_j$: find the angle $\theta$ at $\mathbf{x}_l$ and its cotangent. Subtract $\theta$ from $D_l$, add a third of the area of the triangle to $A_l$, add $\frac12\cot\theta\,(\mathbf{x}_j - \mathbf{x}_i)$ to $\mathbf{L}_i$ and subtract it from $\mathbf{L}_j$.
3. Return $A_i$, $D_i$ and $\mathbf{L}_i$. Then $D_i/A_i$ approximates $K$, and $\langle \mathbf{L}_i, \mathbf{N}_i \rangle/(2A_i)$ approximates $H$.
:::

::: lean alg:gcv-discrete
:::

Each angle is found with `atan2` of the norm of a cross product and a dot product, which is accurate for small and for large angles.

```go file=examples/G3/mesh/mesh.go region=mesh
// Mesh is a triangle mesh: the vertices V and the triangles T, each a triple of indices into V. On a closed
// mesh every edge lies in exactly two triangles.
type Mesh struct {
    V []Vec
    T [][3]int
}

// angle returns the angle at a of the triangle a, b, c, and its cotangent.
func angle(a, b, c Vec) (theta, cot float64) {
    p, q := b.Sub(a), c.Sub(a)
    cos, sin := p.Dot(q), p.Cross(q).Norm()
    return math.Atan2(sin, cos), cos / sin
}
```

```go file=examples/G3/mesh/mesh.go region=discrete
// Curvatures returns, at each vertex i, the barycentric area A_i (a third of the areas of the triangles at i),
// the angle defect D_i = 2 pi minus the sum of the angles at i, and the cotangent vector
// L_i = (1/2) sum_j (cot alpha_ij + cot beta_ij) (x_j - x_i), where alpha_ij and beta_ij are the angles opposite
// the edge ij. D_i / A_i approximates K, and L_i / A_i approximates 2 H N.
func (m Mesh) Curvatures() (area, defect []float64, lap []Vec) {
    n := len(m.V)
    area, defect, lap = make([]float64, n), make([]float64, n), make([]Vec, n)
    for i := range defect {
        defect[i] = 2 * math.Pi
    }
    for _, t := range m.T {
        x := [3]Vec{m.V[t[0]], m.V[t[1]], m.V[t[2]]}
        a := x[1].Sub(x[0]).Cross(x[2].Sub(x[0])).Norm() / 2
        for k := 0; k < 3; k++ {
            i, j, l := k, (k+1)%3, (k+2)%3
            theta, cot := angle(x[l], x[i], x[j]) // the angle at l, opposite the edge ij
            defect[t[l]] -= theta
            area[t[l]] += a / 3
            d := x[j].Sub(x[i]).Scale(cot / 2)
            lap[t[i]] = lap[t[i]].Add(d)
            lap[t[j]] = lap[t[j]].Sub(d)
        }
    }
    return area, defect, lap
}
```

The tests of the package build meshes of the torus with $A = 2$ and $R = 0.8$ on grids of $n \times n/2$ points in $(u, v)$, and compare $D_i/A_i$ and $\langle \mathbf{L}_i, \mathbf{N}_i \rangle/(2A_i)$ with @eq:gcv-torus. When all the diagonals of the grid squares run the same way, each vertex has six triangles, and the largest errors are these.

| $n$ | error in $K$ | error in $H$ |
|---:|---:|---:|
| 16 | 0.060 | 0.024 |
| 32 | 0.0171 | 0.00674 |
| 64 | 0.00441 | 0.00173 |
| 128 | 0.00111 | 0.000437 |

Each error falls by a factor near $4$ when $n$ doubles, so it is of order $1/n^2$. When the diagonals alternate like the squares of a chessboard, the vertices have four or eight triangles, and the errors stay near $0.52$ for $K$ and $0.4$ for $H$ for all $n$. @fig:gcv-convergence shows both cases.

::: figure fig:gcv-convergence {fig=g3-gcv-convergence width=0.7}
The largest errors of the discrete curvatures on meshes of the torus against the number $n$ of grid steps, on logarithmic scales. Filled dots: all diagonals the same way. Hollow dots: alternating diagonals. Solid lines: the error in $K$; dashed lines: the error in $H$.
:::

So the discrete curvatures converge only on meshes whose triangles are arranged in a regular way. On the alternating meshes the error comes from the shape of the star of each vertex, and this shape does not change when the mesh gets finer. The sum of the angle defects, however, is $0$ on every mesh of the torus. A mesh keeps the total curvature exactly, even where it loses the curvature at each point.

::: check chk:gcv-discrete
1. Find the angle defect at a vertex of a regular octahedron, and the sum over its six vertices.
2. Six equilateral triangles meet at a vertex in a plane. Show that $D_i = 0$ and $\mathbf{L}_i = \mathbf{0}$.
:::
