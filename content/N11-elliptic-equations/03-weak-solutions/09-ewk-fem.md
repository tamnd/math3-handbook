---
title: Finite elements
---

## Functions on a mesh

A weak solution is defined by infinitely many equations $a(u, v) = \ell(v)$. Galerkin's idea is to use finitely many. Let $V \subset H_0^1(U)$ have finite dimension, and find $u_V \in V$ with $a(u_V, v) = \ell(v)$ for all $v \in V$. If $a$ is coercive on $H_0^1(U)$, this has exactly one solution by @prop:hilb-galerkin, and it is nearly as good as the best choice in $V$. It remains to choose $V$ so that the equations are easy to write and to solve.

Let $U \subset \mathbb{R}^2$ be a polygon that is a Lipschitz domain. A *triangulation* $\mathcal{T}$ of $U$ is a finite set of closed triangles whose union is $\bar U$. Two different triangles meet in nothing, in a common vertex or in a common side. Its *mesh size* $h$ is the longest side of all triangles. Let $V_\mathcal{T}$ be the set of the continuous functions on $\bar U$ that are linear on each triangle and $0$ on $\partial U$. Such functions are Lipschitz, so $V_\mathcal{T} \subset H_0^1(U)$ by @prop:esb-zero-boundary. A function in $V_\mathcal{T}$ is determined by its values at the vertices in $U$. The *basis function* $\varphi_i$ is $1$ at the vertex $p_i$ and $0$ at all other vertices.

Galerkin's method with such spaces is the **finite element method**. With $u_\mathcal{T} = \sum_j z_j \varphi_j$ the equations are the linear system
$$ \sum_j a(\varphi_j, \varphi_i) \, z_j = \ell(\varphi_i) , $$ {#eq:ewk-system}
with one equation for each vertex $p_i$ in $U$. The number $a(\varphi_j, \varphi_i)$ is $0$ unless $p_i$ and $p_j$ belong to one triangle. So the matrix has only a few entries in each row (@fig:ewk-fem).

::: figure fig:ewk-fem {fig=n11-ewk-fem width=0.95}
(a) A mesh of the unit square with $h = \frac{\sqrt 2}{8}$. The six triangles around one vertex carry its basis function. (b) This basis function as a tent. (c) The error $\lVert \nabla (u - u_\mathcal{T}) \rVert$ for $-\Delta u = 1$ against the step $\frac1m$ of the mesh, for $m = 4, 8, 16, 32, 64$, on logarithmic scales. The line has the slope $1$.
:::

## The error

For the error we compare $u$ with the function $I u \in V_\mathcal{T}$ that has the same values at the vertices. On a Lipschitz domain in the plane functions in $H^2$ are continuous on the closure by @thm:esm-embedding, so $Iu$ is defined.

::: lemma lem:ewk-interpolation-error (Error of linear interpolation)
Let $K$ be an open triangle with the longest side $h$ and all angles at least $\theta_0 > 0$. For $u \in H^2(K)$ let $Iu$ be the linear function that agrees with $u$ at the three vertices. Then
$$ \lVert \nabla (u - Iu) \rVert_{L^2(K)} \le C h \, \lVert D^2 u \rVert_{L^2(K)} , $$ {#eq:ewk-interpolation}
where $C$ depends only on $\theta_0$.
:::

::: proof
*One triangle.* Let $\hat K$ have the vertices $(0, 0)$, $(1, 0)$, $(0, 1)$, and let $w \in H^2(\hat K)$. There is a polynomial $p$ of degree at most $1$ such that $w - p$, $\partial_1 (w - p)$ and $\partial_2 (w - p)$ have the mean $0$. Apply @thm:esm-poincare-wirtinger first to the derivatives and then to $w - p$. We get $\lVert w - p \rVert_{H^2(\hat K)} \le C \lVert D^2 w \rVert_{L^2(\hat K)}$. The map $I$ does not change $p$, and $\lVert \nabla I g \rVert_{L^2(\hat K)} \le C \max |g| \le C' \lVert g \rVert_{H^2(\hat K)}$ by @thm:esm-embedding. For $g = w - p$ we have $w - Iw = g - Ig$, so
$$ \lVert \nabla (w - Iw) \rVert_{L^2(\hat K)} \le C_0 \lVert D^2 w \rVert_{L^2(\hat K)} . $$ {#eq:ewk-reference}

*All triangles.* Let $x = P y + p_0$ map $\hat K$ to $K$, where $p_0$ is an end point of the longest side of $K$. The columns of $P$ are two sides of $K$, so $|P| \le \sqrt 2 \, h$ for the operator norm. By the law of sines each side of $K$ is at least $h \sin \theta_0$. So the height over the longest side is at least $h \sin^2 \theta_0$, and $|\det P| = 2 |K| \ge h^2 \sin^2 \theta_0$. For a matrix with two rows and columns $|P^{-1}| = \frac{|P|}{|\det P|}$. Hence $|P^{-1}| \le \frac{\sqrt 2}{h \sin^2 \theta_0}$.

Let $w(y) = u(Py + p_0)$. Then $|\nabla u| \le |P^{-1}| \, |\nabla w|$ and $|D^2 w| \le |P|^2 \, |D^2 u|$ at corresponding points, and interpolation commutes with the map. The factors $|\det P|$ in the integrals cancel. So @eq:ewk-reference gives @eq:ewk-interpolation with $C_0 |P^{-1}| |P|^2 \le \frac{2\sqrt 2 \, C_0}{\sin^2 \theta_0} \, h$.
:::

::: theorem thm:ewk-fem (Error of the finite element method)
Let $U \subset \mathbb{R}^2$ be a polygon that is a Lipschitz domain, and let $\mathcal{T}$ be a triangulation with the mesh size $h$ and all angles at least $\theta_0$. Let $A$ satisfy @eq:ewk-elliptic, $\ell \in H^{-1}(U)$, and let $u \in H_0^1(U)$ be the weak solution of $-\operatorname{div}(A \nabla u) = \ell$ with the approximation $u_\mathcal{T} \in V_\mathcal{T}$.

1. We have $\lVert \nabla (u - u_\mathcal{T}) \rVert \le \frac{a_1}{a_0} \lVert \nabla (u - v) \rVert$ for all $v \in V_\mathcal{T}$.
2. If $u \in H^2(U)$, then $\lVert \nabla (u - u_\mathcal{T}) \rVert \le C \, \frac{a_1}{a_0} \, h \, \lVert D^2 u \rVert$, where $C$ depends only on $\theta_0$.
3. For each $u \in H_0^1(U)$ the error tends to $0$ if $h \to 0$ and $\theta_0$ stays fixed.
:::

::: proof
*Part 1.* In $H_0^1(U)$ with the inner product $D$ the form has the bounds $a_1$ and $a_0$. So this is part 3 of @prop:hilb-galerkin.

*Part 2.* The function $Iu$ is in $V_\mathcal{T}$, because $u$ is continuous on $\bar U$ and $0$ on $\partial U$ (@thm:esb-trace-kernel). Take the squares of @eq:ewk-interpolation and add them over all triangles. Then use part 1 with $v = Iu$.

*Part 3.* Let $\varepsilon > 0$, and let $\varphi \in C_c^\infty(U)$ with $\lVert \nabla (u - \varphi) \rVert \le \varepsilon$. For small $h$ also $\lVert \nabla (\varphi - I\varphi) \rVert \le C h \lVert D^2 \varphi \rVert \le \varepsilon$. By part 1 the error is at most $2\varepsilon \, \frac{a_1}{a_0}$.
:::

Part 2 needs $u \in H^2(U)$. Chapter 4 proves this for $-\Delta u = f \in L^2(U)$ in convex polygons, and shows that it is false at a corner with an angle larger than $\pi$. For discontinuous coefficients it is false too in general. If the mesh follows the jumps and $u$ is in $H^2$ on each part, the order $h$ remains, because the proof of part 2 works on each triangle.

## A program

On a uniform mesh of the unit square with $m$ steps in each direction each small square is cut by one diagonal. The program stores a mesh as a list of vertices and a list of triangles, so it works for any polygon.

::: algorithm alg:ewk-fem (Linear finite elements)
Input: a triangulation, and a function $f$. Output: the values at the vertices of the approximate solution of $-\Delta u = f$ with $u = 0$ on $\partial U$. For each triangle compute the area and the gradients of its three basis functions. The product of the matrix in @eq:ewk-system with a vector is a sum over the triangles, so the matrix is never stored. Compute the integrals $\int f \varphi_i$ with the middle points of the sides. Solve the system by the method of conjugate gradients.
:::

```go file=examples/N11/fem/fem.go region=element
// Element returns the area of a triangle and the gradients of the three linear
// functions that are 1 at one vertex and 0 at the other two.
func (m Mesh) Element(t [3]int) (float64, [3][2]float64) {
    var g [3][2]float64
    p, q, r := m.P[t[0]], m.P[t[1]], m.P[t[2]]
    det := (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0])
    for i := range g {
        q, r := m.P[t[(i+1)%3]], m.P[t[(i+2)%3]]
        g[i] = [2]float64{(q[1] - r[1]) / det, (r[0] - q[0]) / det}
    }
    return math.Abs(det) / 2, g
}

// Apply returns the vector of the numbers D(u, v), where v runs through the
// basis functions. At the fixed vertices it returns 0.
func (m Mesh) Apply(u []float64) []float64 {
    w := make([]float64, len(u))
    for _, t := range m.T {
        area, g := m.Element(t)
        var s [2]float64 // the gradient of u on this triangle
        for i := range t {
            s[0] += u[t[i]] * g[i][0]
            s[1] += u[t[i]] * g[i][1]
        }
        for i := range t {
            if !m.Fixed[t[i]] {
                w[t[i]] += area * (s[0]*g[i][0] + s[1]*g[i][1])
            }
        }
    }
    return w
}
```

```go file=examples/N11/fem/fem.go region=solve
// Solve returns the values at the vertices of the solution of -Laplace u = f by
// the method of conjugate gradients.
func (m Mesh) Solve(f func(x, y float64) float64) []float64 {
    r := m.Load(f)
    u, d := make([]float64, len(r)), append([]float64{}, r...)
    rr := dot(r, r)
    for stop := 1e-24 * rr; rr > stop; {
        w := m.Apply(d)
        alpha := rr / dot(d, w)
        for i := range u {
            u[i] += alpha * d[i]
            r[i] -= alpha * w[i]
        }
        old := rr
        rr = dot(r, r)
        for i := range d {
            d[i] = r[i] + rr/old*d[i]
        }
    }
    return u
}
```

::: example ex:ewk-square (The unit square with $f = 1$)
For $-\Delta u = 1$ in the unit square with $u = 0$ on the boundary a double sine series gives $u(\frac12, \frac12) = 0.07367$ and $\lVert \nabla u \rVert^2 = \int_U u \, dx = 0.035144$. The error is orthogonal to $V_\mathcal{T}$, so $\lVert \nabla (u - u_\mathcal{T}) \rVert^2 = \lVert \nabla u \rVert^2 - \lVert \nabla u_\mathcal{T} \rVert^2$. The program gives:

| $m$ | value at the center | error $\lVert \nabla (u - u_\mathcal{T}) \rVert$ | quotient |
| --- | --- | --- | --- |
| $4$ | $0.07031$ | $0.0796$ | |
| $8$ | $0.07278$ | $0.0415$ | $1.92$ |
| $16$ | $0.07345$ | $0.0210$ | $1.97$ |
| $32$ | $0.07361$ | $0.0105$ | $1.99$ |
| $64$ | $0.07366$ | $0.0053$ | $2.00$ |

The error in the energy norm halves with $h$, in agreement with part 2 of @thm:ewk-fem. The value at the center is better: its error falls by about $4$ in each step. Chapter 4 explains the second order in $L^2$.
:::

::: pitfall pit:ewk-thin-triangles (Thin triangles)
The constant in @eq:ewk-interpolation contains $\sin^{-2} \theta_0$. If a program divides triangles again and again through the same vertex, the angles tend to $0$, and a smaller $h$ need not give a smaller bound. Refine by joining the middle points of the sides: then each triangle falls into four triangles with the same angles.
:::

::: check chk:ewk-fem
1. In dimension $1$ let $V$ be the piecewise linear functions on a mesh of $(0, 1)$ that are $0$ at the ends. Show that for $-u'' = f$ the Galerkin solution agrees with $u$ at all mesh points.
2. For the uniform mesh of the unit square, compute the row of the matrix of $-\Delta$ for an inner vertex.
3. Why is $\lVert \nabla u_\mathcal{T} \rVert \le \lVert \nabla u \rVert$ for $a = D$?
:::
