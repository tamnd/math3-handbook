---
title: Exercises
---

::: exercise exr:dfm-wedge-compute {level=1}
Compute these wedge products on $\mathbb{R}^3$ and on $\mathbb{R}^4$ with @eq:dfm-wedge and the rules of @sec:dfm-alternating.

1. $(dx + dy) \wedge (dx - dy)$.
2. $(dx + 2 \, dy + dz) \wedge (dy - dz)$.
3. $(dx \wedge dy + dz \wedge dw) \wedge (dx \wedge dy + dz \wedge dw)$ on $\mathbb{R}^4$ with the coordinates $(x, y, z, w)$.
:::

::: exercise exr:dfm-wedge-eval {level=1}
Let $\alpha = dx \wedge dy + 3 \, dy \wedge dz$ on $\mathbb{R}^3$, and let $u = (1, 0, 2)$ and $v = (0, 1, 1)$.

1. Compute $\alpha(u, v)$ with @eq:dfm-wedge-det.
2. Find the vector $n$ with $\alpha(u, v) = n \cdot (u \times v)$ for all $u$ and $v$, and check the value of part 1 with it.
3. Find two vectors $u$, $v$ with $\alpha(u, v) = 0$ that are not parallel. What do all such planes have in common?
:::

::: exercise exr:dfm-interior {level=1}
Compute these interior products with @eq:dfm-interior-covectors.

1. $i_X(dx \wedge dy)$ for $X = \partial_x$, and for the rotation field $X = -y \, \partial_x + x \, \partial_y$.
2. $i_X(dx \wedge dy \wedge dz)$ for $X = \partial_x$ and for $X = x \, \partial_x + y \, \partial_y + z \, \partial_z$.
3. Check $i_X i_X (dx \wedge dy \wedge dz) = 0$ for the second field of part 2.
:::

::: exercise exr:dfm-polar-pullback {level=1}
Let $P(r, t) = (r \cos t, r \sin t)$. Compute $P^*(x \, dy - y \, dx)$, $P^*(x \, dx + y \, dy)$ and $P^*(dx \wedge dy)$ with the rules of @sec:dfm-pullback. Check the last one against @prop:dfm-top-pullback.
:::

::: exercise exr:dfm-curl-grad {level=2}
Use @eq:dfm-grad-curl-div to show that $d(df) = 0$ for a function $f$ on an open set of $\mathbb{R}^3$ is the identity $\operatorname{curl} \operatorname{grad} f = 0$. Then show that $d(d\omega) = 0$ for a $1$-form $\omega$ is the identity $\operatorname{div} \operatorname{curl} F = 0$. Check both identities on $f = x^2 y z$ and on $F = (yz, xz^2, x^3)$.
:::

::: exercise exr:dfm-angle-not-exact {level=2}
Let $d\theta = (x \, dy - y \, dx)/(x^2 + y^2)$ on $\mathbb{R}^2 \setminus \{0\}$.

1. Show that $d\theta$ is closed.
2. Let $c(s) = (0.2 + 1.3 \cos s, -0.1 + 0.9 \sin s)$ be the loop $A$ of @fig:dfm-angle. Suppose $d\theta = df$ for a function $f$. Show that $\int_0^{2\pi} (c^* d\theta) = 0$, and explain why the figure contradicts this.
3. The loop $B$ of the figure lies in the half plane $x > 0$. Find a function $f$ on that half plane with $df = d\theta$, and explain why the integral over $B$ is $0$.
:::

::: exercise exr:dfm-sphere-stereo {level=2}
The south chart $\varphi_S(x, y, z) = (x, y)/(1 + z)$ of $S^2$ has the inverse $\psi_S(w) = (2w_1, 2w_2, 1 - \lvert w \rvert^2)/(1 + \lvert w \rvert^2)$.

1. Compute $\psi_S^*\omega$ at $w = 0$, where $\psi_S(0)$ is the north pole.
2. Show that $\psi_S^*\omega = 4 (1 + \lvert w \rvert^2)^{-2} \, dw_1 \wedge dw_2$ everywhere. Use the transition map $w = u/\lvert u \rvert^2$, @eq:dfm-area-stereo and @prop:dfm-top-pullback.
3. Explain the sign change between the two charts.
:::

::: exercise exr:dfm-cartan-functions {level=2}
1. Check Cartan's formula @eq:dfm-cartan for a function $f$ and for its differential $df$.
2. Let $X = -y \, \partial_x + x \, \partial_y$ on $\mathbb{R}^2$. Compute $\mathcal{L}_X(x \, dy)$ with Cartan's formula and with @eq:dfm-lie-coordinates.
3. Compute $\mathcal{L}_X(dx \wedge dy)$ for the same field, and say what it means for the flow.
:::

::: exercise exr:dfm-pendulum {level=2}
Let $H = \frac12 p^2 - \cos q$ on the cylinder $T^*S^1$ with $\omega = dq \wedge dp$.

1. Compute $X_H$ from @eq:dfm-hamiltonian, and check $X_H H = 0$.
2. Show that $H = 2k^2 - 1$ on the curve $q = 2 \arcsin(k \sin s)$, $p = 2k \cos s$ for $0 < k < 1$, and that $H = 1$ on $p = \pm 2 \cos(q/2)$.
3. Find the zeros of $X_H$ on the cylinder, and the value of $H$ at each.
4. On $S^2$ with the area form, find $X_H$ for $H = x$.
:::

::: exercise exr:dfm-torus-forms {level=2}
On the torus $T^2$ with the angles $(\theta, \varphi)$, the map $F(\theta, \varphi) = (2\theta + \varphi, \theta + \varphi)$ is well defined.

1. Compute $F^*d\theta$, $F^*d\varphi$ and $F^*(d\theta \wedge d\varphi)$.
2. Show that $a \, d\theta + b \, d\varphi$ is exact only for $a = b = 0$. Use the circles $\varphi = 0$ and $\theta = 0$.
3. Is $F^*d\theta$ exact? Is $F$ a diffeomorphism?
:::

::: exercise exr:dfm-prove-d {level=3}
This exercise gives a second proof of the existence part of @thm:dfm-exterior-derivative, and a check of @prop:dfm-invariant-formula.

1. For a chart $(U, \varphi)$, define $d_\varphi \omega = \varphi^* \, d\big( (\varphi^{-1})^* \omega \big)$ on $U$, with $d$ of N2 on $\varphi(U)$. Use @thm:pullback-commutes-d to show that $d_\varphi \omega = d_{\tilde\varphi} \omega$ on the overlap of two charts.
2. Show that the right side of @eq:dfm-invariant-formula is $C^\infty(M)$-linear in $Y$: it does not change when $Y$ is replaced by $fY$, except for the factor $f$.
3. Explain why part 2 and the antisymmetry in $X$, $Y$ show that the right side is a $2$-form.
:::

::: exercise exr:dfm-prove-cartan {level=3}
1. Check Cartan's formula on $f \, dg$ directly from the rules of $\mathcal{L}_X$, @eq:dfm-interior-antiderivation and $d^2 = 0$.
2. Show that $\mathcal{L}_X i_Y - i_Y \mathcal{L}_X = i_{[X, Y]}$ on forms. Check it on functions and on the forms $df$ first, and then use that both sides are local and are antiderivations of degree $-1$.
3. Show that $\mathcal{L}_X \mathcal{L}_Y - \mathcal{L}_Y \mathcal{L}_X = \mathcal{L}_{[X, Y]}$ on forms.
:::

::: exercise exr:dfm-gauge {level=3}
Let $A = -\phi \, dt + A_x \, dx + A_y \, dy + A_z \, dz$ on $\mathbb{R}^4$, and $F = dA$.

1. Compute $dA$, and read off $B = \operatorname{curl} \vec{A}$ and $E = -\nabla \phi - \partial_t \vec{A}$.
2. Use $d(dA) = 0$ and @prop:dfm-maxwell to show that these $E$ and $B$ satisfy the two homogeneous Maxwell equations. Which identities of vector calculus did you use?
3. Show that $A + df$ gives the same $E$ and $B$, and write the change of $\phi$ and $\vec{A}$.
4. Find a potential for the constant fields $E = (0, 0, 1)$ and $B = (0, 0, 2)$.
:::

::: exercise exr:dfm-canonical-nondegenerate {level=3}
1. Let $\tilde{q}$ be a second chart of $M$, and $\tilde{p}$ the momenta of the canonical chart of $T^*M$ that it gives. Show that $\tilde{p}_j = \sum_i p_i \, \partial q^i / \partial \tilde{q}^j$, and check $\sum_j \tilde{p}_j \, d\tilde{q}^j = \sum_i p_i \, dq^i$ directly.
2. Let $\omega$ be a $2$-form on a vector space of dimension $2n$. Show that if $\omega^n \ne 0$, then $\omega$ is nondegenerate.
3. Use part 2 and @eq:dfm-canonical to give a second proof that $-d\lambda$ is nondegenerate.
:::

::: exercise exr:dfm-cartan1899 {level=4 source=cartan1899}
Pfaff's problem asks for the least number of functions in which a $1$-form can be written. Cartan's paper of 1899 solved it with the exterior derivative. A form $\alpha = f \, dg$ needs two functions.

1. Show that $\alpha \wedge d\alpha = 0$ when $\alpha = f \, dg$.
2. Let $\alpha = dz - p \, dx$ on $\mathbb{R}^3$ with the coordinates $(x, z, p)$. Compute $d\alpha$ and $\alpha \wedge d\alpha$, and conclude that $\alpha$ is not of the form $f \, dg$ on any open set.
3. Find functions with $\alpha = dg_1 + f \, dg_2$.
4. Read the first sections of [@cartan1899]. How does Cartan write the derived form of a Pfaffian expression?
:::

::: exercise exr:dfm-maxwell1865 {level=4 source=maxwell1865}
Let $E = (\cos(z - t), 0, 0)$ and $B = (0, \cos(z - t), 0)$.

1. Check $dF = 0$ and $d{\star}F = 0$ for their field form, with @eq:dfm-maxwell-df and @eq:dfm-minkowski-star.
2. Show that in a region with $\rho = 0$ and $J = 0$, each component of $E$ satisfies the wave equation $\partial_t^2 E = \Delta E$. Use $\operatorname{curl} \operatorname{curl} = \nabla \operatorname{div} - \Delta$.
3. In [@maxwell1865], Part VI, Maxwell derives such waves and compares their speed with the speed of light. Which numbers does he compare?
:::

::: exercise exr:dfm-compute {level=2 compute=true}
The package `examples/G4/forms` stores a form on $\mathbb{R}^n$ as a map from index sets to polynomials (@alg:dfm-exterior-algebra, @alg:dfm-d).

1. Build $w = x_1 x_2 \, dx_3 + x_4^2 \, dx_1$ on $\mathbb{R}^4$ with `NewForm` and `Plus`, and print `w.D()` and `w.D().D()`. Check the first by hand.
2. Use `RandomForm` to test $d \circ d = 0$ on $200$ random forms of the degrees $0$ to $3$ on $\mathbb{R}^4$, with coefficients of degree at most $4$.
3. Use `Lie`, `Interior` and `D` to test Cartan's formula on $100$ random forms of the degrees $0$ to $4$, with random polynomial fields.
4. Compute $\omega \wedge \omega$ for $\omega = dx_1 \wedge dx_3 + dx_2 \wedge dx_4$, and compare it with @eq:dfm-canonical.
:::

::: exercise exr:dfm-lean {level=2 lean=true}
In Mathlib, a $k$-form on a normed space $E$ is a map `E → E [⋀^Fin k]→L[ℝ] ℝ` to continuous alternating maps, and `extDeriv` is its exterior derivative. Prove that $d \circ d = 0$ for a form of class $C^2$.

```lean
example {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] {k : ℕ}
    (ω : E → E [⋀^Fin k]→L[ℝ] ℝ) (hω : ContDiff ℝ 2 ω) :
    extDeriv (extDeriv ω) = 0 := by
  sorry
```
:::

::: lean exr:dfm-lean
:::
