---
title: Solutions
---

## Check yourself

::: answer chk:darb-opening
1. The cap has the area $2\pi(1 - h_0)$, and this must be $\frac{4\pi}{3}$. So $h_0 = \frac13$.
2. $Y = \int_0^y (1 + x^2 + s^2)\,ds = y + x^2y + \frac13y^3$.
3. It is closed, because the factor of $dq_2 \wedge dp_2$ depends on $p_2$ only. It is nondegenerate, because this factor is never $0$.
:::

::: answer chk:darb-examples
1. The product map $(x, y) \mapsto (\varphi(x), \chi(y))$. It keeps $\omega \oplus \omega'$ and also $\omega \oplus -\omega'$.
2. By @ex:darb-fs-chart it is $\pi(\frac45 - \frac12) = \frac{3\pi}{10}$.
3. We have $\omega_0(\bar v, \bar w) = -\omega_0(v, w)$, and the map keeps the sphere and its circles. So the pullback is $-\omega_{\mathrm{FS}}$.
:::

::: answer chk:darb-topology
1. No. Each class is $c\,[\pi_1^*\sigma]$ for the area form $\sigma$ of $S^2$, and its square is $0$. The theorem needs $[\omega]^2 \ne 0$ and $[\omega]^3 \ne 0$.
2. $\omega \wedge \omega = 2\,e_1 \wedge e_2 \wedge e_3 \wedge e_4 = 2\,dt \wedge dx \wedge dy \wedge dz$.
3. In the step that the integral of the exact form $d(\beta \wedge \omega^{n-k})$ is $0$. With a boundary, Stokes gives an integral over $\partial M$.
:::

::: answer chk:darb-moser
1. The equation is $(1 + t)(X^1dy - X^2dx) = -\frac12(x\,dy - y\,dx)$. So $X_t = -\frac{1}{2(1 + t)}(x, y)$, and $\varphi_t(x, y) = (x, y)/\sqrt{1 + t}$. At the time $1$ this is $(x, y)/\sqrt2$.
2. The class. The total area $1 + t$ depends on $t$.
3. The field $X_t$ has the factor $\sin 2\pi x$, which is $0$ on these lines. So their points do not move.
:::

::: answer chk:darb-darboux
1. $Q_1 = e^{q_1}$, and $p_1$, $q_2$, $p_2$ as before. Another answer keeps $q_1$, $q_2$, $p_2$ and takes $P_1 = e^{q_1}p_1$.
2. The difference $\eta$ must be closed to have a primitive. And @lem:darb-moser-equation needs that all $\omega_t$ are closed.
3. $\beta_x(v) = \int_0^1 s \cdot sx_1\,(x_1v_2 - x_2v_1)\,ds$, so $\beta = \frac13x_1(x_1\,dx_2 - x_2\,dx_1)$. Its derivative is $\frac13(2x_1 + x_1)\,dx_1 \wedge dx_2 = \eta$.
:::

::: answer chk:darb-volume
1. The map $(x, y) \mapsto (2x, \frac12y)$. It takes $\mathbb{Z}^2$ to $2\mathbb{Z} \times \frac12\mathbb{Z}$, and its determinant is $1$.
2. Yes. The reflection $(x, y, z) \mapsto (x, y, -z)$ takes $\sigma$ to $-\sigma$.
3. The difference is exact. But a form on the segment between two symplectic forms can be degenerate, and then the equation for $X_t$ has no solution.
:::

::: answer chk:darb-tubular
1. Here $H = \frac12|\xi|^2$, so $\xi$ is constant and $x' = \xi$. So $\exp_x(v) = x + v$.
2. It gives one $\varepsilon$ for which $E$ is a local diffeomorphism on $N(\varepsilon)$, and it gives the convergent subsequences. An example is the spiral $r = e^{-\theta}$, $\theta \in \mathbb{R}$, in polar coordinates. A normal line at a point near $0$ meets the next turn at a small distance, so $E$ is not one to one for any $\varepsilon$.
3. With $g^{-1}$ the substitution in the proof is the left translation $g \mapsto h^{-1}g$, and $\nu$ is invariant under left translations. With $g$ it would be $g \mapsto gh$, a right translation.
:::

::: answer chk:darb-transitive
1. We need $\partial H/\partial p = a$ and $-\partial H/\partial q = b$. So $H = ap - bq$.
2. Not by $\mathcal{G}(M)$, because a flow keeps each component. By $\operatorname{Symp}(M, \omega)$ yes: exchange the two components, and then move the point inside the second one with @thm:darb-transitive.
3. $H = 3\chi p$, where $\chi$ is $1$ near the closed ball of radius $3$ and has compact support in the ball of radius $4$. On the segment the field is $(3, 0)$, so the time is $1$.
:::

## Exercises

::: solution exr:darb-sphere-products
The surfaces $S^2$ and $S^1 \times S^1$ are oriented, so they have area forms. The product $S^2 \times S^2$ has the form $\sigma \oplus \sigma$. The manifolds $S^4$ and $S^1 \times S^3$ have no symplectic form by @cor:darb-no-sphere.

On $S^2 \times S^4$ let $\sigma$ be the area form of $S^2$. The class $[\pi_1^*\sigma]$ is not $0$, because its integral over $S^2 \times \{ y \}$ is $4\pi$. So it spans $H^2(S^2 \times S^4)$. A symplectic form $\omega$ would have $[\omega] = c\,[\pi_1^*\sigma]$, and then $[\omega]^2 = c^2\,[\pi_1^*(\sigma \wedge \sigma)] = 0$. This contradicts @thm:darb-cohomology with $k = 2$. So there is no symplectic form.
:::

::: solution exr:darb-shears
Let $f_{ij}$ be the second partial derivatives of $f$. The new coordinates are $q_i$ and $p_i + \partial_if(q)$, and
$$ \sum_i dq_i \wedge d(p_i + \partial_if) = \omega_0 + \sum_{i,j} f_{ij}\,dq_i \wedge dq_j . $$
The last sum is $0$, because $f_{ij}$ is symmetric and $dq_i \wedge dq_j$ is skew. The map is smooth, and its inverse $(q, p) \mapsto (q, p - \nabla f(q))$ is smooth too. So it is a symplectomorphism. For $n = 1$ and $f = \frac13q^3$ the map is $(q, p) \mapsto (q, p + q^2)$. It keeps the area, and the line $p = 0$ goes to the parabola $p = q^2$.
:::

::: solution exr:darb-exponential-chart
For $P = p$ take $Q = e^q$, since $dQ = e^q\,dq$. The image is the half plane $Q > 0$. For $Q = q$ take $P = e^qp$. Then $dP = e^q\,dp + e^qp\,dq$, and the last term drops out in $dQ \wedge dP$. The image is the whole plane, and the inverse is $(Q, P) \mapsto (Q, e^{-Q}P)$.
:::

::: solution exr:darb-line-area
1. By @ex:darb-fs-chart the disc has the area $\pi R^2/(1 + R^2)$ and the total area is $\pi$. So $R^2/(1 + R^2) = \frac13$ and $R = 1/\sqrt2$.
2. In the chart $\Psi$ is $z \mapsto z/\sqrt{1 - |z|^2}$. It sends the disc $|z| < \rho$ to the disc of radius $\rho/\sqrt{1 - \rho^2}$. This is $1/\sqrt2$ for $\rho^2 = \frac13$. The area of the disc $|z| < \rho$ is $\pi\rho^2 = \frac{\pi}{3}$, the same number, as it must be for a symplectic embedding.
:::

::: solution exr:darb-surface-square
1. The map $\delta(x) = (x, x)$ is an embedding whose image is the diagonal. Since $\pi_1 \circ \delta = \pi_2 \circ \delta = \mathrm{id}$, we get $\delta^*(\omega \oplus \omega) = 2\omega$. This is an area form. So the diagonal is a symplectic submanifold, and its area is $2A$. In the same way $\delta^*(\omega \oplus -\omega) = \omega - \omega = 0$.
2. Fix $x, y \in \Sigma$. The integrals of $\pi_1^*\omega$ over $\Sigma \times \{ y \}$ and $\{ x \} \times \Sigma$ are $A$ and $0$, and those of $\pi_2^*\omega$ are $0$ and $A$. If $a\pi_1^*\omega + b\pi_2^*\omega$ is exact, then both of its integrals are $0$ by @prop:stk-exact-zero. So $a = b = 0$. Hence the two classes are independent.
:::

::: solution exr:darb-cotangent-sphere
1. The form $-d\lambda$ is exact on $N$. So part 4 of @cor:darb-no-sphere applies.
2. Let $G = \frac12H^2$. Then $dG = H\,dH$, so $X_G = |\xi|\,X_H$. The function $|\xi|$ is constant along the flow of $X_H$, and the sets on which it is constant are compact. So the flow exists for all times. In coordinates $x' = \partial H/\partial\xi$ is the vector that belongs to $\xi/|\xi|$. So the foot point has the speed $1$, and $\xi(t) = |\xi|\,\langle x'(t), \cdot \rangle$.

   Let $(x, \xi) \in N$, let $u = x'(0)$, and let $E$ be the plane through $0$ that contains $x$ and $u$. The reflection $R$ in $E$ is an isometry of $S^2$. Its lift to $T^*S^2$ is a symplectomorphism that keeps $H$, so it commutes with the flow of $X_H$. It fixes $(x, \xi)$, because $Rx = x$ and $Ru = u$. So it fixes the whole orbit, and $x(t)$ stays in $S^2 \cap E$. This is a great circle of length $2\pi$. The curve $x(t)$ runs through it with the speed $1$ and never turns back, since $x'$ is continuous. So $x(t)$ is again $x$ for the first time at $t = 2\pi$. Then $x'(2\pi) = u$, and $\xi(2\pi) = \xi$ by the formula for $\xi(t)$. So the orbit is a circle with the period $2\pi$.
3. By continuity an extension $H$ has the value $0$ on the zero section. On the line $s \mapsto s\xi$ in a fiber it is $|s||\xi|$. This has no derivative at $s = 0$, so $H$ is not smooth.
:::

::: solution exr:darb-unitary-primitive
At the point $z = (q, p)$ we have $\alpha_z(v) = \frac12\sum_i (q_i\,dp_i(v) - p_i\,dq_i(v))$, and this is $\frac12\omega_0(z, v)$. The derivative is $d\alpha = \frac12\sum_i (dq_i \wedge dp_i - dp_i \wedge dq_i) = \omega_0$. Let $P$ be linear and symplectic. Then
$$ (P^*\alpha)_z(v) = \alpha_{Pz}(Pv) = \tfrac12\omega_0(Pz, Pv) = \tfrac12\omega_0(z, v) = \alpha_z(v) . $$
Unitary maps are symplectic by @prop:slin-unitary. The rotation $(q, p) \mapsto (-p, q)$ does not keep $-p\,dq$: its pullback is $-q\,d(-p) = q\,dp$. The two forms differ by $d(qp)$, so both are primitives of $\omega_0$.
:::

::: solution exr:darb-infinite-area
1. Let $\omega_t = (1 - t)\omega_0 + t\omega_1$ for $0 \le t \le 1$. This is $\omega_0$ times a positive function, so it is symplectic. It is closed, and so it is exact by @thm:drc-poincare-lemma. In polar coordinates the integral of $\omega_1$ is
   $$ \int_0^\infty \frac{2\pi r}{\pi(1 + r^2)^2}\,dr = 1 , $$
   and the integral of $\omega_0$ is infinite. Suppose that $\psi^*\omega_1 = \omega_0$ for a diffeomorphism $\psi$. Both forms are positive multiples of $dq \wedge dp$, so $\det d\psi > 0$. By the change of variables the two integrals are equal, a contradiction. If $\psi^*\omega_0 = \omega_1$, use $\psi^{-1}$.
2. The disc of radius $r$ has the area $\pi r^2$ for $\omega_0$ and $r^2/(1 + r^2)$ for $\omega_1$. So $g(r)\,d\theta$ is a primitive of $\omega_1 - \omega_0$ for $2\pi g(r) = r^2/(1 + r^2) - \pi r^2$. The area of this disc for $\omega_t$ is
   $$ A_t(r) = (1 - t)\pi r^2 + t\,\frac{r^2}{1 + r^2} . $$
   The flow maps discs around $0$ to discs around $0$ and satisfies $\varphi_t^*\omega_t = \omega_0$. So a point at the distance $r_0$ is at the time $t$ at the distance $r_t$ with $A_t(r_t) = \pi r_0^2$. For $t < 1$ the function $A_t$ grows from $0$ to $\infty$, so $r_t$ exists. But $A_1(r) < 1$ for all $r$. If $\pi r_0^2 < 1$, then $r_t$ tends to the solution of $A_1(r) = \pi r_0^2$. If $\pi r_0^2 \ge 1$, then $r_t$ tends to infinity, because a bounded sequence of these numbers would give a solution. So exactly the points with $q^2 + p^2 \ge \frac{1}{\pi}$ go to infinity.
:::

::: solution exr:darb-boundary
1. Let $W$ be an open neighborhood of $\partial M$ on which all $\beta_t$ are $0$. The derivative of $\omega_t$ is $d\beta_t'$. Let $X_t$ be the field with $i_{X_t}\omega_t = -\beta_t'$. It is $0$ on $W$. So the points of $W$ do not move. A curve that starts in the compact set $M \setminus W$ cannot enter $W$, by the uniqueness of the curves through points of $W$. So it stays in a compact set inside $M \setminus \partial M$, and by @prop:vff-escape it exists for $0 \le t \le 1$. Hence the flow $\psi_t$ is an isotopy of $M$ that is the identity on $W$. By @lem:darb-moser-equation, $\psi_t^*\omega_t = \omega_0$.
2. Let $\chi \ge 0$ be a smooth function with compact support in the open disc that is not the zero function. Let $\omega_0 = dx \wedge dy$ and $\omega_1 = (1 + \chi)\,dx \wedge dy$. They agree near the boundary. The difference $\chi\,dx \wedge dy$ is a closed form on $\mathbb{R}^2$, so it is exact. But $\omega_1$ has the larger area, and a diffeomorphism of the disc keeps the area up to the sign. So no diffeomorphism takes one form to the other. A primitive of the difference is never $0$ near the boundary, because the integral of $\chi$ would be $0$ by Stokes.
:::

::: solution exr:darb-six-sphere
Choose a metric $g$ and let $g'(v, w) = g(v, w) + g(Jv, Jw)$. This is a metric with $g'(Jv, Jw) = g'(v, w)$, because $J^2 = -1$. Let $\omega(v, w) = g'(Jv, w)$. It is smooth, and
$$ \omega(v, w) = g'(J^2v, Jw) = -g'(v, Jw) = -\omega(w, v) . $$
For $v \ne 0$ we have $\omega(v, Jv) = g'(Jv, Jv) > 0$, so $\omega$ is nondegenerate. A closed nondegenerate $2$-form on $S^6$ would be a symplectic form, and by part 2 of @cor:darb-no-sphere there is none.
:::

::: solution exr:darb-volume-cpn
By @prop:darb-ball-in-cpn, $\Psi$ takes the unit ball to the complement of a hyperplane, and $\Psi^*\omega_{\mathrm{FS}} = \omega_0$. A hyperplane is a submanifold of smaller dimension, so it has the measure $0$. Hence the volume of $\mathbb{C}P^n$ is the integral of $\omega_0^n/n! = dq_1 \wedge dp_1 \wedge \dots \wedge dq_n \wedge dp_n$ over the ball. In polar coordinates $dq_j \wedge dp_j = r_j\,dr_j \wedge d\theta_j = \frac12\,ds_j \wedge d\theta_j$. Each angle gives the factor $2\pi$, so the volume is $\pi^n$ times the volume of the set
$$ \{ s \in \mathbb{R}^n : s_j > 0, \; s_1 + \dots + s_n < 1 \} . $$
This simplex has the volume $\frac{1}{n!}$. So the result is $\frac{\pi^n}{n!}$.
:::

::: solution exr:darb-s2xs2-areas
1. The map $\psi^*$ is an isomorphism of $H^2(S^2 \times S^2)$ and keeps products. So $\psi^*A \ne 0$ has the square $0$, and by @ex:darb-s2xs2 it is $mA$ or $mB$ with $m \ne 0$. Suppose that $\psi^*A = mA$, and fix $y \in S^2$. Let $j(x) = \pi_1(\psi(x, y))$, a map from $S^2$ to $S^2$. Then
   $$ m = \int_{S^2 \times \{ y \}} \psi^*A = \frac{1}{4\pi}\int_{S^2} j^*\sigma = \deg j . $$
   So $m$ is an integer by @prop:drc-degree-count. In the case $\psi^*A = mB$ use $\{ x \} \times S^2$ instead. The same argument holds for $B$, with $\pi_2$ in place of $\pi_1$. It also holds for $\psi^{-1}$, whose pullback sends $A$ or $B$ to $\frac1mA$. So $\frac1m$ is an integer too, and $m = \pm1$.
2. In the same way $\psi^*B$ is one of the four classes. The classes $\psi^*A$ and $\psi^*B$ are independent, so one of them is $\pm A$ and the other is $\pm B$. Hence $\psi^*(a'A + b'B)$ is $\pm a'A \pm b'B$ or $\pm a'B \pm b'A$. If it is $aA + bB$, then all signs are $+$ because all four numbers are positive. So $(a, b)$ is $(a', b')$ or $(b', a')$.
3. Suppose that $\psi^*(c\,\omega_{1,1}) = \omega_{a,b}$ with a real number $c$. As before $\psi^*(cA + cB) = \pm cA \pm cB$, so $a = \pm c$ and $b = \pm c$. Both are positive, so $a = |c| = b$, a contradiction.
:::

::: solution exr:darb-square
Let $g = 1 - f$. It is $0$ near the boundary, and $\int_K g = 0$. Let
$$ G(y) = \int_0^1 g(s, y)\,ds , \quad a(x, y) = \int_0^x \bigl( g(s, y) - \rho(s)G(y) \bigr)\,ds , \quad b(x, y) = \rho(x)\int_0^y G(s)\,ds . $$
Then $\partial_xa = g - \rho G$ and $\partial_yb = \rho G$. So $\beta = a\,dy - b\,dx$ satisfies $d\beta = (\partial_xa + \partial_yb)\,dx \wedge dy = g\,dx \wedge dy$.

Both functions are $0$ near the boundary. For $y$ near $0$ or $1$ we have $g(\cdot, y) = 0$ and $G(y) = 0$, so $a = 0$. For $x$ near $0$ the integrand of $a$ is $0$. For $x$ near $1$ we get $a = G(y) - G(y) = 0$. The function $b$ is $0$ for $x$ near $0$ and $1$ because of $\rho$. For $y$ near $0$ it is $0$ because $G = 0$ there, and for $y$ near $1$ because $\int_0^1 G = \int_K g = 0$.

Let $\mu_t = (f + t(1 - f))\,dx \wedge dy = \mu_0 + t\,d\beta$. The factor is positive for $t$ in an open interval around $[0, 1]$. The field with $i_{X_t}\mu_t = -\beta$ is $0$ near the boundary. As in @exr:darb-boundary its flow exists up to the time $1$ and is the identity near the boundary, so the corners of $K$ do no harm. The map $\psi$ at the time $1$ satisfies $\psi^*(dx \wedge dy) = \psi^*\mu_1 = \mu_0 = f\,dx \wedge dy$. This says $\det d\psi = f$.
:::

::: solution exr:darb-torus-by-hand
We regard $f$ as a function on $\mathbb{R}^2$ with the period $1$ in $x$ and in $y$. First let $f > 0$ with the integral $1$ over the unit square. Let
$$ F(x) = \int_0^x\!\int_0^1 f(s, y)\,dy\,ds , \quad G(x, y) = \frac{1}{F'(x)}\int_0^y f(x, s)\,ds , \quad \Phi = (F, G) . $$
Then $F' > 0$ and $F(x + 1) = F(x) + 1$. Moreover $\partial_yG > 0$, $G(x, y + 1) = G(x, y) + 1$ and $G(x + 1, y) = G(x, y)$. The determinant of $d\Phi$ is $F'(x) \cdot \partial_yG = f$, so $\Phi^*(dx \wedge dy) = f\,dx \wedge dy$.

For $0 \le s \le 1$ let $\Phi_s = (1 - s)\,\mathrm{id} + s\Phi$. Its first coordinate depends on $x$ only and grows from $-\infty$ to $\infty$. For a fixed $x$ the second coordinate does the same in $y$. So $\Phi_s$ is one to one and onto, and its determinant is positive. It commutes with the shifts by vectors of $\mathbb{Z}^2$. So $\Phi_s$ gives a diffeomorphism of $T^2$, and $\Phi_0$ is the identity. This is the isotopy in the first case.

In the general case both forms have the same integral $c$ over $T^2$, because they have the same class. Each form is nowhere $0$, so $c \ne 0$, and $\omega/c$ and $\omega'/c$ are positive multiples of $dx \wedge dy$ with the integral $1$. Let $\Phi_s$ and $\Phi_s'$ be the maps for them, and let $\psi_s = (\Phi_s')^{-1} \circ \Phi_s$. This is smooth in $s$ by @thm:tgt-inverse-function for the map $(s, z) \mapsto (s, \Phi_s'(z))$. Then $\psi_0$ is the identity. From $\Phi_1' \circ \psi_1 = \Phi_1$ we get
$$ \psi_1^*\omega' = \psi_1^*(\Phi_1')^*(c\,dx \wedge dy) = \Phi_1^*(c\,dx \wedge dy) = \omega . $$
:::

::: solution exr:darb-trivial-normal
1. Let $u_1, u_2$ be the two sections. The fibers have the dimension $2$ and $\omega$ is nondegenerate on them, so $\omega(u_1, u_2)$ is nowhere $0$. Divide $u_2$ by this function. Then $\omega(u_1, u_2) = 1$. In $M' = Q \times \mathbb{R}^2$ with $\omega|_Q \oplus \omega_0$ the submanifold $Q' = Q \times \{ 0 \}$ is symplectic, and its symplectic normal bundle has the frame $\partial_q, \partial_p$ with $\omega_0(\partial_q, \partial_p) = 1$. Let $f(x) = (x, 0)$, and let $F$ send $u_1$ to $\partial_q$ and $u_2$ to $\partial_p$. By @thm:darb-symplectic-neighborhood there is a symplectomorphism $\varphi$ from a neighborhood of $Q$ onto a neighborhood $U'$ of $Q'$ with $\varphi = f$ on $Q$. Since $Q$ is compact, $U'$ contains $Q \times B^2(r)$ for some $r > 0$. The set $\varphi^{-1}(Q \times B^2(r))$ is the neighborhood that we want.
2. Suppose that $Q$ has such a neighborhood. For $c \in B^2(r)$ with $c \ne 0$ the set $Q \times \{ c \}$ gives a closed symplectic submanifold $Q_c$ of $\mathbb{C}P^2$ that does not meet $Q$. A unitary map takes $Q$ to the line $z_3 = 0$. So we may suppose that $Q_c$ lies in the complement of this line. By @prop:darb-ball-in-cpn the complement is symplectomorphic to $B^4(1)$ with $\omega_0$, and there the form is exact. This contradicts part 4 of @cor:darb-no-sphere. By part 1, $N^\omega Q$ has no two sections that are independent at each point.
:::

::: solution exr:darb-mapping-torus
Let $A(m, s, t) = (f(m), s + 1, t)$ and $B(m, s, t) = (m, s, t + 1)$. They commute, and $A^aB^b(m, s, t) = (f^a(m), s + a, t + b)$.

1. If $W \subset \mathbb{R}^2$ is an open square with the sides $\frac12$, then the images of $M \times W$ under different elements of the group are disjoint. So the projection $\pi \colon M \times \mathbb{R}^2 \to X$ is one to one on $M \times W$, and this gives charts. Two points in different orbits lie in a set $M \times K$ with a closed ball $K$, and $\gamma(M \times K)$ meets $M \times K$ for finitely many $\gamma$ only. So the points have neighborhoods with disjoint orbits, as for @prop:darb-kodaira-thurston. Hence $X$ is a manifold. It is the image of $M \times [0, 1]^2$, so it is compact. The form $\omega + dt \wedge ds$ is closed, and it is nondegenerate as a direct sum of two nondegenerate forms. Both maps keep it, because $f^*\omega = \omega$. So it comes from a symplectic form on $X$.
2. Let $i(m) = (m, 0, 0)$. By @thm:drc-homotopy-invariance, $i^*$ is an isomorphism from $H^1(M \times \mathbb{R}^2)$ to $H^1(M)$. We study the map $S \colon H^1(X) \to H^1(M)$, $S[\alpha] = [i^*\pi^*\alpha]$.

   *The image lies in the kernel of $f^* - 1$.* Let $i_1(m) = (m, 1, 0)$. Then $A \circ i = i_1 \circ f$, and $A^*\pi^*\alpha = \pi^*\alpha$. So $i^*\pi^*\alpha = f^*i_1^*\pi^*\alpha$. The maps $i$ and $i_1$ are homotopic, so $S[\alpha] = f^*S[\alpha]$.

   *Each class of the kernel is in the image.* Let $\eta$ be a closed $1$-form on $M$ with $f^*\eta = \eta + du$, and let $v = -u \circ f^{-1}$. Then $(f^{-1})^*\eta = \eta + dv$. Let $\chi$ be a smooth function on $\mathbb{R}$ that is $0$ for $s \le \frac13$ and $1$ for $s \ge \frac23$. On $M \times [0, 1] \times \mathbb{R}$ let $\tilde\eta = \eta + d(\chi(s)v)$. This form is closed. It is $\eta$ for $s$ near $0$ and $(f^{-1})^*\eta$ for $s$ near $1$. On $M \times [a, a + 1] \times \mathbb{R}$ take $(A^{-a})^*\tilde\eta$, for each integer $a$. For $s$ near $a$ both sides give $(f^{-a})^*\eta$, so together they are one smooth closed form. It is invariant under $A$ and $B$, so it comes from a form $\alpha$ on $X$, and $S[\alpha] = [\eta]$.

   *The kernel of $S$ has the dimension $2$.* If $S[\alpha] = 0$, then $\pi^*\alpha = dh$ for a function $h$. Since $\pi^*\alpha$ is invariant and $M$ is connected, $h \circ A - h$ and $h \circ B - h$ are two constants $c$ and $c'$. The pair $(c, c')$ depends only on the class of $\alpha$. If $c = c' = 0$, then $h$ comes from a function on $X$ and $\alpha$ is exact. The forms $ds$ and $dt$ have $S = 0$ and the pairs $(1, 0)$ and $(0, 1)$. So the kernel of $S$ is isomorphic to $\mathbb{R}^2$. The dimensions of the kernel and of the image add up to $b_1(X)$.
3. Take $M = T^2$ with the coordinates $(y, z)$ and the form $dy \wedge dz$, and $f(y, z) = (y, z + y)$. With $s = x$ the lift of $A$ to $\mathbb{R}^4$ is $\gamma_{1,0,0,0}$ of @eq:darb-kt-group, and $B$ and the shifts of $M$ are the other generators of $\Gamma$. The form is $dy \wedge dz + dt \wedge dx$, the one of @prop:darb-kodaira-thurston. We have $f^*(a\,dy + b\,dz) = (a + b)\,dy + b\,dz$, and $dy$ and $dz$ give a basis of $H^1(T^2)$. So the kernel of $f^* - 1$ is spanned by the class of $dy$, and $b_1 = 2 + 1 = 3$.
:::

::: solution exr:darb-square-flow
1. We have $\partial_xa = -\frac{1}{8\pi} \cdot 2\pi\sin 2\pi x\,\sin 2\pi y = -\frac14\sin 2\pi x\,\sin 2\pi y$. By the symmetry $\partial_yb$ is the same function. So $d(a\,dy - b\,dx) = (\partial_xa + \partial_yb)\,dx \wedge dy = -\frac12\sin 2\pi x\,\sin 2\pi y\,dx \wedge dy = (1 - f)\,dx \wedge dy$. On the sides $x = 0$ and $x = 1$ the factor $1 - \cos 2\pi x$ is $0$, and on the sides $y = 0$ and $y = 1$ the factor $\sin 2\pi y$ is $0$. So $a = 0$ on the boundary, and by the symmetry $b = 0$ too.
2. The function `Map` in `examples/G16/moser` with $200$ steps gives the image $(0.28550, 0.28550)$. The two coordinates are equal by the symmetry. Moser's equation gives the determinant $f(\frac14, \frac14) = 1 + \frac12 = \frac32$. The test `TestSquare` checks this with difference quotients up to $10^{-8}$. At $(\frac14, \frac34)$ the determinant is $\frac12$.
:::

::: solution exr:darb-lean-primitive
The map $z \mapsto \frac12\omega(z, \cdot)$ is linear and continuous, so its derivative at each point is the map itself. The exterior derivative of Mathlib takes this derivative and makes it alternating, without a factor $\frac{1}{k!}$. Mathlib has a lemma for the case that the linear map comes from an alternating $2$-form $\omega$: the result is $2\omega$. The factor $\frac12$ removes the $2$.

```lean
example (n : ℕ) (ω : (Fin (2 * n) → ℝ) [⋀^Fin 2]→L[ℝ] ℝ) (x : Fin (2 * n) → ℝ) :
    extDeriv (fun z => (1 / 2 : ℝ) • ω.curryLeft z) x = ω := by
  have h : fderiv ℝ (fun z => (1 / 2 : ℝ) • ω.curryLeft z) x
      = (1 / 2 : ℝ) • ω.curryLeft :=
    ((1 / 2 : ℝ) • ω.curryLeft).fderiv
  rw [extDeriv, h, ContinuousAlternatingMap.alternatizeUncurryFin_smul,
    ContinuousAlternatingMap.alternatizeUncurryFin_curryLeft]
  ext v
  simp
```
:::
