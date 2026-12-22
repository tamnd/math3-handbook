---
title: Solutions
---

## Check yourself

::: answer chk:larn-opening
1. Take $F_1 = \frac12p_1^2 + U(q^1)$ and $F_2 = p_2$. They depend on different pairs, so $\{F_1, F_2\} = 0$, and $H = F_1 + \frac12F_2^2$. The differentials are dependent only where $dF_1 = 0$, so $p_1 = 0$. This set has measure zero for every $U$.
2. Yes: $\{q^1 + p_2, q^2 + p_1\} = \{q^1, p_1\} + \{p_2, q^2\} = 1 - 1 = 0$.
3. Exactly where $F_1, \dots, F_n$ are dependent. Since $dH = \sum dF_i$, both families of differentials span the same space at each point.
:::

::: answer chk:larn-level-sets
1. For $f_2 > 0$ there are two components, the planes $p = (f_1, \pm\sqrt{f_2})$, and both are regular. For $f_2 = 0$ there is one plane $p = (f_1, 0)$. It is not regular, since $dF_2 = 2p_2\,dp_2 = 0$ on it. For $f_2 < 0$ the level set is empty.
2. The critical points are $(\pm1, 0)$ with $E = 0$ and $(0, 0)$ with $E = \frac14$. For $E = 0$ there are two components, two points, not regular. For $0 < E < \frac14$ there are two closed curves, both regular. For $E = \frac14$ there is one component, a figure eight, not regular. For $E > \frac14$ there is one closed curve, and it is regular.
3. At an equilibrium $X_H = 0$, so $dF_1 = dH = 0$. Then the differentials are dependent, and the point is not regular.
:::

::: answer chk:larn-action
1. The flows are $g_1^s(x, y) = (x + s, y)$ and $g_2^r(x, y) = (x, y + rx)$. So $g_1^s \circ g_2^r(x, y) = (x + s, y + rx)$, but $g_2^r \circ g_1^s(x, y) = (x + s, y + rx + rs)$.
2. $g^\tau(x, \theta) = (x + \tau_1, \theta + \tau_1 + \tau_2)$. This is $(x, \theta)$ for $\tau_1 = 0$ and $\tau_2 \in 2\pi\mathbb{Z}$.
3. The orbits are lines, and they are not open. The orbit map $\mathbb{R} \to \mathbb{R}^2$ is not a local diffeomorphism, as the dimensions differ.
:::

::: answer chk:larn-lattices
1. No. If it were discrete, it would be $\mathbb{Z}v$ for some $v$. Then $1 = mv$ and $\sqrt2 = nv$ with integers $m, n$, and $\sqrt2 = n/m$ would be rational. The proposition does not apply. The group is dense by @exr:larn-lean.
2. $(1, 1)$ and $(0, 2)$. Indeed $(2, 0) = 2(1, 1) - (0, 2)$, and the two vectors are independent.
3. Two commuting fields on $S^2$ are complete, since $S^2$ is compact. If they were independent at each point, $S^2$ would be diffeomorphic to $T^2$. This is false, since $H^1(S^2) = 0$ and $H^1(T^2) \cong \mathbb{R}^2$ (@prop:drc-torus). So two commuting fields on $S^2$ are dependent at some point.
:::

::: answer chk:larn-theorem
1. It is resonant, with $z = (1, 1, -1)$. No orbit is dense. No orbit is closed either: a period $T$ would need $T \in 2\pi\mathbb{Z}$ and $\sqrt2\,T \in 2\pi\mathbb{Z}$. The closure of each orbit is a torus of dimension 2, on which $\varphi_1 + \varphi_2 - \varphi_3$ is constant.
2. For example $A = \begin{pmatrix} -1 & 1 \\ 3 & -2 \end{pmatrix}$, with $\det A = -1$. Indeed $-2 + 3 = 1$ and $6 - 6 = 0$.
3. $\nu$ is nonresonant. By @prop:larn-weyl the time average is the mean over the torus, $\frac12 \cdot \frac12 = \frac14$.
:::

::: answer chk:larn-actions
1. On the level, $\theta$ goes once around and $M$ is constant. So $I = \frac1{2\pi}\int_0^{2\pi}M\,d\theta = M$, and $H = I^2/(2mr_0^2)$.
2. On an orbit of $H$ both angles grow by $2\pi$. By @prop:larn-action-well-defined, $\oint\lambda = 2\pi(I_1 + I_2) = 2\pi(f_1 + f_2)$.
3. $\varphi_1$ becomes $-\varphi_1$, and $I_1$ becomes $-I_1$. This is the change by $A = \operatorname{diag}(-1, 1, \dots, 1)$.
:::

::: answer chk:larn-angles
1. $\nu = dE/dI = 1 + 2I$, and $(1 + 2I)^2 = 1 + 4E$. So $T = 2\pi/\sqrt{1 + 4E}$.
2. $A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ and $(A^{-1})^{\mathsf T} = \begin{pmatrix} 1 & 0 \\ -1 & 1 \end{pmatrix}$. So $I' = (I_1, I_2 - I_1)$ and $E = \nu_1I'_1 + \nu_2(I'_1 + I'_2) = (\nu_1 + \nu_2)I'_1 + \nu_2I'_2$. The frequencies are $A\nu$.
3. The level is a rectangle with the sides $\ell$ and $2\sqrt{2mE}$, so $I = \ell\sqrt{2mE}/\pi$. Then $2\pi\,dI/dE = \ell\sqrt{2m/E}$. The speed is $\sqrt{2E/m}$, and the time for the length $2\ell$ is $2\ell\sqrt{m/(2E)} = \ell\sqrt{2m/E}$.
:::

::: answer chk:larn-examples
1. The actions are $p_1, p_2$, and $E = \frac12(I_1^2 + I_2^2)$. So $\nu(I) = I$, and the determinant is $1$. The system is nondegenerate. The tori with $z_1p_1 + z_2p_2 = 0$ for some integers, not both $0$, are resonant.
2. For a circular orbit $dH$ and $dM$ are dependent, by @ex:larn-central. For a stable circular orbit the level component is a circle and not a torus of dimension 2.
3. The orbits are ellipses about the center. In one turn of $\theta$ the distance has two minima. So the growth of $\theta$ in one radial period is $\pi$, and $\nu_\theta/\nu_r = \frac12$.
:::

## Exercises

::: solution exr:larn-two-oscillators
$F_1 = \frac12(p_1^2 + (q^1)^2)$ and $F_2 = \frac12(p_2^2 + 4(q^2)^2)$ depend on different pairs, so $\{F_1, F_2\} = 0$. Also $H = F_1 + F_2$, so $\{F_i, H\} = 0$. We have $dF_1 = 0$ exactly for $q^1 = p_1 = 0$, and $dF_2 = 0$ exactly for $q^2 = p_2 = 0$. Where both are not zero they are independent, as they use different coordinates. So they are dependent on the union of two planes, which has measure zero.

For $f_1 > 0$, $f_2 = 0$ the level set is the circle $p_1^2 + (q^1)^2 = 2f_1$, $q^2 = p_2 = 0$. It is compact and connected, but not regular, and its dimension is $1$ and not $2$.
:::

::: solution exr:larn-oscillator-action
The level $H = E$ is an ellipse with the half axes $\sqrt{2E/(m\nu^2)}$ and $\sqrt{2mE}$. Its area is $\pi \cdot 2E/\nu$. So $I = E/\nu$ and $T = 2\pi\,dI/dE = 2\pi/\nu$.

For $n$ oscillators let $F_i$ be the energy of the $i$-th one. The torus $F = f$ with all $f_i > 0$ is a product of $n$ such ellipses. The curve $\gamma_i$ runs around the $i$-th one, and $\sum_jp_j\,dq^j$ is only $p_i\,dq^i$ on it. So $I_i = f_i/\nu_i$ and $E(I) = \sum_i\nu_iI_i$.
:::

::: solution exr:larn-closed-orbits
$\varphi(t) = (\varphi_1 + t, \varphi_2 + t/2)$. This is $\varphi(0)$ modulo $2\pi$ exactly when $t \in 2\pi\mathbb{Z}$ and $t/2 \in 2\pi\mathbb{Z}$, that is $t \in 4\pi\mathbb{Z}$. The period is $4\pi$. In this time $\varphi_1$ goes around twice and $\varphi_2$ once.

Take $\varphi' = (\varphi_2, \varphi_1 - 2\varphi_2)$. The matrix $A = \begin{pmatrix} 0 & 1 \\ 1 & -2 \end{pmatrix}$ has the determinant $-1$, and $A\nu = (\frac12, 1 - 1) = (\frac12, 0)$.
:::

::: solution exr:larn-central-involution
The partial derivatives of $M_z$ are $\partial_{q^1} = p_2$, $\partial_{q^2} = -p_1$, $\partial_{p_1} = -q^2$, $\partial_{p_2} = q^1$. For $H$ they are $\partial_{q^i} = U'(r)q^i/r$ and $\partial_{p_i} = p_i/m$. So
$$ \{M_z, H\} = p_2\frac{p_1}m - p_1\frac{p_2}m - \Bigl( -q^2\,\frac{U'q^1}r + q^1\,\frac{U'q^2}r \Bigr) = 0 . $$
:::

::: solution exr:larn-commuting
*1.* At $x \in \mathcal{T}$ we have $dF_j(X_{F_i}) = \pm\{F_j, F_i\} = 0$, so $X_{F_i}(x) \in \ker dF_x = T_x\mathcal{T}$ by @lem:larn-regular-component. The map $u \mapsto \omega(u, \cdot)$ is an isomorphism, and it carries $X_{F_i}$ to $dF_i$. The $dF_i$ are independent, so the $n$ vectors $X_{F_i}$ are independent too. As $\dim T_x\mathcal{T} = n$, they are a basis.

*2.* By @prop:cano-bracket-fields, $[X_{F_i}, X_{F_j}] = -X_{\{F_i, F_j\}} = -X_0 = 0$.

*3.* The fields restrict to smooth fields on the embedded submanifold $\mathcal{T}$. Their brackets are the restrictions of the brackets on $N$, so they are $0$. A smooth field on a compact manifold is complete by @thm:vff-compact-complete. So @thm:vff-commuting-flows applies on $\mathcal{T}$, and the flows commute.

*4.* As in part 1, $dF_j(X_H) = 0$, so $X_H$ is tangent to $\mathcal{T}$. By part 1, $X_H = \sum_ia_iX_{F_i}$ on $\mathcal{T}$ with functions $a_i$. They are smooth by Cramer's rule in charts. Again $[X_{F_j}, X_H] = -X_{\{F_j, H\}} = 0$. By the product rule for the bracket,
$$ 0 = [X_{F_j}, X_H] = \sum_i(X_{F_j}a_i)\,X_{F_i} + \sum_ia_i[X_{F_j}, X_{F_i}] = \sum_i(X_{F_j}a_i)\,X_{F_i} . $$
So $X_{F_j}a_i = 0$ for all $i, j$, that is $da_i = 0$ on $\mathcal{T}$. As $\mathcal{T}$ is connected, $a_i$ is constant.
:::

::: solution exr:larn-open-orbit
Let $x \in Y$ and let $\mathcal{O}_x = \{g^\tau(x)\}$ be its orbit. The orbit map $\Theta_x(\tau) = g^\tau(x)$ has $d\Theta_x(e_i) = X_i$. These are $n$ independent vectors in a space of dimension $n = \dim Y$. So $d\Theta_x$ is an isomorphism at each $\tau$, and by @thm:inverse-function $\Theta_x$ is a local diffeomorphism. Hence it is an open map, and $\mathcal{O}_x$ is open. This step uses $\dim Y = n$.

Two orbits are equal or disjoint. So $Y \setminus \mathcal{O}_x$ is the union of the other orbits, and this is open. Now $Y$ is the union of the disjoint open sets $\mathcal{O}_x \ne \varnothing$ and $Y \setminus \mathcal{O}_x$. As $Y$ is connected, the second set is empty.
:::

::: solution exr:larn-lagrangian
By @prop:larn-commuting, $T_x\mathcal{T}$ has the basis $X_{F_i}(x)$, and $\omega(X_{F_i}, X_{F_j}) = \{F_i, F_j\} = 0$. So $\omega_x$ vanishes on $T_x\mathcal{T}$.

Let $\omega_x(u, w) = 0$ for all $w \in T_x\mathcal{T}$. With $w = X_{F_i}$ we get $dF_i(u) = \omega(X_{F_i}, u) = 0$ for all $i$. So $u \in \ker dF_x = T_x\mathcal{T}$.

Let $x$ be regular and $\{G, F_i\} = 0$ for all $i$. Then $\omega_x(X_G, X_{F_i}) = 0$ for all $i$. The span of the $X_{F_i}(x)$ is $\ker dF_x$, since both have the dimension $n$ and $dF_j(X_{F_i}) = 0$. By the second step, $X_G(x)$ lies in this span, so $X_G = \sum c_iX_{F_i}$ at $x$. Hence $dG = \sum c_i\,dF_i$ at $x$.
:::

::: solution exr:larn-period
*First way.* Take $F_1 = H$, so $f = E$. For $n = 1$ the lattice $\Gamma(E) \subset \mathbb{R}$ is the set of the times $\tau$ with $g^\tau(x) = x$, so its positive generator is the period $T(E)$. The curve $\gamma$ with $v = T$ is run in the direction of the motion. By @eq:larn-action-derivative, $dI/dE = T/(2\pi)$.

*Second way.* In action-angle variables $\varphi' = \nu$ with $\nu = E'(I)$. As $dH \ne 0$ on the level and $H = E(I)$, we have $\nu \ne 0$. The angle is a coordinate modulo $2\pi$ on the closed curve, so the motion closes for the first time when $\lvert\nu\rvert t = 2\pi$. If $\gamma$ is oriented along the motion, then $\nu > 0$, and $T = 2\pi/E'(I) = 2\pi\,dI/dE$.
:::

::: solution exr:larn-separatrix
The separatrix has the energy $\nu^2$ of the upper equilibrium. So $\frac12p^2 = \nu^2(1 + \cos q) = 2\nu^2\cos^2(q/2)$ and $p = \pm2\nu\cos(q/2)$. The area is
$$ 2\int_{-\pi}^\pi2\nu\cos\frac q2\,dq = 16\nu , $$
and the action is $8\nu/\pi \approx 2.546\,\nu$. The energy of the separatrix is $2\nu^2$ above the bottom. The linear oscillator with this energy has the action $2\nu^2/\nu = 2\nu$. The pendulum has more, because its level curves of the same energy are wider: $1 - \cos q < \frac12q^2$ for $q \ne 0$.
:::

::: solution exr:larn-central-actions
Under the root in @eq:larn-radial-action is $2m(E + k/r) - (M^2 + 2mc)/r^2$. This is the expression of the Kepler problem with $M$ replaced by $\tilde M = \sqrt{M^2 + 2mc}$. So $I_r = k\sqrt{m/(-2E)} - \tilde M$ by @prop:larn-kepler-degenerate, for $-mk^2/(2\tilde M^2) < E < 0$. With $s(I_\theta) = \sqrt{I_\theta^2 + 2mc}$ and $G = I_r + s(I_\theta)$ we get
$$ E(I_r, I_\theta) = -\frac{mk^2}{2G^2} , \qquad \nu_r = \frac{mk^2}{G^3} , \qquad \nu_\theta = \frac{mk^2}{G^3}\,s'(I_\theta) , \qquad \frac{\nu_\theta}{\nu_r} = \frac M{\sqrt{M^2 + 2mc}} . $$
Write $E = e(G)$. Then $\partial_r^2E = e''$, $\partial_r\partial_\theta E = e''s'$ and $\partial_\theta^2E = e''s'^2 + e's''$. The determinant is $e''\,e'\,s''$. Here $e' = mk^2G^{-3} \ne 0$, $e'' = -3mk^2G^{-4} \ne 0$, and $s'' = 2mc\,(I_\theta^2 + 2mc)^{-3/2}$, which is not $0$ for $c \ne 0$.
:::

::: solution exr:larn-discrete-second
Every element of $\Gamma$ is a combination of $u_1, \dots, u_d$, since $d$ is as large as possible. A bounded set contains only finitely many elements of $\Gamma$. So for each $j$ the set of the described elements is finite. It contains $u_j$, so it is not empty, and $v_j$ exists. Let $\delta_j \in (0, 1]$ be its coefficient $c_j$. The matrix that expresses $v_1, \dots, v_d$ by $u_1, \dots, u_d$ is triangular with the diagonal entries $\delta_j > 0$. So the $v_j$ are independent.

We show by induction on $j$ that each $\gamma \in \Gamma$ of the form $\sum_{i \le j}c_iu_i$ is an integer combination of $v_1, \dots, v_j$. For $j = 0$ we have $\gamma = 0$. For $j \ge 1$ subtract a multiple $mv_j$ with an integer $m$ such that the coefficient of $u_j$ comes into $[0, \delta_j)$. Then subtract integer multiples of $u_1, \dots, u_{j - 1}$ such that their coefficients come into $[0, 1)$. The result is in $\Gamma$. Its coefficient of $u_j$ is less than $\delta_j$, so it is $0$ by the choice of $v_j$. Hence $\gamma - mv_j$ has the form $\sum_{i \le j - 1}c_iu_i$, and the induction hypothesis applies.
:::

::: solution exr:larn-tori-second
*The forms are closed.* For a $1$-form $\alpha$ and fields, $d\alpha(X, Z) = X(\alpha(Z)) - Z(\alpha(X)) - \alpha([X, Z])$. For $\alpha^i$ and $X_j, X_k$ the functions $\alpha^i(X_j)$ are constant, and $[X_j, X_k] = 0$. So $d\alpha^i(X_j, X_k) = 0$, and the $X_j$ span each tangent space.

*Curves.* Let $c \colon [0, 1] \to Y$ be a piecewise smooth curve with $c(0) = x_0$, and let $\tau(s) \in \mathbb{R}^n$ have the components $\int_0^s\alpha^i(c'(r))\,dr$. Then $c' = \sum_i\tau_i'X_i(c)$. The curve $g^{\tau(s)}(x_0)$ satisfies the same differential equation with the same start, by @eq:larn-orbit-map. By uniqueness $c(s) = g^{\tau(s)}(x_0)$. In particular $c(1) = \Theta(\tau(1))$.

*The map.* For $x \in Y$ choose a curve $c$ from $x_0$ to $x$. It exists, as $Y$ is connected. This also shows that $\Theta$ is surjective. If another curve gives $\tilde\tau(1)$, then $\Theta(\tau(1)) = x = \Theta(\tilde\tau(1))$, and so $\tau(1) - \tilde\tau(1) \in \Gamma$. So $\Upsilon(x) = \tau(1)$ modulo $\Gamma$ is well defined, and $\Theta(\Upsilon(x)) = x$. Conversely, the curve $s \mapsto g^{s\sigma}(x_0)$ has $\alpha^i(c') = \sigma_i$, so $\Upsilon(\Theta(\sigma)) = \sigma$ modulo $\Gamma$. So $\Upsilon$ is the inverse of the map $\mathbb{R}^n/\Gamma \to Y$ that belongs to $\Theta$.

*Smoothness.* Near a point the closed forms $\alpha^i$ are differentials of smooth functions. So $\Upsilon$ is given near this point by smooth functions with the independent differentials $\alpha^1, \dots, \alpha^n$. By @lem:larn-stabilizer-discrete and @prop:larn-discrete-subgroups, a basis of $\Gamma$, completed to a basis of $\mathbb{R}^n$, identifies $\mathbb{R}^n/\Gamma$ with $T^d \times \mathbb{R}^{n - d}$. The map $\Upsilon$ is bijective and a local diffeomorphism, so it is a diffeomorphism.
:::

::: solution exr:larn-two-degrees
On the compact surface $\mathcal{T}$ we have the action $g^\tau$ of $\mathbb{R}^2$, the surjective local diffeomorphism $\Theta$, and the closed discrete group $\Gamma$ (@prop:larn-action, @lem:larn-open-orbit, @lem:larn-stabilizer-discrete). $\Gamma \ne \{0\}$, since otherwise $\Theta$ would be a homeomorphism of $\mathbb{R}^2$ onto a compact space. A bounded set contains only finitely many elements of $\Gamma$, so there is a shortest $v \ne 0$ in $\Gamma$. Then $sv \notin \Gamma$ for $0 < s < 1$, so $C$ is a closed curve that is run once for $0 \le s < 1$. If $sv \in \Gamma$, then $s$ is an integer.

*The first return.* Let $R$ be the set of the $r > 0$ with $g^{rw}(x_0) \in C$. Suppose that $R$ is empty. Then $\Theta(sv + rw)$ determines $r$, and $s$ modulo $1$: if two such points agree, the difference of the two values of $r$ is in $R$ or $0$. So $\mathcal{T}$ would be homeomorphic to $S^1 \times \mathbb{R}$, which is not compact. So $R$ is not empty. It has a smallest element $r_1$. Indeed, $C$ is compact, so limits of elements of $R$ satisfy the condition. Small $r > 0$ are not in $R$: if $g^{rw}(x_0) = g^{sv}(x_0)$ with $\lvert s\rvert \le \frac12$, then $rw - sv \in \Gamma \setminus \{0\}$. For $r \to 0$ these elements are bounded, so there are only finitely many. But the coefficient $r$ of $w$ would take infinitely many values.

*The torus.* We have $g^{r_1w}(x_0) = g^{-cv}(x_0)$ for some $c$, so $u = r_1w + cv$ lies in $\Gamma$. Let
$$ \Psi(\varphi_1, \varphi_2) = \Theta\Bigl( \frac{\varphi_1}{2\pi}v + \frac{\varphi_2}{2\pi}u \Bigr) . $$
It has the period $2\pi$ in both angles, it is surjective, and it is a local diffeomorphism. Let $sv + ru \in \Gamma$. After we subtract a multiple of $u$ we have $0 \le r < 1$. Then $g^{rr_1w}(x_0) = g^{-(s + rc)v}(x_0) \in C$ and $rr_1 < r_1$, so $r = 0$. Then $sv \in \Gamma$, and $s$ is an integer. So $\Psi$ is injective on $T^2$, and it is a diffeomorphism from $T^2$ to $\mathcal{T}$.

*The motion.* $X_H = a_1X_{F_1} + a_2X_{F_2}$ with constants by @prop:larn-commuting. The motion is $g^{ta}(x)$. With $a = \frac{\nu_1}{2\pi}v + \frac{\nu_2}{2\pi}u$ it is $\varphi(t) = \varphi(0) + t\nu$.
:::

::: solution exr:larn-action-angle-one
Let $\mathcal{T}$ be the compact regular component of $H = E_0$, a closed curve, and let $T_0$ be its period. The motion on it is periodic, since a compact connected curve with a field without zeros is one closed orbit. This is @lem:larn-open-orbit with @prop:larn-discrete-subgroups for $n = 1$. Choose $x_0 \in \mathcal{T}$ and a smooth $\sigma$ with $H(\sigma(E)) = E$ and $\sigma(E_0) = x_0$ (@thm:sie-submersion-sections). Let $G(t, E) = \Phi_t(\sigma(E))$. It is defined and smooth near $[-T_0, 2T_0] \times \{E_0\}$. Since $H$ is constant along the flow, $dH(\partial_t) = 0$ and $dH(\partial_E) = 1$. So
$$ (G^*\omega)(\partial_t, \partial_E) = \omega(X_H, dG(\partial_E)) = dH(dG(\partial_E)) = 1 , $$
that is $G^*\omega = dt \wedge dE$. So $G$ is a local diffeomorphism.

*The period.* $G(T_0, E_0) = \sigma(E_0)$. Near $(T_0, E_0)$ the map $G$ has a smooth inverse, and its value at $\sigma(E)$ is $(T(E), E)$ with a smooth function $T$. So the orbit of $\sigma(E)$ closes after the time $T(E)$. This is the smallest period for $E$ near $E_0$. Otherwise there are $E_k \to E_0$ with periods $T_k \le \frac12T(E_k)$. A limit of a subsequence is a time $s$ with $0 \le s \le \frac12T_0$ and $G(s, E_0) = \sigma(E_0)$, so $s = 0$. But $G$ is injective near $(0, E_0)$, a contradiction.

*The variables.* Put
$$ I(E) = \frac1{2\pi}\int_{E_0}^ET(s)\,ds + \text{const} , \qquad \varphi = \frac{2\pi t}{T(E)} . $$
Then $d\varphi \wedge dI = \bigl( \frac{2\pi}T\,dt + (\dots)\,dE \bigr) \wedge \frac T{2\pi}\,dE = dt \wedge dE = \omega$. The points $(t, E)$ and $(t + T(E), E)$ have the same image, so $\varphi$ is an angle modulo $2\pi$. The map from $(\varphi, I)$ to the phase plane is injective on $S^1 \times D$, since $T(E)$ is the smallest period and $E$ is the value of $H$. It is a local diffeomorphism, so it is a diffeomorphism onto an open set that contains $\mathcal{T}$. As $E$ depends only on $I$ and $dI/dE = T/(2\pi) > 0$, we have $\varphi' = 2\pi/T = dE/dI$ and $I' = 0$. If $\omega = -d\lambda$, then $I$ is $\frac1{2\pi}\oint\lambda$ up to a constant. Indeed, by Stokes' theorem the difference of $\oint\lambda$ on two levels is the integral of $dt \wedge dE$ between them, which is $\int T\,dE$.
:::

::: solution exr:larn-top
Here $I_1$ and $I_3$ are the principal moments of @def:rigb-heavy-top, not actions.

For $0 < \theta < \pi$ the Euler angles $(\varphi, \theta, \psi)$ are coordinates of $SO(3)$, and $p_\varphi = M_z$, $p_\psi = M_3$ by @eq:rigb-top-integrals. By @eq:rigb-top-energy
$$ H = \frac{p_\theta^2}{2I_1} + \frac{(p_\varphi - p_\psi\cos\theta)^2}{2I_1\sin^2\theta} + mgl\cos\theta + \frac{p_\psi^2}{2I_3} . $$
Neither $\varphi$ nor $\psi$ occurs in $H$. So $\{p_\varphi, H\} = \{p_\psi, H\} = \{p_\varphi, p_\psi\} = 0$ there. The functions $H$, $M_3$ and $M_z$ are smooth on all of $T^*SO(3)$, and so are their brackets. The set with $0 < \theta < \pi$ is dense, so the brackets vanish everywhere by continuity.

The set of the rotations with $\theta \in \{0, \pi\}$ is a union of two circles in the manifold $SO(3)$ of dimension 3. Its inverse image in $T^*SO(3)$ has measure zero. Elsewhere, $dH$, $dp_\varphi$, $dp_\psi$ can be dependent only if $\partial H/\partial p_\theta = p_\theta/I_1 = 0$. This set has measure zero too. So the top is a Liouville integrable system. More exactly, the dependent points with $0 < \theta < \pi$ have $p_\theta = 0$ and $\partial H/\partial\theta = 0$. These are the steady precessions.

At a sleeping state the axis is vertical, and the angular momentum is $M_3\mathbf{e}_3$. The flow of $M_z$ turns the body and its angular momentum about the vertical axis of space, and the flow of $M_3$ turns the body about its own axis. At a sleeping state both do the same: they turn the body about the vertical by the angle $s$, and the angular momentum stays the same vector in space. So $X_{M_z} = X_{M_3}$ there, and $dM_z = dM_3$.
:::

::: solution exr:larn-delaunay
The given form of $\omega$ is @eq:larn-canonical with $\varphi = (\ell, g, h)$ and $I = (\Lambda, M, M_3)$, and $H$ depends only on $I$. The functions $\Lambda, M, M_3$ are in involution, since the brackets of the momenta in canonical coordinates vanish. They are independent. Their level sets in the given open set are tori $T^3$, compact and connected. So these are action-angle variables near each of the tori.

The frequency map is $\nu = (mk^2/\Lambda^3, 0, 0)$. Its first component is not $0$. So $\langle z, \nu\rangle = 0$ holds exactly for $z_1 = 0$, and all tori are resonant. Each orbit is the circle on which $\ell$ varies and $g$ and $h$ are constant. It is closed, so it is itself the smallest closed set. The matrix $\partial\nu_i/\partial I_j$ has only one entry that is not $0$, so the system is degenerate.

Let $\lambda = \sum p_i\,dq^i$. Then $\eta = \lambda - \Lambda\,d\ell - M\,dg - M_3\,dh$ is closed, since $d\lambda = -\omega$. The set of the values of $(\Lambda, M, M_3)$ is connected, and the curves $\gamma_j$ on two of the tori are homotopic. So by @thm:drc-homotopy-invariance $\oint_{\gamma_j}\eta$ is the same constant for all tori. Hence $\frac1{2\pi}\oint_{\gamma_1}\lambda = \Lambda + \text{const}$, and in the same way for $M$ and $M_3$.
:::

::: solution exr:larn-liouville-note
*(a)* By @thm:implicit-function the equations $F(q, p) = a$ have a smooth solution $p = w(q, a)$ near the point. For fixed $a$ the graph $q \mapsto (q, w(q, a))$ is an open part of a level set $M_a$. All its points are regular. By @prop:larn-lagrangian, $\omega$ vanishes on it. So $d(\sum w_i\,dq^i)$, the pullback of $d\lambda = -\omega$ to the graph, is $0$. On a ball of $q$ the closed form is exact by @thm:drc-poincare-lemma. The integral along the segments from a fixed point $q_0$ gives a function that is smooth in $(q, a)$, by @lem:li-differentiate-under.

*(b)* So $S(t, q, a) = \int_{q_0}^q\sum w_i\,dq^i - E(a)t$, plus a function of $a$. Along a motion with $F = a$ we have $p = w(q(t), a)$ and $(q^i)' = \partial H/\partial p_i$. The derivative of $\partial S/\partial a_j$ along it is
$$ \frac d{dt}\frac{\partial S}{\partial a_j} = \sum_i\frac{\partial w_i}{\partial a_j}\,\frac{\partial H}{\partial p_i} - \frac{\partial E}{\partial a_j} . $$
Differentiate $H(q, w(q, a)) = E(a)$ with respect to $a_j$. This gives $\sum_i\frac{\partial H}{\partial p_i}\frac{\partial w_i}{\partial a_j} = \frac{\partial E}{\partial a_j}$. So the derivative is $0$.

*(c)* The derivative of $\partial S/\partial a_j$ in $q^i$ is $\partial w_i/\partial a_j$. The matrix $(\partial w_i/\partial a_j)$ is the inverse of $(\partial F_i/\partial p_j)$, so its determinant is not $0$. By @thm:implicit-function the equations $\partial S/\partial a_j(t, q, a) = b_j$ determine $q$ as a smooth function of $t$ near the point. Together with $p = w(q, a)$ this is the general solution, with the $2n$ constants $a$ and $b$.
:::

::: solution exr:larn-ellipsoid
*(a)* The force is normal to $\mathcal{E}$, and the normal at $x$ is $Bx$. So $x'' = -\mu Bx$ with a function $\mu$. Differentiate $\langle Bx, x\rangle = 1$ twice: $\langle Bx, x'\rangle = 0$ and $\langle Bx', x'\rangle + \langle Bx, x''\rangle = 0$. Let $P = \langle Bx', x'\rangle$ and $R = \langle Bx, Bx\rangle > 0$. Then $P = \mu R$ and $\mu = P/R$.

*(b)* $P' = 2\langle Bx', x''\rangle = -2\mu\langle Bx', Bx\rangle$, and $R' = 2\langle Bx, Bx'\rangle$. So $P' = -\mu R' = -PR'/R$, and $(PR)' = P'R + PR' = 0$. Hence $J = PR$ is constant.

*(c)* Here $n = 2$. The metric identifies $T^*\mathcal{E}$ with the set of the pairs $(x, x')$, and $H = \frac12\lvert x'\rvert^2$. By (b), $\{J, H\} = 0$. So $H$ and $J$ are in involution, and the set where they are dependent must have measure zero.

Fix $x$ and vary $x' \in T_x\mathcal{E}$. If $dH$ and $dJ$ are dependent at $(x, x')$, then the derivatives of the two quadratic forms $\lvert x'\rvert^2$ and $\langle Bx', x'\rangle$ on the plane $T_x\mathcal{E}$ are dependent at $x'$. If $B$ restricted to this plane is not a multiple of the metric, then this happens only for $x'$ on the two principal axes. These are two lines in the plane.

Suppose that it is a multiple, $\langle By, y\rangle = c\lvert y\rvert^2$ for $y \perp Bx$. Then the form $\langle(B - c)y, y\rangle$ on $\mathbb{R}^3$ vanishes on a plane. So it is a product of two linear forms. The matrix of such a product is singular, and it does not have two positive or two negative eigenvalues. So $c$ is the middle eigenvalue $1/a_2$. The form $(\frac1{a_1} - c)y_1^2 - (c - \frac1{a_3})y_3^2$ vanishes on exactly two planes. So $Bx$ has one of two directions up to the sign, and there are four such points $x$.

So the dependent points lie over these four points or on two lines in each other tangent plane. This set has measure zero by Fubini's theorem. The system is integrable. The level sets with $H = E > 0$ are compact, since $\mathcal{E}$ is compact and $\lvert x'\rvert$ is fixed. So each regular component is a torus $T^2$, and the geodesic flow on it is quasi-periodic.
:::

::: solution exr:larn-compute-period
Three steps of the means give $K = 1.854075$, and $T = 4K = 7.416299$. The table of @ex:larn-pendulum shows the steps. With $64$ nodes, $2\pi\,dI/dE$ at $E = 0$ differs from $4K$ by about $3.1 \cdot 10^{-5}$ for $h = 10^{-2}$, by $3.1 \cdot 10^{-7}$ for $h = 10^{-3}$, and by $3.1 \cdot 10^{-9}$ for $h = 10^{-4}$. So the error behaves like $h^2$. For much smaller $h$ the rounding errors of the size $10^{-16}/h$ become visible. The function `PeriodFromAction` of the package `actionangle` does the step, and its test checks the values.
:::

::: solution exr:larn-lean
Mathlib has the alternative: a subgroup of $\mathbb{R}$ is dense or cyclic. The hypothesis excludes the second case.

```lean
example (G : AddSubgroup ℝ) (h : ¬ IsAddCyclic G) : Dense (G : Set ℝ) := by
  exact G.dense_or_isCyclic.resolve_right h
```
:::
