---
title: Solutions
---

## Check yourself

::: answer chk:stk-orientation
1. $(e_2, e_3, e_1)$ is a cyclic permutation, with the determinant $1$, so it has the orientation of $(e_1, e_2, e_3)$. The swap $(e_2, e_1, e_3)$ has the determinant $-1$, so it does not.
2. On the strip $\pi < t < 2\pi$ the two charts agree, and the transition is the identity, with the determinant $1$. A point with $0 < t < \pi$ is $[t, v] = [t + 2\pi, -v]$, so there the transition is $(t, v) \mapsto (t + 2\pi, -v)$, with the determinant $-1$.
3. Yes. The antipodal map $a$ has $da_p = -I$, and the outward normal at $-p$ is $-p$. So $\det(-p, -v_1, -v_2, -v_3) = (-1)^4 \det(p, v_1, v_2, v_3)$, and positive bases go to positive bases.
:::

::: answer chk:stk-volume-forms
1. On $\mathbb{R}^3$ it is $0$ at the origin, so it is not a volume form there. On $S^2$ it takes the value $\det(p, v, w)$ on $v, w \in T_pS^2$, the area form of @eq:dfm-area-form, which is never $0$. So its pullback is a volume form on $S^2$.
2. On the line $t = 1$ the outward vector is $\partial_t$, and $(\partial_t, \partial_v)$ is positive, so the line runs upward, in the direction $\partial_v$. On $t = 0$ the outward vector is $-\partial_t$, and $(-\partial_t, -\partial_v)$ is positive, so this line runs downward.
3. The map is the restriction of the linear map $r$ with $\det r = -1$, and the outward normal at $r(p)$ is $r(p)$. So $\det(r(p), r(v), r(w)) = -\det(p, v, w)$, and positive bases go to negative bases.
:::

::: answer chk:stk-hypersurfaces
1. The hyperboloid is the level set $f = 1$ of $f = x^2 + y^2 - z^2$, with $\nabla f = 2(x, y, -z) \ne 0$ on it. So $N = (x, y, -z) / \sqrt{x^2 + y^2 + z^2}$ by @prop:stk-level-set-orientable.
2. The ray $(0.5, s)$, $s > 0$, meets the circle once, at $(0.5, \sqrt{3}/2)$, and it is not tangent there. So $W(x) = 1$, and $x$ is inside.
3. The closed Möbius band has a boundary, so the degree modulo $2$ of $u_x$ is not defined, and part 1 of @lem:stk-crossing fails. A path can go around the edge from $p + s\nu$ to $p - s\nu$ without meeting the band.
:::

::: answer chk:stk-integration
1. With $c(t) = (\cos t, \sin t)$ the pullback is $(\cos^2 t + \sin^2 t) \, dt = dt$, so the integral is $2\pi$. The chart $c(-t)$ pulls the form back to $-dt$, with the integral $-2\pi$. This chart is negative, so @eq:stk-change-sign takes the minus sign, and the integral of the form is $2\pi$ again.
2. $G^*(dx \wedge dy) = r \, dr \wedge dt$ with $r > 0$, so $G$ preserves the orientation. Its image misses the radius $t = 0$, a set of measure zero. So $\int \omega = \int_0^{2\pi} \int_0^1 r \, dr \, dt = \pi$.
3. With compact support, only finitely many terms of @eq:stk-integral-sum are not $0$, and each is an integral of a bounded function over a bounded set. For $\omega = dx$ on $\mathbb{R}$ and a partition of unity $\{\rho_k\}_{k \in \mathbb{Z}}$ with $\operatorname{supp} \rho_k \subseteq (k - 1, k + 1)$, each $\int \rho_k \, dx$ is positive, and the sum has infinitely many such terms.
:::

::: answer chk:stk-stokes
1. Here $d\omega = \cos t \, dt$, with $\int_0^{2\pi} \cos t \, dt = 0$. The boundary is $\{2\pi\}$ with the sign $+1$ and $\{0\}$ with the sign $-1$, so the right side is $\sin 2\pi - \sin 0 = 0$.
2. $d\omega = -dy \wedge dx = dx \wedge dy$, so the left side is the area $\pi$. By @prop:stk-boundary-sphere the circle runs counterclockwise, and $c^*\omega = \sin^2 t \, dt$, with the integral $\pi$.
3. Yes. The circle is compact without boundary, and $\int_{S^1} (x \, dy - y \, dx) = 2\pi \ne 0$, so the form is not exact.
:::

::: answer chk:stk-classical
1. $\operatorname{div} \mathbf{F} = 3$, so the flux is $3 \cdot \frac{4}{3}\pi = 4\pi$.
2. At $(1, 0, h)$ the normal is $e_1$, and the outward vector of the side at its top edge is $e_3$. The positive tangent $v$ has $\det(e_1, e_3, v) > 0$, so $v = -e_2$. This is clockwise seen from above.
3. The form has $d\big(\frac12(x \, dy - y \, dx)\big) = dx \wedge dy$, and $\frac12 \int_{S^1} (x \, dy - y \, dx) = \frac12 \cdot 2\pi = \pi$.
:::

::: answer chk:stk-riemannian
1. $\det g = \cosh^2 u$, so $dV_g = \cosh u \, du \wedge dv$.
2. With $\sqrt{g} = \sin\varphi$ and $g^{\varphi\varphi} = 1$, $\Delta f = \frac{1}{\sin\varphi} \partial_\varphi(\sin\varphi \cdot (-\sin\varphi)) = -2\cos\varphi$. This is $\Delta z = -2z$, as in @ex:stk-cap.
3. By @thm:stk-divergence with $\partial M = \varnothing$. Also, $(\operatorname{div} X) \, dV_g = \mathcal{L}_X dV_g = d(i_X dV_g)$ by Cartan's formula, which is exact, so @prop:stk-exact-zero applies.
:::

## Exercises

::: solution exr:stk-circle-xdy
The chart $c$ gives $\int_0^{2\pi} \cos^2 t \, dt = \pi$. The second chart is positive and misses one point, so @lem:stk-null-sets applies, and the pullback is $2\cos^2 2t \, dt$, with $\int_0^{\pi} 2\cos^2 2t \, dt = \pi$. By @prop:stk-green with $P = 0$ and $Q = x$, the integral is the area $\pi$ of the disc.
:::

::: solution exr:stk-annulus
1. At $(2, 0)$ the outward vector is $e_1$, and $(e_1, v)$ is positive for $v = e_2$. At $(1, 0)$ the outward vector is $-e_1$, and $(-e_1, v)$ is positive for $v = -e_2$. So the outer circle runs counterclockwise and the inner circle clockwise.
2. $d(x \, dy) = dx \wedge dy$, so the left side is $4\pi - \pi = 3\pi$. The outer circle gives $\int_0^{2\pi} 4\cos^2 t \, dt = 4\pi$, and the clockwise inner circle gives $-\pi$. The sum is $3\pi$.
:::

::: solution exr:stk-rp1
For $n = 1$, which is odd, @prop:stk-projective gives the orientability. For the second way, $t \mapsto t + \pi$ changes $(\cos t, \sin t)$ to its negative and leaves $(\cos 2t, \sin 2t)$ fixed, so the map is well defined. It is one to one and onto. In the chart $t \in (\alpha, \alpha + \pi)$ of $\mathbb{R}P^1$ and an angle chart of $S^1$, it is $t \mapsto 2t$, a local diffeomorphism. So $\mathbb{R}P^1$ is diffeomorphic to $S^1$, which is orientable.
:::

::: solution exr:stk-preserving
The antipodal map of $S^1$ is the rotation by $\pi$, which preserves the orientation. The reflection of $S^2$ reverses it (@sec:stk-volume-forms, check 3). The swap of $T^2$ has the Jacobian matrix $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ in the angle charts, with the determinant $-1$, so it reverses the orientation. The last map has the matrix $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$, with the determinant $1$, so it preserves it.
:::

::: solution exr:stk-rp2-mobius
1. A point $[p]$ is not in $C$ exactly when $z^2 < 1/2$ for $p = (x, y, z) \in S^2$, that is, when $p$ and $-p$ lie in the band $|z| < 1/\sqrt{2}$.
2. Let $z(v) = \tanh(v)/\sqrt{2}$ and $\Psi(t, v) = \big(\sqrt{1 - z^2} \cos\frac{t}{2}, \sqrt{1 - z^2} \sin\frac{t}{2}, z\big)$. Then $\Psi(t + 2\pi, -v) = -\Psi(t, v)$, so $\pi \circ \Psi$ gives a map $E_1 \to \mathbb{R}P^2 \setminus C$. It is onto. Two points of $\mathbb{R}^2$ have the same image exactly when they differ by a power of $(t, v) \mapsto (t + 2\pi, -v)$, so the map is one to one. It is a local diffeomorphism, since $\Psi$ is an immersion into the band and $\pi$ is a local diffeomorphism.
3. An open subset of an orientable manifold is orientable, with the restricted orientation. By part 2 and @prop:stk-mobius, $\mathbb{R}P^2 \setminus C$ is not orientable, so $\mathbb{R}P^2$ is not.
:::

::: solution exr:stk-sphere-radius
1. At $p \in S_r$ the outward unit normal is $p / r$, and $\Phi_p(v, w) = \det(p, v, w) = r \det(p/r, v, w)$, which is $r$ times the area form.
2. $d\Phi = 3 \, dx \wedge dy \wedge dz$, so by @prop:stk-gauss the area is $\frac{1}{r} \cdot 3 \cdot \frac{4}{3}\pi r^3 = 4\pi r^2$. In the spherical chart the area form is $r^2 \sin\varphi \, d\varphi \wedge d\theta$, with the same integral.
3. By part 2 the integral is $r \cdot 4\pi r^2 / r^3 = 4\pi$. The form $\eta = \Phi / |x|^3$ on $\mathbb{R}^3 \setminus \{0\}$ restricts to $\Phi / r^3$ on $S_r$. With $f = |x|^{-3}$, $d(f\Phi) = (x \cdot \nabla f + 3f) \, dx \wedge dy \wedge dz = 0$, since $f$ is homogeneous of degree $-3$. The boundary of the shell is $S_{r_2}$ with the outward orientation and $S_{r_1}$ with the inward one. So @thm:stk-stokes gives $0 = \int_{S_{r_2}} \eta - \int_{S_{r_1}} \eta$.
:::

::: solution exr:stk-torus-angles
1. The chart $\psi$ on $(0, 2\pi)^2$ misses two circles, a set of measure zero. A computation gives $\psi_u \times \psi_v = r(R + r\cos v)(\cos u \cos v, \sin u \cos v, \sin v)$, a positive multiple of $N$, so $\psi$ is positive. By @lem:stk-null-sets, $\int_T du \wedge dv = 4\pi^2$.
2. $\mu(\psi_u, \psi_v) = \det(N, \psi_u, \psi_v) = |\psi_u \times \psi_v|$, so $\mu = r(R + r\cos v) \, du \wedge dv$. Then $\int_T z^2 \mu = \int_0^{2\pi} \int_0^{2\pi} r^3 \sin^2 v \, (R + r\cos v) \, du \, dv = 2\pi^2 R r^3$, since $\int_0^{2\pi} \sin^2 v \cos v \, dv = 0$.
3. If $du \wedge dv = d\eta$, then @prop:stk-exact-zero gives $\int_T du \wedge dv = 0$, which contradicts part 1.
:::

::: solution exr:stk-green-area
1. With $(a\cos t, b\sin t)$, $x \, dy - y \, dx = ab \, dt$, so the area is $\frac12 \cdot 2\pi ab = \pi ab$.
2. In polar coordinates $x \, dy - y \, dx = r^2 \, dt$, so the area is $\frac12 \int_0^{2\pi} (1 + \cos t)^2 \, dt = \frac12 (2\pi + \pi) = \frac{3\pi}{2}$. Remove the disc of radius $\epsilon$ at the cusp. The rest $D_\epsilon$ has a boundary with two corners, and Green's formula holds on it, as in @exr:stk-square-corners. As $\epsilon \to 0$ the area of $D_\epsilon$ tends to the area of $D$, and the integral over the small arc is at most $\frac12 \epsilon^2 \cdot 2\pi$, which tends to $0$.
:::

::: solution exr:stk-s3-volume
1. $\psi_\eta = (-\sin\eta \cos a, -\sin\eta \sin a, \cos\eta \cos b, \cos\eta \sin b)$, $\psi_a = \cos\eta \, (-\sin a, \cos a, 0, 0)$ and $\psi_b = \sin\eta \, (0, 0, -\sin b, \cos b)$. Their dot products are $0$, and their lengths are $1$, $\cos\eta$ and $\sin\eta$. So $\sqrt{\det g} = \cos\eta \sin\eta$.
2. By @lem:stk-null-sets, $\operatorname{Vol}(S^3) = (2\pi)^2 \int_0^{\pi/2} \cos\eta \sin\eta \, d\eta = 4\pi^2 \cdot \frac12 = 2\pi^2$.
:::

::: solution exr:stk-green-sphere
1. $\int_{S^2} z^2 \, dA = \int_0^{2\pi} \int_0^{\pi} \cos^2\varphi \sin\varphi \, d\varphi \, d\theta = 2\pi \cdot \frac{2}{3} = \frac{4\pi}{3}$.
2. With $f = h = z$ and no boundary, @eq:stk-green-first gives $\int_{S^2} |\operatorname{grad} z|^2 \, dA = -\int_{S^2} z \, \Delta z \, dA = 2 \int_{S^2} z^2 \, dA = \frac{8\pi}{3}$. Also $|\operatorname{grad} z|^2 = 1 - z^2$, and $\int_{S^2} (1 - z^2) \, dA = 4\pi - \frac{4\pi}{3} = \frac{8\pi}{3}$.
:::

::: solution exr:stk-square-corners
1. The outward vectors are $-e_2$, $e_1$, $e_2$ and $-e_1$ on the bottom, right, top and left sides. So the bottom runs to the right, the right side up, the top to the left and the left side down: the boundary runs counterclockwise.
2. $d\omega = (\partial_x R - \partial_y P) \, dx \wedge dy$. By Fubini and the fundamental theorem of calculus, $\int_Q \partial_x R = \int_0^1 (R(1, y) - R(0, y)) \, dy$, which is the integral of $R \, dy$ over the right side plus the left side, run downward. The form $R \, dy$ is $0$ on the horizontal sides. In the same way $-\int_Q \partial_y P = \int_0^1 P(x, 0) \, dx - \int_0^1 P(x, 1) \, dx$, the integral of $P \, dx$ over the bottom and the top, run to the left.
3. Write $\omega = \sum_i f_i \, dx^1 \wedge \dots \wedge \widehat{dx^i} \wedge \dots \wedge dx^n$, so $d\omega = \sum_i (-1)^{i - 1} \partial_i f_i \, dx^1 \wedge \dots \wedge dx^n$. On the faces $x^i = 0$ and $x^i = 1$ only the term $f_i$ is not $0$. The outward vector $\pm e_i$ moves to the front past $i - 1$ vectors, so these faces have the signs $(-1)^i$ and $(-1)^{i - 1}$ in the coordinates $x^j$, $j \ne i$. Fubini in $x^i$ gives $\int (-1)^{i-1} \partial_i f_i = (-1)^{i-1} \int (f_i|_{x^i = 1} - f_i|_{x^i = 0})$, which is the sum over the two faces.
:::

::: solution exr:stk-lie-orientable
1. $L_g$ is a diffeomorphism with the inverse $L_{g^{-1}}$, so $d(L_g)_e$ is an isomorphism, and $E_i(g) = d(L_g)_e E_i(e)$ is a basis.
2. In a chart the components of the smooth fields $E_1, \dots, E_n$ form a smooth matrix that is invertible at each point. The rows of its inverse give smooth $1$-forms $\theta^i$ with $\theta^i(E_j) = \delta^i_j$. Then $\mu = \theta^1 \wedge \dots \wedge \theta^n$ has $\mu(E_1, \dots, E_n) = 1$, so it is a volume form, and $G$ is orientable by @thm:stk-volume-form-orientable.
3. $SO(3)$ is a Lie group, so it is orientable. @thm:smf-so3 and @prop:smf-so3-ball identify it with $\mathbb{R}P^3$, which is orientable by @prop:stk-projective since $3$ is odd.
:::

::: solution exr:stk-klein-cover
1. A computation gives $a b a^{-1} = b^{-1}$, so each element of the group is $(t, v) \mapsto (t + 2\pi k, (-1)^k v + 2\pi l)$, with the Jacobian determinant $(-1)^k$. The map to $(-1)^k$ is a homomorphism onto $\{\pm 1\}$. Its kernel, the elements with $k$ even, has index $2$, and it is generated by $a^2(t, v) = (t + 4\pi, v)$ and $b$.
2. The kernel is the group of the translations by $4\pi\mathbb{Z} \times 2\pi\mathbb{Z}$, so the quotient is a torus. Send its point $[t, v]$ to $([t, v]_K, o)$, where $o$ is the image of the standard orientation of $\mathbb{R}^2$. The kernel preserves this orientation, so the map is well defined. The element $a$ reverses it, so the two preimages $[t, v]$ and $[t + 2\pi, -v]$ go to the two different orientations, and the map is one to one and onto. In charts it is the identity, as in @ex:stk-projective-cover.
3. Yes. Suppose $\widetilde{M}$ has a component $U$. Over a chart domain $V$ that is connected, each of the two sets $V^\pm$ is connected, so it lies in $U$ or misses it. So the number of points of $\pi^{-1}(p) \cap U$ is locally constant, and constant on $M$. If it is $2$, then $U = \widetilde{M}$. If it is $1$, then $p \mapsto$ the orientation of the point of $U$ over $p$ is a continuous orientation of $M$, which does not exist.
:::

::: solution exr:stk-outward-normal
1. By the separation theorem, $p$ is a boundary point of both components. In the cylinder $C$ at $p$, the points above the graph and below it form two connected sets, and each component meets one of them. So the two sets lie in different components, and exactly one of the two unit normals points into the unbounded component.
2. In $C$, let the set above the graph lie in the unbounded component. For $q \in M \cap C$, the normal $(-\nabla h, 1) / \sqrt{1 + |\nabla h|^2}$ points above the graph, so it is $N(q)$. This normal is continuous in $q$.
3. The proof of @thm:stk-jordan-brouwer starts from the normal field of @thm:stk-compact-hypersurface, so this proof is circular. To break the circle, prove the separation theorem without a normal field. There are at least two components, since $W(p + s\nu) \ne W(p - s\nu)$ by @lem:stk-crossing part 3. There are at most two, since the set of points $q \in M$ whose two local sides lie in the components of the two local sides at $p$ is open and closed in $M$. This route uses part 3 of the lemma, as Samelson's proof does.
:::

::: solution exr:stk-katz1979
1. Question 8 asks to show that $\iint_S (\operatorname{curl} \mathbf{F}) \cdot \mathbf{N} \, dA = \int_{\partial S} \mathbf{F} \cdot \mathbf{T} \, ds$, for a field $\mathbf{F} = (X, Y, Z)$, a bounded surface $S$ with the normal $\mathbf{N}$, and its edge. In the language of @prop:stk-classical-stokes, this is $\int_S d\omega_{\mathbf{F}} = \int_{\partial S} \omega_{\mathbf{F}}$.
2. The classical statements leave implicit that the surface is two-sided and compact, that it and its edge are smooth, and how the direction of the edge matches the normal. @thm:stk-stokes asks for an oriented manifold with boundary and a form with compact support, and @def:stk-boundary-orientation fixes the direction: the outward vector comes first.
3. For $\mathbf{F} = (P, Q, R)$ Ostrogradsky's formula is $\iiint_D \operatorname{div} \mathbf{F} \, dV = \iint_{\partial D} (P \cos\lambda + Q \cos\mu + R \cos\nu) \, dA$, where $\cos\lambda$, $\cos\mu$ and $\cos\nu$ are the components of $\mathbf{N}$. By @lem:stk-dictionary the right side is $\int_{\partial D} \Phi_{\mathbf{F}}$, and the left side is $\int_D d\Phi_{\mathbf{F}}$.
:::

::: solution exr:stk-samelson1969
1. Compactness gives the uniform $s_0$ of @lem:stk-crossing part 2, through a convergent subsequence. If $M$ is a closed subset, the same argument on $M \cap \bar B_k$ gives a constant $s_k > 0$ that works for the points of $M$ in the ball $B_k$ of radius $k$. A continuous function $s_0(p) \le s_{k+1}$ on $M \cap \bar B_k$, built with a partition of unity, replaces $s_0$. The count $W$ also uses compactness, since $\deg_2 u_x$ needs a compact $M$. For a closed $M$, replace it by the parity of the crossings of a path from a fixed point, which is invariant under homotopies that keep the ends fixed.
2. The open band is the image of $|v| < 1/2$ under @eq:surf-mobius. The points $\mathbf{r}(u, v)$ with $v \to 1/2$ converge to points of the edge, which are not in the open band. So it is not closed.
3. $\mathbb{R}P^2$ is compact, so its image is compact and closed. If the image were an embedded submanifold, it would be a compact hypersurface without boundary, orientable by @thm:stk-compact-hypersurface. A diffeomorphism carries an orientation back, which contradicts @prop:stk-projective.
:::

::: solution exr:stk-compute
1. $\operatorname{div} \mathbf{F} = 3x^2$, and $\iiint_{|x| \le 1} 3x^2 \, dV = \int_0^1 r^2 \cdot 4\pi r^2 \, dr = \frac{4\pi}{5}$. `SphereIntegral` gives this value to rounding error, as `TestSphereExact` checks.
2. For $20$ random fields of degree at most $4$ (seed $1$), with $8$ panels of $12$ nodes, the largest difference is about $1.5 \times 10^{-14}$. The integrands in the charts are smooth, so the error of the Gauss-Legendre rule falls fast with the number of nodes.
3. The angle chart is positive, and the surface lies outside the removed disc in the chart. So the outward vector at the circle points into the disc, and the circle runs clockwise, as the inner circle of @exr:stk-annulus does. So the code takes minus the counterclockwise integral. The sum of the two sides over the hole and over its complement is $\int_T d\omega = 0$.
4. The error is $-7.2$ with $1$ panel of $2$ nodes, $-1.8 \times 10^{-3}$ with $4$ nodes and $-6.6 \times 10^{-8}$ with $6$ nodes. From $2$ panels of $6$ nodes on it stays near $-7.6 \times 10^{-9}$ ($3.4 \times 10^{-11}$ relative), the error of the finite differences in `SO3Density`. `TestSO3` checks the density at one point only, and the volume to $10^{-8}$.
:::

::: solution exr:stk-lean
```lean
example (f f' : ℝ → ℝ) (a b : ℝ) (hf : ∀ x ∈ Set.uIcc a b, HasDerivAt f (f' x) x)
    (hint : IntervalIntegrable f' MeasureTheory.volume a b) :
    ∫ x in a..b, f' x = f b - f a := by
  exact intervalIntegral.integral_eq_sub_of_hasDerivAt hf hint
```
The file was checked against Mathlib.
:::
