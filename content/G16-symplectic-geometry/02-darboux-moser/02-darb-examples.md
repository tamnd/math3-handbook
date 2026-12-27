---
title: Examples
---

Two symplectic manifolds are the same for us when a diffeomorphism takes one form to the other. We give this map a name, and then we collect the examples of the volume. The main work of the section is the form on the complex projective space.

## Maps that keep the form

::: definition def:darb-symplectomorphism (Symplectomorphism) {lean="none: Mathlib has no symplectic manifolds"}
Let $(M, \omega)$ and $(M', \omega')$ be symplectic manifolds. A **symplectomorphism** from $M$ to $M'$ is a diffeomorphism $\varphi \colon M \to M'$ with $\varphi^*\omega' = \omega$. A symplectic embedding is a smooth embedding $\varphi \colon M \to M'$ with $\varphi^*\omega' = \omega$. The symplectomorphisms from $M$ to $M$ form the group $\operatorname{Symp}(M, \omega)$.
:::

A [[canonical-transformation|canonical transformation]] of C8 is a smooth map $\Phi$ with $\Phi^*\omega' = \omega$ between manifolds of the same dimension (@def:cano-canonical-transformation). It is a local diffeomorphism, but it need not be one to one. The map $z \mapsto z^2/(\sqrt2\,|z|)$ of $\mathbb{C} \setminus \{0\}$ halves $|z|^2$ and doubles the angle. In polar coordinates $\omega_0 = r\,dr \wedge d\theta = d(\frac12 r^2) \wedge d\theta$, so the map keeps $\omega_0$. But $z$ and $-z$ have the same image. Thus it is a canonical transformation and no symplectomorphism.

::: definition def:darb-symplectic-submanifold (Symplectic submanifold) {lean="none: Mathlib has no symplectic manifolds"}
A **symplectic submanifold** of $(M, \omega)$ is an embedded submanifold $Q$ such that the restriction of $\omega$ to $Q$ is nondegenerate. In other words, each $T_xQ$ is a symplectic subspace of $T_xM$ (@def:slin-subspaces).
:::

The restriction of $\omega$ to $Q$ is closed, so $Q$ is a symplectic manifold itself.

## Four sources

1. An open subset of $\mathbb{R}^{2n}$ with $\omega_0$.
2. An oriented surface with an area form. The form is closed because there are no $3$-forms on a surface, and nondegenerate because it is nowhere $0$.
3. The cotangent bundle $T^*Q$ of a manifold $Q$ with $\omega = -d\lambda$, where $\lambda$ is the [[tautological-one-form|tautological form]] (@thm:dfm-symplectic-canonical). Each diffeomorphism of $Q$ lifts to a symplectomorphism of $T^*Q$ that keeps $\lambda$ (@prop:cano-cotangent-lift).
4. The product of $(M, \omega)$ and $(M', \omega')$. Let $\pi_1$ and $\pi_2$ be the projections of $M \times M'$. We write $\omega \oplus \omega'$ for $\pi_1^*\omega + \pi_2^*\omega'$. It is closed. On $T_xM \oplus T_yM'$ it is the direct sum of two nondegenerate forms, so it is nondegenerate.

The same argument shows that $\omega \oplus -\omega'$ is symplectic. This form is useful for maps. Let $\varphi \colon M \to M'$ be smooth, and pull $\omega \oplus -\omega'$ back by $x \mapsto (x, \varphi(x))$. The result is $\omega - \varphi^*\omega'$. So $\varphi$ keeps the forms exactly when $\omega \oplus -\omega'$ vanishes on the graph of $\varphi$. Chapter 4 uses this to turn questions on maps into questions on submanifolds.

The torus $T^{2n} = \mathbb{R}^{2n}/\mathbb{Z}^{2n}$ has the form of $\mathbb{R}^{2n}$, because translations keep $\omega_0$. It is also the product of $n$ tori $T^2$.

## The projective space

The [[complex-projective-space|projective space]] $\mathbb{C}P^n$ is the set of the complex lines through $0$ in $\mathbb{C}^{n+1}$. We write $[z] = [z_1 : \dots : z_{n+1}]$ for the line through $z \ne 0$. First we need the smooth structure. For each invertible complex matrix $A$ of size $n + 1$, let $U_A$ be the set of the lines $[z]$ for which $(Az)_{n+1} \ne 0$. The map
$$ \varphi_A([z]) = \Bigl( \frac{(Az)_1}{(Az)_{n+1}}, \dots, \frac{(Az)_n}{(Az)_{n+1}} \Bigr) \in \mathbb{C}^n $$
is a bijection from $U_A$ to $\mathbb{C}^n$. The changes of charts are fractions of linear functions, so they are smooth on open sets. The permutation matrices give finitely many charts that cover $\mathbb{C}P^n$. For two points $[z]$ and $[w]$ there is a linear function that is nonzero at $z$ and at $w$, so one chart contains both. By @thm:smf-chart-lemma, $\mathbb{C}P^n$ is a smooth manifold of dimension $2n$. For $A = I$ we call $\varphi_I$ the affine chart. Its domain is the complement of the hyperplane $z_{n+1} = 0$.

Let $S^{2n+1}$ be the unit sphere of $\mathbb{C}^{n+1}$, $\iota$ its inclusion, and $\pi \colon S^{2n+1} \to \mathbb{C}P^n$, $\pi(z) = [z]$. Over $U_I$ the map $\pi$ has the smooth section
$$ s(w) = \frac{(w, 1)}{\sqrt{1 + |w|^2}} , \quad w \in \mathbb{C}^n , $$ {#eq:darb-section}
written in the affine chart, and the other charts have sections of the same form. Each point of the sphere has the form $e^{it}s(w)$ for one of these sections. Since $\pi(e^{it}s(w)) = [s(w)]$, the derivative of $\pi$ is onto at each point. So $\pi$ is a submersion onto $\mathbb{C}P^n$, and its fibers are the circles $\{ e^{it}z \}$. The kernel of $d\pi_z$ is the line $\mathbb{R} \cdot iz$.

::: proposition prop:darb-fubini-study (The Fubini-Study form) {lean="none: Mathlib has no symplectic manifolds and no complex projective space as a manifold"}
There is exactly one $2$-form $\omega_{\mathrm{FS}}$ on $\mathbb{C}P^n$ with $\pi^*\omega_{\mathrm{FS}} = \iota^*\omega_0$. It is a symplectic form, and each unitary matrix of size $n + 1$ acts on $\mathbb{C}P^n$ as a symplectomorphism. A complex line in $\mathbb{C}P^n$ has the area $\pi$ for $\omega_{\mathrm{FS}}$.
:::

::: proof
Let $x = [z]$ with $|z| = 1$, and let $a, b \in T_x\mathbb{C}P^n$. Choose $v, w \in T_zS^{2n+1}$ with $d\pi_z(v) = a$ and $d\pi_z(w) = b$, and put $(\omega_{\mathrm{FS}})_x(a, b) = \omega_0(v, w)$. The condition $\pi^*\omega_{\mathrm{FS}} = \iota^*\omega_0$ leaves no other choice, so there is at most one such form.

*It is well defined.* Another choice of $v$ is $v + c\,iz$ with $c \in \mathbb{R}$. We have $\omega_0(iz, w) = \langle i \cdot iz, w \rangle = -\langle z, w \rangle = 0$, because $w$ is tangent to the sphere. So the value does not depend on $v$, and in the same way not on $w$. Another point over $x$ is $e^{it}z$. The multiplication by $e^{it}$ keeps $\omega_0$ and the sphere, and $\pi(e^{it}z) = \pi(z)$. So $e^{it}v$ and $e^{it}w$ are possible choices there, and they give the same value.

*It is smooth and closed.* Since $\pi \circ s$ is the identity in the chart, $ds(a)$ and $ds(b)$ are possible choices for $v$ and $w$. So $\omega_{\mathrm{FS}} = s^*\omega_0$ in the chart. This form is smooth, and $d(s^*\omega_0) = s^*d\omega_0 = 0$ by @thm:dfm-pullback-d.

*It is nondegenerate.* Let $E_z$ be the set of the $v \in \mathbb{C}^{n+1}$ with $\sum_k v_k\overline{z_k} = 0$. This is a complex subspace of the real dimension $2n$ in $T_zS^{2n+1}$. It does not contain $iz$, so $d\pi_z \colon E_z \to T_x\mathbb{C}P^n$ is an isomorphism. If $v \in E_z$ is not $0$, then $iv \in E_z$ and
$$ \omega_0(v, iv) = \langle iv, iv \rangle = |v|^2 > 0 . $$ {#eq:darb-fs-positive}

*Unitary maps.* A unitary matrix $U$ maps the sphere to itself, keeps $\omega_0$ by @prop:slin-unitary, and maps lines to lines. So the map that it induces on $\mathbb{C}P^n$ keeps $\omega_{\mathrm{FS}}$, by the uniqueness.

*The area of a line.* A complex line in $\mathbb{C}P^n$ is the image of a complex subspace of dimension $2$. A unitary map takes this subspace to the set where only $z_1$ and $z_{n+1}$ can be nonzero. So we may compute in $\mathbb{C}P^1$, and @ex:darb-fs-chart gives the area $\pi$.
:::

The form $\omega_{\mathrm{FS}}$ is the **Fubini-Study form**. It comes from $\omega_0$ in two steps: restrict to a sphere, then divide by the circles on which the restriction is $0$. This is the first case of the reduction of Chapter 6. Some books use another factor. With ours the unit sphere and the unit disc set the scale.

::: example ex:darb-fs-chart (The affine chart)
On $\mathbb{C}^{n+1}$ let $\alpha = \frac12\sum_k (q_k\,dp_k - p_k\,dq_k)$, so that $d\alpha = \omega_0$. For a positive function $f$ the map $w \mapsto f(w)(w, 1)$ pulls $\alpha$ back to $f^2$ times the pullback by $w \mapsto (w, 1)$, because the terms with $df$ cancel. With $w_k = u_k + iv_k$ and $f = (1 + |w|^2)^{-1/2}$ we get, by @eq:darb-section,
$$ \omega_{\mathrm{FS}} = d\,\Bigl( \frac{\sum_k (u_k\,dv_k - v_k\,du_k)}{2(1 + |w|^2)} \Bigr) . $$ {#eq:darb-fs-chart}
For $n = 1$ and polar coordinates the form in the bracket is $\frac{r^2}{2(1 + r^2)}\,d\theta$. So
$$ \omega_{\mathrm{FS}} = \frac{r\,dr \wedge d\theta}{(1 + r^2)^2} = \frac{du \wedge dv}{(1 + u^2 + v^2)^2} . $$
The disc $|w| < R$ has the area $\pi R^2/(1 + R^2)$. The chart covers $\mathbb{C}P^1$ except one point, so the total area is the limit $\pi$. The unit disc in the chart has half of it.
:::

The next proposition explains the number $\pi$. It is the area of the unit disc.

::: proposition prop:darb-ball-in-cpn (The ball in the projective space) {lean="none: Mathlib has no symplectic manifolds and no complex projective space as a manifold"}
Let $B^{2n}(1)$ be the open unit ball of $\mathbb{C}^n$ with $\omega_0$. The map
$$ \Psi \colon B^{2n}(1) \to \mathbb{C}P^n , \quad \Psi(z) = \bigl[ z : \sqrt{1 - |z|^2} \bigr] , $$
is a symplectic embedding for $\omega_{\mathrm{FS}}$. Its image is the complement of the hyperplane $z_{n+1} = 0$.
:::

::: proof
Let $F(z) = (z, \sqrt{1 - |z|^2})$. This is a smooth map from the open ball to $S^{2n+1}$, and $\Psi = \pi \circ F$. So $\Psi^*\omega_{\mathrm{FS}} = F^*\iota^*\omega_0$. The last coordinate of $F$ is real, so its imaginary part $p_{n+1}$ is $0$ on the image, and the term $dq_{n+1} \wedge dp_{n+1}$ pulls back to $0$. The other terms give $\omega_0$ on the ball. In the affine chart, $\Psi$ is the map $z \mapsto w = z/\sqrt{1 - |z|^2}$. It has the smooth inverse $w \mapsto w/\sqrt{1 + |w|^2}$, defined on all of $\mathbb{C}^n$. So $\Psi$ is a diffeomorphism onto the domain of the affine chart.
:::

@fig:darb-ball-cpn shows the case $n = 1$. For larger $n$ the map $F$ extends continuously to the closed ball, and so does $\Psi$. On the boundary sphere it is $z \mapsto [z : 0]$, which sends each circle $\{ e^{it}z \}$ to one point of the hyperplane. So $\mathbb{C}P^n$ is a closed ball whose boundary is collapsed along these circles to a copy of $\mathbb{C}P^{n-1}$. In particular the volume of $\mathbb{C}P^n$ is the volume of the unit ball (@exr:darb-volume-cpn).

::: figure fig:darb-ball-cpn {fig=g16-darb-ball-cpn width=0.95}
The map $\Psi$ for $n = 1$. The disc of radius $1$ goes to the sphere $\mathbb{C}P^1$, drawn with radius $\frac12$ and so with the area $\pi$. Circles go to circles, and the areas are kept. The boundary circle of the disc shrinks to one point $x_\infty$. The shaded disc $|z|^2 < \frac12$ fills half of the sphere.
:::

## Complex submanifolds

The isomorphism $d\pi_z \colon E_z \to T_x\mathbb{C}P^n$ carries the multiplication by $i$ to a map $J_x$ of $T_x\mathbb{C}P^n$. It does not depend on the choice of $z$ over $x$, since the multiplication by $e^{it}$ commutes with $i$. By @eq:darb-fs-positive, $\omega_{\mathrm{FS}}(a, J_xa) > 0$ for each $a \ne 0$. Now let $Q \subset \mathbb{C}P^n$ be an embedded submanifold such that $J_x(T_xQ) = T_xQ$ for each $x \in Q$. This is a complex submanifold. If $a \in T_xQ$ is not $0$, then $J_xa \in T_xQ$ and $\omega_{\mathrm{FS}}(a, J_xa) \ne 0$. So $Q$ is a symplectic submanifold.

In a chart $\varphi_A$ the map $J_x$ is again the multiplication by $i$. The reason is that the coordinates of $\varphi_A \circ \pi$ are fractions of complex linear functions, whose derivatives are complex linear. So the zero set of a complex polynomial in the chart is a complex submanifold near each point where the complex derivative of the polynomial is not $0$.

::: example ex:darb-curves (Curves in the projective plane)
Let $d \ge 1$, and let $Q$ be the set of the points of $\mathbb{C}P^2$ with $z_1^d + z_2^d + z_3^d = 0$. In the affine chart the equation is $w_1^d + w_2^d + 1 = 0$. For $d = 1$ this is a line. For $d \ge 2$ the partial derivatives $d \cdot w_1^{d-1}$ and $d \cdot w_2^{d-1}$ are both $0$ only at $w = 0$, and this point is not on $Q$. By the symmetry of the equation the same holds in the other two charts. So $Q$ is a closed complex submanifold of the real dimension $2$, and $\omega_{\mathrm{FS}}$ is an area form on it.
:::

::: check chk:darb-examples
1. Let $\varphi \in \operatorname{Symp}(M, \omega)$ and $\chi \in \operatorname{Symp}(M', \omega')$. Which symplectomorphism of $M \times M'$ do they give?
2. In the affine chart of $\mathbb{C}P^1$, what is the area of the ring $1 < |w| < 2$?
3. The map $z \mapsto \bar z$ of $\mathbb{C}^{n+1}$ induces a map of $\mathbb{C}P^n$. What is the pullback of $\omega_{\mathrm{FS}}$?
:::
