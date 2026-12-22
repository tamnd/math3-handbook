---
title: The order of finite elements
---

## The second order in the mean square

@thm:ewk-fem bounds the error of linear finite elements in the energy norm by $C h \lVert D^2 u \rVert$, if $u \in H^2(U)$. Now we know when this is so. The table in @ex:ewk-square showed that the values themselves converge faster, with the order $h^2$. The reason is a second use of regularity, for another equation.

::: theorem thm:edq-l2-error (Errors in a convex polygon)
Let $U \subset \mathbb{R}^2$ be a convex polygon with a triangulation $\mathcal{T}$ of the mesh size $h$ and with all angles at least $\theta_0$. Let $f \in L^2(U)$, let $u \in H_0^1(U)$ be the weak solution of $-\Delta u = f$, and let $u_\mathcal{T} \in V_\mathcal{T}$ be its finite element approximation. Then
$$ \lVert \nabla (u - u_\mathcal{T}) \rVert \le C h \, \lVert f \rVert , \qquad \lVert u - u_\mathcal{T} \rVert \le C^2 h^2 \, \lVert f \rVert , $$ {#eq:edq-l2-error}
where $C$ depends only on $\theta_0$.
:::

::: proof
*The energy.* By @thm:edq-convex $\lVert D^2 u \rVert \le \lVert f \rVert$. Put this into part 2 of @thm:ewk-fem.

*The mean square.* Let $e = u - u_\mathcal{T}$, and let $z \in H_0^1(U)$ be the weak solution of $-\Delta z = e$. We test this equation with $e$ itself:
$$ \lVert e \rVert^2 = \int_U \nabla z \cdot \nabla e \, dx = \int_U \nabla (z - z_\mathcal{T}) \cdot \nabla e \, dx \le \lVert \nabla (z - z_\mathcal{T}) \rVert \, \lVert \nabla e \rVert . $$ {#eq:edq-duality}
Here $z_\mathcal{T} \in V_\mathcal{T}$ is the approximation of $z$, and we may subtract it because $\nabla e$ is orthogonal to $\nabla v$ for all $v \in V_\mathcal{T}$. The first part, applied to $z$ with the right side $e$, bounds the first factor by $C h \lVert e \rVert$. The second factor is at most $C h \lVert f \rVert$. Divide by $\lVert e \rVert$.
:::

This trick is the **Aubin-Nitsche duality**: the error becomes the right side of a new problem, and the regularity of the new solution gives one more factor $h$. The program never computes $z$. It appears only in the proof.

## In a domain with a corner

Let $U$ be the L-shaped domain, the square $(-1, 1)^2$ without its lower right quarter $[0, 1) \times (-1, 0]$. Its inner corner is at $0$. We take the corner function $s$ with $\omega = \frac{3\pi}{2}$ and $\alpha = \frac23$ as the exact solution: it is harmonic in $U$, and we prescribe its own values on $\partial U$. So all errors can be computed.

*A bound from below.* Let $T$ be a triangle of the mesh with a vertex at the corner, of the diameter $h$. A linear function cannot follow $s$ on $T$. By scaling $x = hy$ the least value of $\int_T |\nabla (s - l)|^2 \, dx$ over all linear functions $l$ is $c h^{2\alpha}$. The factor $c > 0$ depends only on the form and the position of the triangle $\frac1h T$. So the energy error is at least of the order $h^\alpha$, whatever the method does in the rest of the domain.

*A bound from above.* On a triangle of the size $h$ at the distance $r \ge h$ from the corner the gradient of the interpolation error is at most $C h |D^2 s|$, that is, $C h r^{\alpha - 2}$. The sum of the squares is at most
$$ C h^2 \int_h^2 r^{2\alpha - 4} \, r \, dr \le C h^2 \, h^{2\alpha - 2} = C h^{2\alpha} . $$ {#eq:edq-mesh-sum}
The triangles at the corner contribute at most $C h^{2\alpha}$ too, by scaling. So the order in the energy norm is $h^{2/3}$. In @eq:edq-duality both factors have this order now, because $z$ has the same corner function in it. This explains the order $h^{4/3}$ in $L^2$, which the program shows.

## Smaller triangles at the corner

The integral in @eq:edq-mesh-sum shows the cure: near the corner we need smaller triangles. Let the vertices of a uniform mesh move toward the corner. A vertex at the distance $d$ goes to the distance $d^g$ on the same ray, with a number $g > 1$. The size of the triangles at the distance $r = d^g$ is then about $g h d^{g-1} = g h r^{1 - 1/g}$. With this size in place of $h$ the sum of the squares is at most
$$ C h^2 \int_0^2 r^{2 - 2/g} \, r^{2\alpha - 4} \, r \, dr , $$ {#eq:edq-graded}
and this is finite exactly for $\alpha > \frac1g$. So $g > \frac32$ is enough for the L-shaped domain, and $g = 2$ is a good choice (@fig:edq-lshape). The number of triangles does not change, and for a fixed $g$ the angles stay away from $0$. In our meshes with $g = 2$ the smallest angle is about $15$ degrees.

::: figure fig:edq-lshape {fig=n11-edq-lshape width=0.95}
Two meshes of the L-shaped domain with the same number of triangles. (a) The uniform mesh with $h = \frac18$ on the sides. (b) The graded mesh with $g = 2$. At the corner the sides have the length $\frac1{64}$, and at the outer boundary they are almost twice as long as before.
:::

::: algorithm alg:edq-lshape (Finite elements on a graded mesh)
Input: a uniform triangulation of the L-shaped domain, a number $g \ge 1$, and the boundary values $s$. Output: the values at the vertices of the finite element solution of $\Delta u = 0$. Move the vertices with `Graded`. Start with the values of $s$ at all vertices, and correct them inside by the method of conjugate gradients, as in @alg:ewk-fem.
:::

```go file=examples/N11/regularity/regularity.go region=graded
// Graded moves the vertices of a mesh toward the corner 0: a vertex at the
// distance d in the maximum norm moves on its ray to the distance d^g.
func Graded(m fem.Mesh, g float64) fem.Mesh {
    p := make([][2]float64, len(m.P))
    for i, q := range m.P {
        if d := math.Max(math.Abs(q[0]), math.Abs(q[1])); d > 0 {
            s := math.Pow(d, g-1)
            p[i] = [2]float64{q[0] * s, q[1] * s}
        }
    }
    m.P = p
    return m
}
```

::: example ex:edq-rates (Four orders)
The program computes the errors for meshes with $m$ intervals on a side of length $1$. The orders are the logarithms to the base $2$ of the quotients of two errors.

| $m$ | uniform, $L^2$ | order | energy | order | graded, $L^2$ | order | energy | order |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $8$ | $0.00664$ | | $0.1238$ | | $0.00292$ | | $0.0772$ | |
| $16$ | $0.00272$ | $1.29$ | $0.0790$ | $0.65$ | $0.00077$ | $1.92$ | $0.0401$ | $0.95$ |
| $32$ | $0.00110$ | $1.30$ | $0.0502$ | $0.65$ | $0.00020$ | $1.95$ | $0.0205$ | $0.97$ |
| $64$ | $0.00045$ | $1.31$ | $0.0318$ | $0.66$ | $0.00005$ | $1.97$ | $0.0104$ | $0.98$ |

On the uniform meshes the orders go to $\frac43$ and $\frac23$. On the graded meshes they go to $2$ and $1$, as in the square (@fig:edq-rates). For $m = 64$ the graded mesh has a nine times smaller error in $L^2$, for the same work. To get the same energy error with uniform meshes, $m$ must be about five times as large, because $5^{2/3} \approx 3$.
:::

::: figure fig:edq-rates {fig=n11-edq-rates width=0.95}
The errors against $h = \frac1m$ on logarithmic scales. (a) In $L^2$, (b) in the energy norm. Dots: the unit square with $u = \sin \pi x_1 \sin \pi x_2$. Circles: the L-shaped domain with uniform meshes. Squares: the L-shaped domain with graded meshes. The dashed lines have the slopes $2$ and $\frac43$ in (a), $1$ and $\frac23$ in (b).
:::

::: pitfall pit:edq-smooth-data (Smooth data and a slow method)
In the L-shaped domain the errors are large although $f = 0$ and the solution is smooth everywhere except at one point. A bad point reduces the order in the whole domain: the function $z$ in @eq:edq-duality carries the error of the corner everywhere. Higher polynomials on the triangles do not help. They have the order $h^{2/3}$ too, because a polynomial cannot follow $r^{2/3}$ either.
:::

::: check chk:edq-fem
1. Which orders do you expect for a uniform mesh in a domain with a slit, and which $g$ repairs them?
2. In the proof of @thm:edq-l2-error the convexity is used twice. Where?
3. Let the right side be only in $H^{-1}(U)$. What does the duality argument still give for $\lVert u - u_\mathcal{T} \rVert$?
:::
