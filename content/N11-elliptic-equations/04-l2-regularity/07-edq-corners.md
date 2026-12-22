---
title: Corners and convex domains
---

## The function at a corner

@thm:edq-boundary needs a boundary of class $C^2$. A polygon has corners. For $0 < \omega \le 2\pi$ let
$$ S_\omega = \{ (r \cos \theta, r \sin \theta) : 0 < r < 1, \ 0 < \theta < \omega \} $$
be the *sector* with the angle $\omega$, and put
$$ s(r, \theta) = r^\alpha \sin(\alpha \theta) , \qquad \alpha = \frac{\pi}{\omega} . $$ {#eq:edq-corner}

::: proposition prop:edq-corner (The corner function)
1. The function $s$ is harmonic in $S_\omega$, continuous on the closure, and $0$ on the two sides $\theta = 0$ and $\theta = \omega$. For every $\omega$ we have $\int_{S_\omega} |\nabla s|^2 \, dx = \frac\pi2$.
2. For $0 < \varepsilon < 1$ and $\omega \ne \pi$
$$ \int_{S_\omega \cap \{ r > \varepsilon \}} |D^2 s|^2 \, dx = \omega \alpha^2 (1 - \alpha) \big( \varepsilon^{-2(1 - \alpha)} - 1 \big) . $$ {#eq:edq-corner-second}
So $s \in H^2(S_\omega)$ if and only if $\omega \le \pi$.
3. Let $\eta$ be a smooth function of $r$ with $\eta = 1$ for $r \le \frac13$ and $\eta = 0$ for $r \ge \frac23$. Then $u = \eta s$ is in $H_0^1(S_\omega)$. It is the weak solution of $-\Delta u = f$ for a function $f$ that has bounded derivatives of all orders and is $0$ near the corner. For $\omega > \pi$ this $u$ is not in $H^2(S_\omega)$.
:::

::: proof
*Part 1.* With $z = x_1 + i x_2 = r e^{i\theta}$ the function $s$ is the imaginary part of the holomorphic function $F(z) = z^\alpha$. So it is harmonic. It is $0$ for $\theta = \omega$ because $\alpha \omega = \pi$. By the Cauchy-Riemann equations $|\nabla s| = |F'| = \alpha r^{\alpha - 1}$. So the energy is $\omega \int_0^1 \alpha^2 r^{2\alpha - 2} \, r \, dr = \frac{\omega \alpha}{2} = \frac\pi2$.

*Part 2.* The second derivatives $\partial_{11} s$, $\partial_{12} s$ and $\partial_{22} s$ are $\operatorname{Im} F''$, $\operatorname{Re} F''$ and $-\operatorname{Im} F''$. So
$$ |D^2 s|^2 = 2 |F''|^2 = 2 \alpha^2 (1 - \alpha)^2 r^{2\alpha - 4} . $$
Integrate over $\varepsilon < r < 1$ to get @eq:edq-corner-second. For $\varepsilon \to 0$ this stays bounded if $\alpha > 1$ and tends to $\infty$ if $\alpha < 1$. For $\omega = \pi$ we have $s = x_2$.

*Part 3.* The function $u$ is in $H^1(S_\omega)$, continuous on the closure and $0$ on the boundary. So $u \in H_0^1(S_\omega)$ by @prop:esb-zero-boundary. Since $\Delta s = 0$, we get
$$ f = -\Delta(\eta s) = -\big( \eta'' + \tfrac1r \eta' \big) s - 2 \eta' \, \partial_r s , $$
and this is $0$ for $r < \frac13$. Near the corner $u = s$.
:::

The function $s$ is called a **corner singularity** (@fig:edq-corner). The proposition gives a counterexample in each polygon with an angle $\omega > \pi$: put $u = \eta s$ at this corner, scaled so that it fits, and $u = 0$ in the rest. The right side is as smooth as possible, and the solution is not in $H^2$. No assumption on $f$ helps, except conditions that remove $s$ from the solution.

::: figure fig:edq-corner {fig=n11-edq-corner width=0.95}
The corner function. (a) Level lines of $s = r^{2/3} \sin \frac{2\theta}{3}$ at a corner with the angle $\frac{3\pi}{2}$. They crowd at the corner. (b) The size of the gradient, $\alpha r^{\alpha - 1}$, for four angles. For $\omega > \pi$ it is not bounded, for $\omega < \pi$ it is $0$ at the corner.
:::

::: example ex:edq-l-shape (The L-shaped domain and the slit)
At the inner corner of an L-shaped domain $\omega = \frac{3\pi}{2}$, so $\alpha = \frac23$ and $|\nabla s| = \frac23 r^{-1/3}$. In an elastic body such a gradient is a stress. It is infinite at the corner, and so an inner corner of a machine part is rounded.

The worst angle is $\omega = 2\pi$. Then $U$ is a disc without a radius, and $s = r^{1/2} \sin \frac\theta2$ has a gradient of the size $\frac12 r^{-1/2}$. This is the law for the stress at the tip of a crack. The slit disc is not a Lipschitz domain, but the weak solution exists there too, because @thm:ewk-existence asks only for a bounded open set.
:::

One can measure the exponent without a formula for the solution. In the ring $2^{-(j+1)} < r < 2^{-j}$ the energy of $s$ is proportional to $2^{-2\alpha j}$, and the integral of $|D^2 s|^2$ is proportional to $2^{2(1 - \alpha)j}$. So the quotient of two rings gives $\alpha$.

::: algorithm alg:edq-sector (Rings around a corner)
Input: a function $u$ on the sector $S_\omega$, the angle $\omega$, and how many rings to use. Output: the integrals of $|\nabla u|^2$ and $|D^2 u|^2$ over the rings $2^{-(j+1)} < r < 2^{-j}$. Use central difference quotients with a step proportional to $r$, and the midpoint rule in $r$ and $\theta$.
:::

```go file=examples/N11/regularity/regularity.go region=sector
// Rings returns the integrals of |grad u|^2 and |D^2 u|^2 over the parts
// 2^-(j+1) < r < 2^-j, 0 < theta < omega of a sector, for j < n. It uses only
// values of u: central difference quotients with a step of r/1000.
func Rings(u func(x, y float64) float64, omega float64, n int) (first, second []float64) {
    const m = 40 // steps in r and in theta, with the midpoint rule
    for j := 0; j < n; j++ {
        outer := math.Pow(2, -float64(j))
        dr, dt := outer/2/m, omega/m
        a, b := 0.0, 0.0
        for i := 0; i < m; i++ {
            for k := 0; k < m; k++ {
                r, t := outer/2+(float64(i)+0.5)*dr, (float64(k)+0.5)*dt
                x, y, h := r*math.Cos(t), r*math.Sin(t), r/1000
                e, w, o := u(x+h, y), u(x-h, y), u(x, y)
                no, so := u(x, y+h), u(x, y-h)
                ux, uy := (e-w)/(2*h), (no-so)/(2*h)
                uxx, uyy := (e-2*o+w)/(h*h), (no-2*o+so)/(h*h)
                uxy := (u(x+h, y+h) - u(x+h, y-h) - u(x-h, y+h) + u(x-h, y-h)) / (4 * h * h)
                a += (ux*ux + uy*uy) * r * dr * dt
                b += (uxx*uxx + 2*uxy*uxy + uyy*uyy) * r * dr * dt
            }
        }
        first, second = append(first, a), append(second, b)
    }
    return first, second
}
```

For $\omega = \frac{3\pi}{2}$ the program gives:

| $j$ | $0$ | $1$ | $2$ | $3$ | quotient |
| --- | --- | --- | --- | --- | --- |
| energy in the ring | $0.9474$ | $0.3760$ | $0.1492$ | $0.0592$ | $0.397 = 2^{-4/3}$ |
| $\int \lvert D^2 s \rvert^2 \, dx$ in the ring | $0.4101$ | $0.6509$ | $1.0333$ | $1.6402$ | $1.587 = 2^{2/3}$ |

The energies are a convergent series with the sum $\frac\pi2$. The second derivatives are a divergent one.

There is also a positive theorem. In a polygon the solution for $f \in L^2(U)$ is a function in $H^2(U)$ plus a combination $\sum_j c_j \eta_j s_j$ with one term for each corner with $\omega_j > \pi$. So the corner functions are the only thing that can go wrong. We do not prove this, and we do not use it. The proof is in [@grisvard1985, Chapter 4], and @exr:edq-polygon asks for its first step.

## Convex domains

In a convex polygon all angles are smaller than $\pi$, and all exponents $\alpha$ are larger than $1$ (@fig:edq-convex). The corners do no harm then. We prove much more: convexity is enough, for any shape and any dimension. The proof does not look at the corners. It uses an identity for smooth domains, where the shape of the boundary enters with a sign.

::: figure fig:edq-convex {fig=n11-edq-convex width=0.62}
The exponent $\alpha = \frac\pi\omega$ of the corner function against the angle $\omega$. Above the line $\alpha = 1$ the function is in $H^2$. This is so for the angles smaller than $\pi$, the angles of convex polygons. The points mark the square, the inner corner of the L-shaped domain and the slit.
:::

Let $\partial U$ be of class $C^2$ and $x \in \partial U$. Choose coordinates with $x = 0$ in which $U$ lies near $0$ above the graph of $\psi$, with $\psi(0) = 0$ and $\nabla \psi(0) = 0$. Put $H(x) = \Delta \psi(0)$. This is the sum of the curvatures of the boundary at $x$. For a ball of the radius $R$ it is $\frac{n-1}{R}$. If $U$ is convex, then $\psi$ is convex, and $H \ge 0$.

::: lemma lem:edq-curvature (The identity with the curvature)
Let $U$ be bounded with a boundary of class $C^2$, and let $v$ be of class $C^3$ on $\bar U$ with $v = 0$ on $\partial U$. Then
$$ \int_U (\Delta v)^2 \, dx = \int_U |D^2 v|^2 \, dx + \int_{\partial U} H \, (\partial_\nu v)^2 \, dS . $$ {#eq:edq-curvature}
:::

::: proof
*Inside.* Let $X = \Delta v \, \nabla v - (D^2 v) \nabla v$. In $\operatorname{div} X$ the terms with third derivatives cancel:
$$ \operatorname{div} X = \sum_{i,j} \big( \partial_i v \, \partial_{ijj} v + \partial_{ii} v \, \partial_{jj} v - \partial_j v \, \partial_{iij} v - \partial_{ij} v \, \partial_{ij} v \big) = (\Delta v)^2 - |D^2 v|^2 . $$
By @cor:esb-green the integral over $U$ is $\int_{\partial U} X \cdot \nu \, dS$.

*On the boundary.* Since $v = 0$ on $\partial U$, we have $\nabla v = (\partial_\nu v) \, \nu$ there. So $X \cdot \nu = \partial_\nu v \, ( \Delta v - (D^2 v) \nu \cdot \nu )$. Take the coordinates from the definition of $H$. Then $\nu = -e_n$, and the bracket is $\sum_{i < n} \partial_{ii} v(0)$. Differentiate $v(y', \psi(y')) = 0$ twice in the direction $i$ at $y' = 0$. Because $\nabla \psi(0) = 0$, this gives $\partial_{ii} v + \partial_n v \, \partial_{ii} \psi = 0$. With $\partial_n v = -\partial_\nu v$ the bracket is $\partial_\nu v \, \Delta \psi(0) = H \, \partial_\nu v$.
:::

For a convex domain the last integral in @eq:edq-curvature is not negative, so $\lVert D^2 v \rVert \le \lVert \Delta v \rVert$. The constant is $1$, and it does not depend on the domain. This lets us pass from smooth convex domains to all convex domains.

::: theorem thm:edq-convex (Regularity in convex domains)
Let $U \subset \mathbb{R}^n$ be bounded, open and convex, and let $f \in L^2(U)$. The weak solution $u \in H_0^1(U)$ of $-\Delta u = f$ is in $H^2(U)$, and
$$ \lVert D^2 u \rVert \le \lVert f \rVert . $$ {#eq:edq-convex}
:::

::: proof
*Smooth convex domains inside $U$.* We may assume $0 \in U$. Let $p$ be the Minkowski functional of $U$ (@def:hahn-gauge). By @prop:hahn-gauge it is convex and Lipschitz, and $U = \{ p < 1 \}$. Take an even mollifier and put $p_\varepsilon = p * \rho_\varepsilon$ and $U_\varepsilon = \{ p_\varepsilon < 1 \}$.

- The function $p_\varepsilon$ is smooth and convex, as a mean of shifted copies of $p$. So $U_\varepsilon$ is open and convex.
- Since $\rho_\varepsilon$ is even and $p$ is convex, $p_\varepsilon(x) = \int \frac12 ( p(x + y) + p(x - y) ) \, \rho_\varepsilon(y) \, dy \ge p(x)$. So $U_\varepsilon \subset U$.
- $p_\varepsilon \to p$ uniformly. On a compact set $K \subset U$ the maximum of $p$ is smaller than $1$. So $K \subset U_\varepsilon$ for small $\varepsilon$.
- Let $\varepsilon$ be so small that $p_\varepsilon(0) < 1$. If $p_\varepsilon(x) = 1$, then $p_\varepsilon(0) \ge p_\varepsilon(x) - \nabla p_\varepsilon(x) \cdot x$ by convexity, so $\nabla p_\varepsilon(x) \ne 0$. By the implicit function theorem $\partial U_\varepsilon$ is of class $C^\infty$.

*Solutions there.* Choose $f_j \in C_c^\infty(U)$ with $f_j \to f$ in $L^2(U)$, and $\varepsilon_j \to 0$. Write $U_j$ for $U_{\varepsilon_j}$, and let $u_j \in H_0^1(U_j)$ be the weak solution of $-\Delta u_j = f_j$ in $U_j$. By @cor:edq-smooth it is smooth up to the boundary, and @lem:edq-curvature with $H \ge 0$ gives $\lVert D^2 u_j \rVert_{L^2(U_j)} \le \lVert f_j \rVert$.

*The limit.* Extend $u_j$ by $0$. Then $u_j \in H_0^1(U)$, and @eq:ewk-estimate-zero in $U_j$ bounds the norms by a constant that does not depend on $j$. By @thm:wtop-reflexive-ball a subsequence converges weakly in $H_0^1(U)$ to a function $\bar u$. For $\varphi \in C_c^\infty(U)$ and large $j$ the support of $\varphi$ is in $U_j$. So $\int \nabla u_j \cdot \nabla \varphi \, dx = \int f_j \varphi \, dx$, and in the limit $\bar u$ is a weak solution of $-\Delta \bar u = f$. The solution is unique, so $\bar u = u$.

Let $V \Subset U$. For large $j$ we have $V \subset U_j$, and the second derivatives of $u_j$ are bounded in $L^2(V)$. A subsequence of them converges weakly in $L^2(V)$, and by the definition of weak derivatives its limit is $D^2 u$. The norm is weakly lower semicontinuous (@cor:wtop-lower-semicontinuous). So $\lVert D^2 u \rVert_{L^2(V)} \le \liminf_j \lVert f_j \rVert = \lVert f \rVert$. This holds for each $V \Subset U$.
:::

The theorem contains the square of @ex:edq-square, every convex polygon, and a cone over a disc in space. The bound @eq:edq-convex is false for general smooth domains with the constant $1$: where the boundary bends inward, $H < 0$. If a smooth domain comes close to a polygon with an angle $\omega > \pi$, the constant in @thm:edq-boundary grows without a bound.

::: pitfall pit:edq-convex-only-two (Not more than two derivatives)
Convexity gives $H^2$ and no more. In a sector with $\frac\pi2 < \omega < \pi$ the exponent satisfies $1 < \alpha < 2$. The second derivatives of $s$ grow like $r^{\alpha - 2}$, so $s$ is not of class $C^2$ up to the corner, and it is not in $H^3$. A smooth $f$ does not change this.
:::

::: check chk:edq-corners
1. A regular hexagon has a hole in the form of a small square. What is the smallest exponent $\alpha$ among its corners?
2. The exponent at a corner is $\alpha$. For which $p$ is $|\nabla s|^p$ integrable, and for which $p$ is $|D^2 s|^p$?
3. Check @eq:edq-curvature for $v = 1 - |x|^2$ in the unit ball of $\mathbb{R}^n$.
4. For $s$ in $S_\omega$ with $\omega > \pi$ the Laplacian is $0$. Why does this not contradict @eq:edq-identity?
:::
