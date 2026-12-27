---
title: The Dirichlet problem
---

Let $f \in C(\Gamma)$. The Dirichlet problem in $\Omega$ asks for a function that is continuous on $\Omega \cup \Gamma$, harmonic in $\Omega$ and equal to $f$ on $\Gamma$ (@def:harm-dirichlet-problem). We try $u = D\varphi$. By @thm:layr-double-jump $u$ solves the problem exactly when
$$ \big( K - \tfrac12 \big) \varphi = f \qquad \text{on } \Gamma . $$ {#eq:layr-dirichlet}
This is a **boundary integral equation**: the unknown function lives on the boundary, and one equation there replaces a differential equation in the region. For the ellipse it is @eq:layr-opening-equation. After multiplication by $-2$ it has the form $\varphi - 2K\varphi = -2f$ of Chapter 2, with $\lambda = 2$.

The kernel is continuous, so Fredholm's alternative applies. We have to show that the equation with $f = 0$ has only the solution 0. This is not simple for $K$ itself. For the transposed operator $K'$ it is, because $K'$ belongs to the normal derivative of a single layer potential, and there we have Green's identity.

::: theorem thm:layr-dirichlet (The Dirichlet problem) {lean="none: the library has no layer potentials and no integral equations on a curve"}
For each $f \in C(\Gamma)$ the equation $(K - \frac12)\varphi = f$ has exactly one solution $\varphi \in C(\Gamma)$, and $\lVert \varphi \rVert \le A \lVert f \rVert$ in the maximum norm with a number $A$ that depends only on $\Gamma$. The function
$$ u = D\varphi \text{ in } \Omega , \qquad u = f \text{ on } \Gamma $$
is the only solution of the Dirichlet problem for $f$ that is continuous on $\Omega \cup \Gamma$.
:::

::: proof
The plan has four steps.

1. A solution $\psi$ of $(K' - \frac12)\psi = 0$ has the total charge 0, so $v = S_0\psi$ tends to 0 at infinity.
2. The outer normal derivative of $v$ is 0. By Green's identity $v = 0$ in $\Omega'$, and so $v = 0$ on $\Gamma$.
3. Then $v = 0$ in $\Omega$. Both normal derivatives are 0, so their difference $\psi$ is 0.
4. Fredholm's alternative goes from $K'$ to $K$.

*Step 1.* Let $\psi \in C(\Gamma)$ and $K'\psi = \frac12 \psi$. We integrate over $\Gamma$ and use @eq:layr-adjoint-charge. This gives $-\frac12 \int_\Gamma \psi \, ds = \frac12 \int_\Gamma \psi \, ds$, so $\int_\Gamma \psi \, ds = 0$.

*Step 2.* By @eq:layr-single-jump $\partial_n^{\mathrm{ex}} v = K'\psi - \frac12 \psi = 0$. By @eq:layr-single-infinity and step 1 $v$ satisfies the assumptions of part 2 of @lem:layr-parallel. So $\int_{\Omega'} |\nabla v|^2 \, dx = 0$. Since $\Omega'$ is connected, $v$ is constant in $\Omega'$, and the constant is 0, the limit at infinity. The function $v$ is continuous in the plane, so $v = 0$ on $\Gamma$.

*Step 3.* In $\Omega$ the function $v$ is harmonic with the boundary values 0. By @cor:harm-uniqueness $v = 0$ in $\Omega$. So $\partial_n^{\mathrm{in}} v = 0$ too, and $\psi = \partial_n^{\mathrm{in}} v - \partial_n^{\mathrm{ex}} v = 0$.

*Step 4.* We use @thm:fdet-alternative for the kernel $2k$ on $\Gamma$. We have shown that $\psi = 2K'\psi$ has only the solution 0. By part 1 of that theorem $\varphi = 2K\varphi$ has only the solution 0, and by part 3 the equation $\varphi - 2K\varphi = -2f$ has exactly one solution for each $f$, with a bounded inverse operator.

By @thm:layr-double-jump the function $u$ is continuous on $\Omega \cup \Gamma$, and it is harmonic in $\Omega$. The Dirichlet problem has no other solution by @cor:harm-uniqueness.
:::

The theorem is an existence theorem for a large class of regions, and also a method of computation. No derivative of $f$ is needed. The proof uses the outside, although the problem is inside: the connected set $\Omega'$ with the condition at infinity gives step 2. If $\Omega$ has a hole, then the complement is not connected, the proof stops there, and $K - \frac12$ indeed has a null space (@exr:layr-hole).

::: algorithm alg:layr-dirichlet (The Dirichlet problem with $N$ nodes)
**Input:** a curve $\gamma$ with $\gamma'$ and $\gamma''$, a function $f$ on $\Gamma$, a point $x \in \Omega$ and an integer $N$ that is large enough (Chapter 12).

**Output:** an approximation of $u(x)$.

1. Put $t_j = \frac{2\pi j}{N}$ for $0 \le j < N$. Compute the points $y_j = \gamma(t_j)$, the normals, the curvatures $\kappa_j$ and the weights $w_j = \frac{2\pi}{N} |\gamma'(t_j)|$.
2. Form the matrix with the entries $a_{ij} = k(y_i, y_j) \, w_j - \frac12 \delta_{ij}$, where $k(y_i, y_i) = - \frac{\kappa_i}{4\pi}$.
3. Solve $\sum_j a_{ij} \varphi_j = f(y_i)$.
4. Return $\sum_j \frac{(x - y_j) \cdot n(y_j)}{2\pi |x - y_j|^2} \, \varphi_j w_j$.
:::

The Go program `examples/N24/layers` does this for each curve of class $C^2$. The first function is the kernel, the third one is steps 2 and 3, and the last one is step 4.

```go file=examples/N24/layers/layers.go region=nystrom
// Kernel returns the kernel of K for the nodes i and j: the derivative of
// Phi(x - y) along the normal at y, and its limit for i = j.
func (q Nodes) Kernel(i, j int) float64 {
    if i == j {
        return -q.Kappa[i] / (4 * math.Pi)
    }
    return q.dipole(q.X[i], q.Y[i], j)
}

// dipole returns (x - y).n(y)/(2 pi |x - y|^2) for the node y with index j.
func (q Nodes) dipole(x, y float64, j int) float64 {
    dx, dy := x-q.X[j], y-q.Y[j]
    return (dx*q.NX[j] + dy*q.NY[j]) / (2 * math.Pi * (dx*dx + dy*dy))
}

// Dirichlet solves (K - 1/2) phi = f at the nodes.
func (q Nodes) Dirichlet(f []float64) []float64 {
    a := make([][]float64, len(f))
    for i := range a {
        a[i] = make([]float64, len(f))
        for j := range a[i] {
            a[i][j] = q.Kernel(i, j) * q.W[j]
        }
        a[i][i] -= 0.5
    }
    return Solve(a, f)
}

// Double returns the double layer potential of phi at a point off the curve.
func (q Nodes) Double(phi []float64, x, y float64) float64 {
    u := 0.0
    for j := range phi {
        u += q.dipole(x, y, j) * phi[j] * q.W[j]
    }
    return u
}
```

Chapter 12 proves that the approximations converge, and how fast. For an ellipse the kernel and $f$ are analytic functions with the period $2\pi$, and the errors fall like $e^{-cN}$, as the table in @sec:layr-opening shows for the first point.

::: example ex:layr-disc-poisson (Poisson's formula comes back)
Let $\Gamma$ be the circle of radius $r$ around 0. By @ex:layr-disc-kernel the equation is $- \frac12 \bar\varphi - \frac12 \varphi = f$, where $\bar\varphi$ is the mean of $\varphi$. Taking means gives $\bar\varphi = - \bar f$, and so $\varphi = -2f + \bar f$. For $|x| < r$ the integral of the kernel is $-1$, so
$$ D\varphi(x) = - 2 \int_\Gamma \frac{x \cdot y - r^2}{2\pi r \, |x - y|^2} \, f(y) \, ds(y) - \bar f = \int_\Gamma \frac{2r^2 - 2 x \cdot y - |x - y|^2}{2\pi r \, |x - y|^2} \, f(y) \, ds(y) . $$
Since $|x - y|^2 = |x|^2 - 2x \cdot y + r^2$, this is
$$ u(x) = \int_\Gamma \frac{r^2 - |x|^2}{2\pi r \, |x - y|^2} \, f(y) \, ds(y) , $$ {#eq:layr-poisson}
which is Poisson's formula (@thm:harm-poisson-formula, after a scaling to the radius 1).
:::

::: example ex:layr-ellipse-density (The density of the opening example)
For $f = e^{x_1} \cos x_2$ on the ellipse with the half axes 2 and 1 the program with 64 nodes gives the density at three points.

| point | $f$ | $\varphi$ |
| --- | --- | --- |
| $(2, 0)$ | 7.3891 | $-11.0749$ |
| $(0, 1)$ | .5403 | .5096 |
| $(-2, 0)$ | .1353 | .4814 |

The density is not the function $f$ and has no direct meaning. For example, $\varphi$ is positive at $(0, 1)$, although $f = 1$ has the density $-1$. All values of $f$ enter in each value of $\varphi$. With $\varphi$ the program finds $u(.5, .3) = 1.5750835903$, and the exact value is $e^{.5} \cos .3 = 1.5750835903$.
:::

::: check chk:layr-dirichlet
1. Find $\varphi$ and $u$ for the constant function $f = c$ on any curve $\Gamma$.
2. Let $\Gamma$ be the unit circle and $f = \cos 2\theta$. Find $\varphi$ from @ex:layr-disc-poisson.
3. The function $f$ is real. Why is $\varphi$ real?
:::
