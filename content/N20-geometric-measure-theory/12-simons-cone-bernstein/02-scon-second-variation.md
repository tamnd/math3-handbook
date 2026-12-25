---
title: The second variation of area
---

A surface of least area is at rest: the first derivative of the area is $0$ for every small change. The second derivative then says whether small changes can make the area smaller. We compute both derivatives for a hypersurface in $\mathbb{R}^n$, where $n \ge 2$.

## Hypersurfaces and their curvature

In this chapter a *hypersurface* $M$ of $\mathbb{R}^n$ is a submanifold of class $C^\infty$ and dimension $n - 1$, together with a unit normal field $\nu$ of class $C^\infty$ on $M$. It need not be a closed subset of $\mathbb{R}^n$. Integrals over $M$ are with respect to $\mathcal{H}^{n-1}$. For tangent vectors $\sigma$ and $\tau$ of $M$ at a point let

$$ A(\sigma, \tau) = D_\sigma \nu \cdot \tau . $$

This bilinear form is the *second fundamental form* of $M$. It is symmetric, since $\partial_i \nu \cdot \partial_j X = -\nu \cdot \partial_i \partial_j X$ in a parametrization $X$ of $M$. And $D_\sigma \nu$ is tangent to $M$, since $\lvert \nu \rvert = 1$. Its eigenvalues $\kappa_1, \dots, \kappa_{n-1}$ are the principal curvatures. We write

$$ H = \kappa_1 + \dots + \kappa_{n-1}, \qquad \lvert A \rvert^2 = \kappa_1^2 + \dots + \kappa_{n-1}^2 . $$

The number $H$ is the mean curvature, and $M$ is *minimal* if $H = 0$ on $M$. For a sphere of radius $R$ with the outer normal all $\kappa_i$ are $1/R$. The change from $\nu$ to $-\nu$ changes the sign of $A$ and $H$, but it does not change $\lvert A \rvert^2$.

For a function $f$ of class $C^1$ on $M$ let $\nabla f$ be its gradient along $M$, a tangent vector. For a field $T$ of tangent vectors let $\operatorname{div}_M T = \sum_i D_{\tau_i} T \cdot \tau_i$ with an orthonormal basis $\tau_i$ of the tangent space. If $T$ is of class $C^1$ and has compact support in $M$, then

$$ \int_M \operatorname{div}_M T = 0 . $$ {#eq:scon-divergence}

This is the theorem of Stokes (@thm:stk-stokes) for the form $\iota_T \operatorname{vol}_M$ on the oriented manifold $M$. The Laplace operator of $M$ is $\Delta f = \operatorname{div}_M \nabla f$. So $\int_M g \, \Delta f = - \int_M \nabla f \cdot \nabla g$ if $f$ is of class $C^2$, $g$ is of class $C^1$ and one of them has compact support.

::: example ex:scon-cone-curvature (Curvatures of a surface over a curve)
Let $\gamma$ be a curve in the open quarter plane, parametrized by arc length with direction $(u', v') = (\cos\theta, \sin\theta)$. We take the unit normal field $\nu = (\sin\theta \, \frac{x}{\lvert x \rvert}, \, -\cos\theta \, \frac{y}{\lvert y \rvert})$ on the hypersurface $M_\gamma$ of @eq:scon-rotation. In the direction of the curve the derivative of $\nu$ is $\theta'$ times the unit tangent vector. In the $k$ directions of the first sphere it multiplies by $\frac{\sin\theta}{u}$, and in the $k$ directions of the second sphere by $-\frac{\cos\theta}{v}$. So these are the principal curvatures, and $M_\gamma$ is minimal if and only if

$$ \theta' = k \Bigl( \frac{\cos\theta}{v} - \frac{\sin\theta}{u} \Bigr) . $$ {#eq:scon-profile}

On the diagonal $\theta = \pi/4$ and $u = v = r / \sqrt2$, where $r = \lvert z \rvert$. The principal curvatures are $0$ once, $\frac1r$ with multiplicity $k$, and $-\frac1r$ with multiplicity $k$. So the cone without its vertex is minimal, and with $n = 2k + 2$

$$ \lvert A \rvert^2 = \frac{2k}{r^2} = \frac{n - 2}{r^2} . $$ {#eq:scon-cone-curvature}
:::

## The formula

Let $\varphi \in C_c^1(M)$. We move each point $x$ of $M$ along the normal line to $F_t(x) = x + t \varphi(x) \nu(x)$. Only points in the compact set $\operatorname{supp} \varphi$ move, see @fig:scon-variation. Choose an open set $M' \subset M$ with compact closure in $M$ that contains $\operatorname{supp} \varphi$. For small $\lvert t \rvert$ the map $F_t$ is injective on $M'$. So the area formula (@thm:arco-area) gives the area of $F_t(M')$ as

$$ a(t) = \int_{M'} J F_t . $$

::: figure fig:scon-variation {fig=n20-scon-variation width=0.95}
(a) A piece of a catenoid in profile and a small normal change of it. (b) The change of the area up to order two, $\frac{t^2}{2} Q(\varphi)$, for a narrow bump and for a wide one. Both parabolas have the slope $0$ at $t = 0$.
:::

::: theorem thm:scon-second-variation (First and second variation) {lean="none: Mathlib has no second fundamental form of a hypersurface"}
Let $M$ be a hypersurface of $\mathbb{R}^n$ and $\varphi \in C_c^1(M)$. The function $a$ is of class $C^2$ near $t = 0$, and $a'(0) = \int_M H \varphi$. If $M$ is minimal, then

$$ a''(0) = \int_M \lvert \nabla \varphi \rvert^2 - \lvert A \rvert^2 \varphi^2 . $$ {#eq:scon-second-variation}
:::

::: proof
Fix a point of $M$ and an orthonormal basis $\tau_1, \dots, \tau_{n-1}$ of principal directions there. The derivative of $F_t$ in the direction $\tau_i$ is

$$ (1 + t \varphi \kappa_i) \tau_i + t \, (\nabla \varphi \cdot \tau_i) \, \nu . $$

The matrix of the scalar products of these vectors is $D + t^2 b b^{\mathsf T}$, where $D$ is diagonal with the entries $(1 + t \varphi \kappa_i)^2$ and $b_i = \nabla \varphi \cdot \tau_i$. Its determinant is $\det D \cdot (1 + t^2 \, b \cdot D^{-1} b)$, and $b \cdot D^{-1} b = \lvert \nabla \varphi \rvert^2 + O(t)$. The Jacobian $JF_t$ is the square root:

$$ JF_t = \prod_i (1 + t \varphi \kappa_i) \cdot \Bigl( 1 + \frac{t^2}{2} \lvert \nabla \varphi \rvert^2 + O(t^3) \Bigr) = 1 + t \varphi H + t^2 \Bigl( \varphi^2 \sum_{i < j} \kappa_i \kappa_j + \frac12 \lvert \nabla \varphi \rvert^2 \Bigr) + O(t^3) . $$

The determinant is a polynomial in $t$ whose coefficients are continuous with support in $\operatorname{supp} \varphi$, apart from the constant term $1$. So for small $\lvert t \rvert$ we may differentiate under the integral. This gives $a'(0) = \int_M H \varphi$. Since $2 \sum_{i<j} \kappa_i \kappa_j = H^2 - \lvert A \rvert^2$, we have $a''(0) = \int_M \lvert \nabla \varphi \rvert^2 + (H^2 - \lvert A \rvert^2) \varphi^2$. For $H = 0$ this is the claim.
:::

The right side of @eq:scon-second-variation is the **second variation of area** at $M$ in the direction $\varphi$. We write $Q(\varphi)$ for it. The first term is the price for bending the surface, and the second is the gain from the curvature that is there already.

::: definition def:scon-stable (Stable minimal hypersurface) {lean="none: Mathlib has no second fundamental form of a hypersurface"}
A minimal hypersurface $M$ is a **stable minimal hypersurface** if

$$ \int_M \lvert A \rvert^2 \varphi^2 \le \int_M \lvert \nabla \varphi \rvert^2 \qquad \text{for all } \varphi \in C_c^1(M) . $$ {#eq:scon-stability}
:::

The inequality then holds also for every Lipschitz function $\varphi$ with compact support in $M$, where $\nabla \varphi$ exists almost everywhere. To see this, mollify $\varphi$ in local charts with a partition of unity. The mollified functions converge uniformly, their supports stay in one compact set, and their gradients converge in $L^2(M)$.

We apply this to minimizers. Chapter 11 defines when a set $E$ is a *perimeter minimizer* in an open set $U$ (@def:mnsr-minimizer). The regular part $\operatorname{reg} E$ consists of the points of the boundary in $U$ near which the boundary is a smooth hypersurface with $E$ on one side. The rest is $\operatorname{sing} E$. The representative of $E$ is chosen so that its boundary is the support of $\lvert D 1_E \rvert$.

::: proposition prop:scon-minimizer-stable (Minimizers are stable) {lean="none: Mathlib has no sets of finite perimeter"}
Let $E$ be a perimeter minimizer in an open set $U \subset \mathbb{R}^n$. Then $\operatorname{reg} E$, with the outer normal $\nu_E$, is empty or a stable minimal hypersurface.
:::

::: proof
Let $M = \operatorname{reg} E$ and $\varphi \in C_c^1(M)$. The set $U \setminus \operatorname{sing} E$ is open by @cor:mnsr-reduced-regular. So there is a field $X \in C_c^1(U \setminus \operatorname{sing} E; \mathbb{R}^n)$ with $X = \varphi \nu_E$ on $M$. We get it if we make $\varphi \nu_E$ constant along the normal lines near $\operatorname{supp} \varphi$ and multiply by a cutoff function.

For small $\lvert t \rvert$ the map $\Phi_t(z) = z + t X(z)$ is a diffeomorphism of $\mathbb{R}^n$ of class $C^1$ that is the identity outside the compact set $K = \operatorname{supp} X$. The set $\Phi_t(E)$ differs from $E$ only in $K$. Choose an open set $W$ with $K \subset W$ and with compact closure in $U \setminus \operatorname{sing} E$. In $W$ the boundary of $E$ is $M \cap W$, and the boundary of $\Phi_t(E)$ is $\Phi_t(M \cap W)$. By @prop:fper-lipschitz, applied near each point, the perimeters in $W$ are the areas of these hypersurfaces. So

$$ P(\Phi_t(E); W) - P(E; W) = a(t) - a(0) $$

with the function $a$ of @thm:scon-second-variation. The left side is at least $0$ since $E$ is a minimizer. Hence $a'(0) = 0$, that is, $\int_M H \varphi = 0$. This holds for all $\varphi$, so $H = 0$. Then $a''(0) \ge 0$ is @eq:scon-stability.
:::

The support of $\varphi$ is a compact subset of $\operatorname{reg} E$. So the test functions vanish near the singular set, and nothing is said about changes near a singular point. This is enough for all that follows.

## The stability test for cones

A *cone* with vertex $0$ is a set $S$ with $\lambda S = S$ for all $\lambda > 0$. Let $\Sigma$ be a nonempty compact hypersurface of the unit sphere $S^{n-1}$, without boundary. The cone over it, without the vertex, is $M = \{ r \sigma : r > 0, \sigma \in \Sigma \}$. The normal $\nu$ is constant along each ray, so the radial direction has the principal curvature $0$, and $\lvert A \rvert^2$ is $r^{-2}$ times a function of $\sigma$. In polar coordinates the measure of $M$ is $r^{n-2} \, dr \, d\sigma$.

::: proposition prop:scon-cone-stability (Stability of cones of constant curvature) {lean="none: Mathlib has no second fundamental form of a hypersurface"}
Let $n \ge 3$, and let $M \subset \mathbb{R}^n$ be a minimal cone over $\Sigma$ as above, with $\lvert A \rvert^2 = \frac{c}{r^2}$ for a constant $c \ge 0$. Then $M$ is stable if and only if

$$ c \le \Bigl( \frac{n - 3}{2} \Bigr)^2 . $$ {#eq:scon-hardy}
:::

::: proof
Let $\psi$ be a function of class $C_c^1$ on $\mathbb{R}$, and let $\varphi = r^{(3-n)/2} \, \psi(\log r)$. The factor $r^{(3-n)/2}$ makes both sides of the test invariant under scaling. With $s = \log r$ we have $\varphi_r = r^{(1-n)/2} \bigl( \psi' - \frac{n-3}{2} \psi \bigr)$ and $r^{n-2} dr = r^{n-1} ds$. The mixed term $\int \psi \psi' \, ds$ is $0$, so

$$ Q(\varphi) = \mathcal{H}^{n-2}(\Sigma) \int_{\mathbb{R}} \psi'^2 + \Bigl( \frac{(n-3)^2}{4} - c \Bigr) \psi^2 \, ds . $$ {#eq:scon-radial}

*Necessary.* Replace $\psi(s)$ by $\psi(s / L)$ with a large $L$. The integral of $\psi'^2$ becomes $L^{-1} \int \psi'^2$, and the integral of $\psi^2$ becomes $L \int \psi^2$. If $c > \frac{(n-3)^2}{4}$, then $Q(\varphi) < 0$ for large $L$.

*Sufficient.* Let $\varphi \in C_c^1(M)$ be arbitrary. On each ray we write $\varphi = r^{(3-n)/2} \psi(\log r)$, where $\psi$ depends on $\sigma$. We have $\lvert \nabla \varphi \rvert^2 \ge \varphi_r^2$. The computation above on each ray gives $\int \varphi_r^2 \, r^{n-2} \, dr \ge \frac{(n-3)^2}{4} \int \varphi^2 \, r^{n-4} \, dr$. An integration over $\Sigma$ gives $Q(\varphi) \ge 0$ if @eq:scon-hardy holds.
:::

::: example ex:scon-test (The test for the cones over products of spheres)
For the cone over $S^k \times S^k$ the constant is $c = n - 2$, see @eq:scon-cone-curvature. The same constant belongs to the cone over $S^p \times S^q$ with $p + q = n - 2$ and the right radii (@exr:scon-product-curvature). The test compares $n - 2$ with $\frac{(n-3)^2}{4}$. It gives $2$ against $\frac14$ for $n = 4$, $4$ against $\frac94$ for $n = 6$, $5$ against $4$ for $n = 7$, and $6$ against $\frac{25}{4}$ for $n = 8$. So these cones are not stable for $4 \le n \le 7$, and they are stable for $n \ge 8$. @fig:scon-test shows both sides.
:::

::: figure fig:scon-test {fig=n20-scon-test width=0.85}
The two sides of the stability test. The dots are the values for whole $n$. The line $n - 2$ and the parabola $\frac{(n-3)^2}{4}$ meet at $n = 5 + 2\sqrt2 = 7.83$.
:::

With @prop:scon-minimizer-stable this shows that the cones for $k = 1$ and $k = 2$ do not bound minimizers. For $k = 2$ the function $\varphi$ must be wide, and this is why the gain in Section 12.1 is so small.

::: check chk:scon-second-variation
1. Find $H$ and $\lvert A \rvert^2$ for a cylinder of radius $R$ in $\mathbb{R}^3$ with the outer normal.
2. Why is a hyperplane stable?
3. A minimal cone in $\mathbb{R}^6$ has $\lvert A \rvert^2 = c / r^2$ with a constant $c$. For which $c$ is it stable?
:::
