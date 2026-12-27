---
title: Solutions
---

## Check yourself

::: answer chk:lagr-opening
1. The first surface is spanned by $(1, 1, 0, 0)$ and $(0, 0, 1, -1)$ in the order $(q_1, q_2, p_1, p_2)$. The value of $\omega_0$ is $1 - 1 = 0$, so yes. In the second case the value is $1 + 1 = 2$, so no.
2. The matrix with the rows $(a, b)$ and $(c, d)$ must be symmetric, so $b = c$. Then $S = \frac12(aq_1^2 + 2bq_1q_2 + dq_2^2)$.
3. The level $H_1 = 1$ contains the upper equilibrium $q_1 = \pi$, $p_1 = 0$, and two curves cross there. So near the points of $L$ over this equilibrium the set $L$ consists of two surfaces that cross along a curve.
:::

::: answer chk:lagr-definition
1. The vectors of $T_xL$ and no others. The space $T_xL$ is isotropic of dimension $n$, so it is equal to its symplectic complement.
2. The map $(q, p) \mapsto (2c - q, p)$. It turns the sign of $\omega_0$, and its fixed points are the fiber $q = c$.
3. The circle has the dimension $1 < 2$. It is isotropic, and it is not Lagrangian and not coisotropic. The sphere $S^3$ is a hypersurface, so it is coisotropic and nothing else.
4. The functions $\pi|z_1|^2$ and $\pi|z_2|^2$, with the values $1$ and $2$.
:::

::: answer chk:lagr-cotangent
1. We have $d\alpha = (a - 1)\,dq_1 \wedge dq_2$. So $a = 1$ and $b$ is arbitrary, with $S = q_1q_2 + bq_1$.
2. The equations $2q_1q_2 = 0$ and $q_1^2 = 0$ give $q_1 = 0$. So the common points are all $(0, q_2, 0, 0)$, a line.
3. It consists of the pairs of a point of $K$ and a covector that is zero on the direction of $K$. The fibers have the dimension $2$, and $N^*K$ has the dimension $3$.
4. No. On a conormal bundle $\lambda$ is zero, but on the graph of $\alpha$ it gives $s_\alpha^*\lambda = \alpha \ne 0$.
:::

::: answer chk:lagr-weinstein
1. In step 1, for $T_xL \cap N_x = 0$ and for the claim that $N_x$ is Lagrangian. In step 2, where the kernel is $(T_xL)^\omega = T_xL$. In step 3, where the first and the last term are $0$.
2. With the other sign the middle terms become $\alpha(v) - \beta(u)$, which is minus the form of the model. The two forms do not agree along $L$, and step 4 is not possible.
3. In the coordinates $(t, p)$ of @eq:lagr-torus-neighborhood it is the identity. In $\mathbb{C}^2$ it takes $z_j$ to $w_j = \sqrt{(1 + p_j)/(a_j + p_j)}\;z_j$, where $a_1 = a$, $a_2 = b$ and $p_j = \pi|z_j|^2 - a_j$.
4. No. The normal bundle of the curve is isomorphic to $T^*S^1$ by @cor:lagr-normal, so it is trivial. The normal bundle of the middle curve of the Möbius band is not trivial. Also, an area form orients the surface.
:::

::: answer chk:lagr-near-identity
1. @thm:lagr-weinstein needs a compact $\Delta$. Then compactness gives that the graphs of $\psi_k$ lie in $U$ for large $k$, and it gives @lem:lagr-near-diffeo.
2. Let $m = X + iY$ be the midpoint of $z$ and $e^{i\delta}z$. Then $e^{i\delta}z - z = 2i\tan(\frac\delta2)\,m$. So $Q - q = -2\tan(\frac\delta2)Y$ and $P - p = 2\tan(\frac\delta2)X$. Hence $\alpha = -2\tan(\frac\delta2)(X\,dX + Y\,dY)$, the differential of $-\tan(\frac\delta2)(X^2 + Y^2)$.
3. The form $\alpha_\psi$ is closed and has no zero. An exact form on a closed manifold has zeros, where the function is largest. So $\alpha_\psi$ is not exact, and $H^1(M) \ne 0$.
4. Yes. Let $\psi_t$ belong to $t\alpha_\psi$, with the field $X_t$. As in the proof of @thm:lagr-small-fixed-points, $\partial_t\lambda_t = \psi_t^*(i_{X_t}\omega) + da_t$. Here $\lambda_t = h_t^*(t\alpha_\psi)$ with $h_t = \pi \circ F_t$, and this is exact for each $t$. So $i_{X_t}\omega$ is exact for each $t$, and @lem:hflw-primitive gives a Hamiltonian that is smooth in $t$.
:::

::: answer chk:lagr-self-intersection
1. If we reverse $L$, both bases change their orientation, and each sign stays. If we reverse $M$, each sign changes, and so does the number.
2. For $n = 1, 3, 5$, because $\chi(S^n) = 1 + (-1)^n$.
3. No. If $\varphi_H(L) \cap L = \emptyset$, then the maps $\varphi_H^s|_L$ are a push-off without common points, and $L \cdot L = 0$. But $L \cdot L = -\chi(S^2) = -2$.
4. The torus has $\chi = 0$, so the number is $0$. For the second way move the first factor to the circle at the height $\frac s2$ and keep the second factor. At $s = 1$ there are no common points, so the sum is $0$ again.
:::

::: answer chk:lagr-exact
1. Those with $\int_0^1 u(q)\,dq = 0$, since $\lambda = u\,dq$ on the curve.
2. No. The integral over the circle $j$ is $-a_j$ if the circle runs counterclockwise.
3. The area is multiplied by $c^2$, so each lobe has the area $\frac23c^2$.
4. The Whitney sphere is not embedded. It has a double point.
:::

::: answer chk:lagr-area-class
1. The area is $-3\pi r^2$, and the index is $-6$.
2. The index is $0$. We have $z(\pi - t) = -z(t)$, so $z'(\pi - t) = z'(t)$. The direction of $z'$ is the same at $t$ and at $\pi - t$, so its degree $k$ satisfies $k = -k$.
3. No. Here $d = 2$ and $a' - a = 1$, which is not a multiple of $2$. So @prop:lagr-product-tori is enough. Chekanov's theorem also excludes it, since the minima are $1$ and $2$.
4. The two discs have different areas. If $D$ is the smaller closed disc and $B$ the larger open one, then $\varphi(B) \setminus D$ has a positive area, and there is no contradiction.
:::

## Exercises

::: solution exr:lagr-four-planes
A plane is Lagrangian if $\omega_0(u, w) = 0$ for a basis $u, w$. The first plane has $\omega_0(\partial_{q_1}, \partial_{p_2}) = 0$, so yes. The second has the basis $\partial_{q_1} + \partial_{q_2}$, $\partial_{p_1} + \partial_{p_2}$ with the value $2$, so no. The third is the graph of the symmetric matrix with the rows $(0, 1)$ and $(1, 0)$, so yes. The fourth is the graph of the matrix with the rows $(0, -1)$ and $(1, 0)$, which is not symmetric. The basis $\partial_{q_1} + \partial_{p_2}$, $\partial_{q_2} - \partial_{p_1}$ has the value $-1 - 1 = -2$, so no.
:::

::: solution exr:lagr-curves
The surface has the dimension $2$, so $n = 1$, and the curve has the dimension $1 = n$. Two vectors $u, w$ of one line are multiples $u = av$, $w = bv$, so $\omega(u, w) = ab\,\omega(v, v) = 0$. In a manifold of dimension $2n$ with $n \ge 2$ a curve does not have the dimension $n$. So it is isotropic but never Lagrangian.
:::

::: solution exr:lagr-line-graph
The graph is the line $p = 2q$, and $S = q^2$. The number $S(c) - S(0) = \int_0^c 2q\,dq = c^2$ is the area between the graph and the zero section over the interval from $0$ to $c$. It is a triangle with the sides $c$ and $2c$. The graph meets the zero section only at $q = 0$, the critical point of $S$.
:::

::: solution exr:lagr-cylinder-circle
1. On $L$ we have $\lambda = u\,dq$. This is exact exactly if $\int_0^1 u\,dq = 0$. The integral is the area of the part above the zero section minus the area of the part below. So it is $0$ exactly if the two areas are equal.
2. Let $S(q) = \int_0^q u$, a function with period $1$. Let $\chi$ be a smooth function of $p$ with compact support and $\chi(p) = 1$ for $|p| \le \max|u| + 1$. Put $H(q, p) = -\chi(p)S(q)$. As long as $|p| \le \max|u| + 1$, the equations are $q' = 0$ and $p' = u(q)$. So the point $(q, 0)$ moves to $(q, tu(q))$, which stays in this region for $0 \le t \le 1$. At $t = 1$ we get $L$.
:::

::: solution exr:lagr-local-function
Let $s \colon U \to L$ be the inverse of $\pi|_L$. Then $s(q) = (q, \alpha_q)$ for a smooth $1$-form $\alpha$ on $U$, and $L = \Gamma_\alpha$. By @prop:lagr-graph, applied to the manifold $U$, the form $\alpha$ is closed. In a neighborhood that is diffeomorphic to a ball it is exact by @thm:drc-poincare-lemma, so $\alpha = dS$ there. One function on all of $U$ exists exactly if the class $[\alpha] \in H^1(U)$ is $0$. By @prop:lagr-tautological this means that $L$ is exact. If $H^1(U) = 0$, it always holds.
:::

::: solution exr:lagr-conormal-point
For $K = \{ x \}$ the space $T_xK$ is $0$, so there is no condition on $p$, and $N^*K = T_x^*Q$. In general the fiber of $N^*K$ over a point $q \in K$ is a vector space of dimension $n - \dim_q K$, and it is a closed subset of $N^*K$. If $N^*K$ is compact, each fiber is compact, so its dimension is $0$. Then $\dim K = n$, and $N^*K$ is a copy of $K$ in the zero section. So $K$ is compact and open in $Q$. The submanifolds with a compact conormal bundle are the unions of finitely many compact components of $Q$.
:::

::: solution exr:lagr-two-circles
The circles are curves in a surface, so they are Lagrangian, and so is the product. Let $a \ne 2\pi$. After a rotation we have $C_1 = \{ h = c \}$ with $a = 2\pi(1 - c)$, so $c \ne 0$. By @prop:lagr-equator there is a function $H$ on $S^2$ with $\varphi_H(C_1) \cap C_1 = \emptyset$. Take $K(u, v) = H(u)$ on the product. Its flow is $\varphi_H^t \times \mathrm{id}$. So $\varphi_K(C_1 \times C_2) = \varphi_H(C_1) \times C_2$, and this does not meet $C_1 \times C_2$. For $b \ne 2\pi$ use the second factor.
:::

::: solution exr:lagr-antidiagonal
The pullback of the form by $x \mapsto (x, -x)$ is $a\sigma - b\sigma$, since the antipodal map turns the sign of $\sigma$. So the antidiagonal is Lagrangian exactly if $a = b$. The pullback by $x \mapsto (x, x)$ is $(a + b)\sigma$, which is never $0$. For $a = b$ let $\tau(x, y) = (-y, -x)$. Then $\tau \circ \tau = \mathrm{id}$ and $\tau^*(\operatorname{pr}_1^*\sigma) = -\operatorname{pr}_2^*\sigma$, and the same with the factors exchanged. So $\tau$ turns the sign of the form. The fixed points are the pairs with $y = -x$.
:::

::: solution exr:lagr-characteristics
From $T_xL \subseteq T_xS$ we get $(T_xS)^\omega \subseteq (T_xL)^\omega = T_xL$. This is the first claim.

Near $x \in L$ let $v$ be a field on $S$ without zeros that spans the lines $(T_yS)^\omega$. By the first claim $v$ is tangent to $L$ at the points of $L$. So the orbit of $x$ for the field $v|_L$ on $L$ is also an orbit for $v$ on $S$, and orbits are unique. Hence the characteristic through $x$ is in $L$ near $x$. Let $c \colon I \to S$ be a parametrization of the whole characteristic with $c(0) \in L$. The set $\{ t : c(t) \in L \}$ is open by this argument, and it is closed, because $L$ is a closed subset of $S$. Since $I$ is connected, the set is $I$.

The torus $T(a, b)$ lies in the sphere $\pi(|z_1|^2 + |z_2|^2) = a + b$. The characteristics of the sphere are the circles $t \mapsto e^{it}z$. So the torus contains the circle $\{ e^{it}z \}$ through each of its points $z$.
:::

::: solution exr:lagr-displace-compact
Let $K$ lie in the closed ball of radius $R > 0$ around $0$. Choose a vector $a$ with $|a| = 3R$ and a function $\beta$ with compact support that is $1$ on the ball of radius $5R$ (@prop:pou-cutoff). Put $H(z) = \beta(z)\,\omega_0(a, z)$. On the ball of radius $5R$ we have $dH = \omega_0(a, \cdot)$, so $X_H = a$. For $z \in K$ and $0 \le t \le 1$ the point $z + ta$ has at most the norm $4R$, so it stays in this ball. Hence $\varphi_H(z) = z + a$, and $|z + a| \ge 3R - R = 2R$. So $\varphi_H(z) \notin K$.
:::

::: solution exr:lagr-genus-two
By @cor:lagr-euclidean such a surface has $\chi = 0$, but genus $2$ gives $\chi = 2 - 4 = -2$. In the cotangent bundle $T^*\Sigma$ of a surface $\Sigma$ of genus $2$ the zero section is a Lagrangian submanifold diffeomorphic to $\Sigma$. By @thm:lagr-self-intersection, $L \cdot L = -\chi(\Sigma) = 2$.
:::

::: solution exr:lagr-form-without-zeros
The map $T_{t\alpha}$ is a symplectomorphism, because $t\alpha$ is closed. It takes the zero section to $\Gamma_{t\alpha}$. A common point with the zero section is a point $q$ with $t\alpha_q = 0$, and there is none. On $T^n$ with $n \ge 1$ take $\alpha = dx_1$. A function $S$ on the closed manifold $Q$ has a maximum, and $dS = 0$ there. So a form without zeros is not exact, and $\Gamma_{dS}$ meets the zero section for each $S$.
:::

::: solution exr:lagr-torus-everywhere
1. By @thm:darb-darboux a point of the open set has a neighborhood in this set that is symplectomorphic to an open set $W$ of $\mathbb{R}^4$ with $0 \in W$. The set $W$ contains a ball of radius $r > 0$ around $0$. The points of $T(a, a)$ have the norm $\sqrt{2a/\pi}$. For small $a$ it is less than $r$, and the torus lies in the ball.
2. Take $T(a, a)$ for infinitely many small $a$. Two of them are disjoint, since $|z_1|$ is different. If a symplectomorphism of $\mathbb{R}^4$ maps $T(a, a)$ onto $T(b, b)$, then $a = b$ by @prop:lagr-product-tori.
3. Only the torus. It occurs by part 1. The space $\mathbb{R}^4$ is one of the manifolds, and by @cor:lagr-euclidean no other surface of this kind occurs there.
:::

::: solution exr:lagr-surgery
1. Consider $F \colon \gamma \times S^1 \to \mathbb{C}^2$, $F(\zeta, x) = \zeta x$. For $z = \zeta x$ we have $z_1^2 + z_2^2 = \zeta^2$. In a sector with an angle less than $\pi$ the map $\zeta \mapsto \zeta^2$ is one to one, and its inverse is continuous. So $\zeta$ depends continuously on $z$, and so does $x = z/\zeta$. Let $\dot\zeta$ be tangent to $\gamma$ and $\xi$ tangent to $S^1$ at $x$, so $x \cdot \xi = 0$. The derivative of $F$ takes the value $\dot\zeta x + \zeta\xi$. If it is $0$, the component along $x$ gives $\dot\zeta = 0$, and then $\xi = 0$. So $F$ is an immersion and a homeomorphism onto its image, and $\Sigma_\gamma$ is an embedded surface. With $\omega_0(v, w) = \operatorname{Im}\sum_j \bar v_jw_j$ we get $\omega_0(\dot\zeta x, \zeta\xi) = \operatorname{Im}(\bar{\dot\zeta}\zeta)\,x \cdot \xi = 0$. So $\Sigma_\gamma$ is Lagrangian.
2. Let the surface be $\mathbb{R}^2 \cup i\mathbb{R}^2$ in the ball of radius $2\varepsilon$. Choose a smooth curve $\gamma$ in the closed first quadrant without $0$ that is the positive real axis and the positive imaginary axis for $|\zeta| \ge \varepsilon$. Its sector has the angle $\frac\pi2$. For $|\zeta| \ge \varepsilon$ the surface $\Sigma_\gamma$ is $\mathbb{R}^2 \cup i\mathbb{R}^2$. So we can replace the two discs of radius $\varepsilon$ by the part of $\Sigma_\gamma$ in the ball, which is a cylinder. The result has no double point and is Lagrangian. Two discs have the Euler characteristic $2$ and a cylinder has $0$. So $\chi$ falls by $2$.
3. For $x \ne 0$ write $w(x, y) = (1 + iy)|x| \cdot \frac{x}{|x|}$. With $y = \sin t$ and $|x| = \cos t$ the first factor is the point $\cos t\,(1 + i\sin t)$ of the figure eight with $|t| < \frac\pi2$. So $\gamma$ is the right lobe without $0$. Replace the two ends of this curve near $0$ by an arc with positive real parts. The new closed curve is embedded and compact in the half plane $\operatorname{Re}\zeta > 0$, so its sector has an angle less than $\pi$. By part 1 it gives an embedded Lagrangian torus. This agrees with part 2, since $2 - 2 = 0$.
:::

::: solution exr:lagr-rotation-number
Let $u = \gamma'/|\gamma'|$, a unit complex number. The tangent line is $u\mathbb{R}$, so $\rho = u^2$. The degree of $u^2$ is twice the degree of $u$, and this is the claim. So only even numbers occur. All of them occur. A circle that runs $k$ times, $k \ne 0$, has the rotation number $k$ and the index $2k$, and the figure eight of @ex:lagr-figure-eight has the index $0$.
:::

::: solution exr:lagr-klein
1. Where $u$ is not a pole, $L$ is the graph of the smooth map $(\theta, h) \mapsto (-2\theta, \frac h2)$. Near the north pole write $u = (\rho e^{i\theta}, \sqrt{1 - \rho^2})$ with $-1 < \rho < 1$, where the first component is a point of the horizontal plane. The points of $L$ are
$$ F(\rho, \theta) = \bigl( (\rho e^{i\theta}, h) ,\; (re^{-2i\theta}, \tfrac h2) \bigr) , \qquad h = \sqrt{1 - \rho^2} , \quad r = \tfrac12\sqrt{3 + \rho^2} . $$
Negative $\rho$ give nothing new, since $F(-\rho, \theta + \pi) = F(\rho, \theta)$. For $\rho = 0$ we get the points of the closure with $u$ at the pole. If two pairs $(\rho, \theta)$ have the same image, then $e^{-2i\theta}$ is the same, so $\theta$ is the same up to $\pi$, and then $\rho$ is the same up to this change. So $F$ is one to one on the quotient by $(\rho, \theta) \sim (-\rho, \theta + \pi)$. The derivative in $\rho$ has the first component $e^{i\theta} \ne 0$ in the plane of $u$, and the derivative in $\theta$ has there $i\rho e^{i\theta}$, which is orthogonal to it. The derivative in $\theta$ has the component $-2ire^{-2i\theta} \ne 0$ in the plane of $v$. So the two are linearly independent, and $F$ is an immersion. The south pole is the same with $-h$. So the closure $L$ is the image of a compact surface under an injective immersion, and this is an embedded surface.
2. In the coordinates $(\theta, h)$ the pullback of $\sigma \oplus \sigma$ is $d\theta \wedge dh + d(-2\theta) \wedge d(\frac h2) = d\theta \wedge dh - d\theta \wedge dh = 0$. The points where $u$ is a pole are limits of such points, and the form is continuous on $L$. So it is $0$ on all of $L$.
3. The part of $L$ with $h \ge 0$ is the rectangle $-1 \le \rho \le 1$, $0 \le \theta \le \pi$ with $(\rho, \pi)$ glued to $(-\rho, 0)$. This is a Möbius band, and its boundary is the circle $h = 0$. The part with $h \le 0$ is a second one. So $L$ consists of two Möbius bands that are glued along their boundaries. It is connected, closed and not orientable, and $\chi(L) = 0 + 0 - 0 = 0$. By @cor:cw-distinct-surfaces it is the Klein bottle.
:::

::: solution exr:lagr-pendulum-image
Move many points of $C$ with small Runge-Kutta steps, and apply the program of @sec:lagr-area-class to the images. With $4000$ points and $1000$ steps the results are the area $3.1416$ and the index $2$ without friction, and the area $1.1557$ and the index $2$ with friction.

*The index.* During the motion the image is always an embedded curve, and its tangent direction changes continuously with the time. So the rotation number stays $1$ and the index stays $2$, with or without friction.

*The area.* The flow of the pendulum is Hamiltonian, so $\int -\lambda$ keeps the value $\pi$. With friction the divergence of the field is $-\frac1{10}$. So the area $A$ inside the curve satisfies $A' = -\frac1{10}A$, and at the time $10$ it is $\pi e^{-1} = 1.1557\ldots$
:::

::: solution exr:lagr-lean-symmetric
The graph has the dimension $n$, so it is Lagrangian exactly if $\omega_0$ is zero on it. This is @eq:lagr-opening-graph for a general matrix: $u \cdot Aw - Au \cdot w = u \cdot (A - A^{\mathsf T})w$. It is zero for all $u, w$ exactly if $A = A^{\mathsf T}$. In Lean the unit vectors $e_j$ and $e_i$ give the entries.

```lean
example (n : ℕ) (A : Matrix (Fin n) (Fin n) ℝ) :
    (∀ u w : Fin n → ℝ, u ⬝ᵥ (A *ᵥ w) - (A *ᵥ u) ⬝ᵥ w = 0) ↔ A.IsSymm := by
  have move : ∀ u w : Fin n → ℝ, (A *ᵥ u) ⬝ᵥ w = u ⬝ᵥ (Aᵀ *ᵥ w) := fun u w => by
    rw [dotProduct_comm, Matrix.dotProduct_mulVec, dotProduct_comm, Matrix.mulVec_transpose]
  constructor
  · intro h
    ext i j
    have := h (Pi.single j 1) (Pi.single i 1)
    simp at this
    simp [Matrix.transpose_apply]
    linarith
  · intro h u w
    rw [move, h.eq, sub_self]
```
:::
