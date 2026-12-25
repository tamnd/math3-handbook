---
title: Three reflections in three geometries
---

This volume has proved the three reflections theorem three times: for the plane (@thm:ipl-three-reflections), for the sphere (@thm:sph-three-reflections) and for the hyperbolic plane (@thm:hyb-three-reflections). The three proofs have the same shape. One reflection moves the image of a base point back to it, and the rest is an element of the stabilizer $\mathrm{O}(2)$, which needs at most two more. @sec:erl-homogeneous explains why: the three planes are $G / \mathrm{O}(2)$ for three groups $G$ with the same $\mathrm{O}(2)$. In this section one proof covers all three.

Let $V$ be a real vector space of dimension $n$ with a nondegenerate symmetric bilinear form $B$ (@def:form-nondegenerate). The group $\mathrm{O}(B)$ is the set of the linear maps $A$ of $V$ with $B(A x, A y) = B(x, y)$ for all $x$ and $y$. A vector $v$ is **anisotropic** when $B(v, v) \ne 0$.

::: definition def:erl-form-reflection (Reflection of a form)
Let $v$ be anisotropic. The reflection of $B$ in $v$ is the linear map
$$r_v(x) = x - 2 \frac{B(x, v)}{B(v, v)} v.$$
A **reflection of a form** is a map of this kind.
:::

::: lean def:erl-form-reflection
:::

The map $r_v$ sends $v$ to $-v$ and fixes each vector of $v^{\perp} = \{x : B(x, v) = 0\}$. Since $B(v, v) \ne 0$, each $x$ is $\lambda v + x'$ with $\lambda = B(x, v) / B(v, v)$ and $x'$ in $v^{\perp}$. So $r_v r_v$ is the identity, and $\det r_v = -1$. Expand $B(r_v x, r_v y)$: the two middle terms give $-4 B(x, v) B(y, v) / B(v, v)$, and the last term gives $+4 B(x, v) B(y, v) / B(v, v)$. So $r_v$ lies in $\mathrm{O}(B)$. For the dot product $r_v$ is the Householder reflection (@def:householder-reflection), and on $S^2$ it is the reflection in the great circle with the pole $v / |v|$ (@def:sph-reflection). For the Lorentz form and a spacelike $v$ it is the hyperbolic reflection of @def:hyb-reflection.

::: algorithm alg:erl-form-reflection (The matrix of a reflection of a form)
1. given the symmetric matrix $G$ of $B$ in a basis, and the coordinates $v$ of a vector, compute $w = G v$ and $q = v^{\mathsf T} w$
2. if $q = 0$, report that $v$ is isotropic and has no reflection
3. return the matrix $I - \frac{2}{q} v w^{\mathsf T}$
:::

The matrix of step 3 maps $x$ to $x - 2 (w^{\mathsf T} x / q) v$, and $w^{\mathsf T} x = B(x, v)$. All three earlier proofs used the next lemma, in three forms: @lem:ipl-bisector, @lem:sph-swap and @lem:hyb-swap.

::: lemma lem:erl-reflection-moves-vector (The reflection that moves one vector to another)
Let $x$ and $y$ be vectors with $B(x, x) = B(y, y)$ and $B(x - y, x - y) \ne 0$. Then $r_{x - y}$ swaps $x$ and $y$.
:::

::: proof
Let $v = x - y$. Then $B(v, v) = B(x, x) - 2 B(x, y) + B(y, y) = 2 B(x, x) - 2 B(x, y) = 2 B(x, v)$. So $r_v(x) = x - v = y$. Since $r_v r_v$ is the identity, $r_v(y) = x$.
:::

::: lean lem:erl-reflection-moves-vector
:::

## The uniform proof

::: theorem thm:erl-three-reflections (Three reflections in three geometries) {lean="none: the proof needs the theorem of Cartan and Dieudonné, which Mathlib does not have"}
Let $B$ be a nondegenerate symmetric bilinear form on $\mathbb{R}^3$ of signature $(3, 0)$ or $(2, 1)$. Each element of $\mathrm{O}(B)$ is a product of at most three reflections of $B$.
:::

::: proof
By @thm:form-real-classification there is a basis $e_1, e_2, e_3$ in which $B$ has the matrix $J = \operatorname{diag}(1, 1, \varepsilon)$, with $\varepsilon = 1$ or $\varepsilon = -1$. On the plane $e_3^{\perp}$, spanned by $e_1$ and $e_2$, $B$ is the dot product in both cases. Let $A$ lie in $\mathrm{O}(B)$, and let $w = A e_3$, so $B(w, w) = B(e_3, e_3) = \varepsilon$.

Step 1. If $w \ne e_3$, then $v = w - e_3$ is anisotropic. Indeed $B(v, v) = 2 \varepsilon - 2 B(w, e_3)$. For $\varepsilon = 1$ the form is the dot product, and the Cauchy-Schwarz inequality gives $B(w, e_3)^2 \le 1$. For $\varepsilon = -1$ the vector $e_3$ is timelike, and @thm:hyb-reverse-cauchy-schwarz gives $B(w, e_3)^2 \ge 1$. In both cases equality holds only for $w = \pm e_3$. If $B(v, v) = 0$, then $B(w, e_3) = \varepsilon$, so equality holds, $w = \pm e_3$, and $w = -e_3$ would give $B(w, e_3) = -\varepsilon$. So $w = e_3$, which we excluded. By @lem:erl-reflection-moves-vector, $r_v(w) = e_3$, and $A_1 = r_v A$ fixes $e_3$. If $w = e_3$, let $A_1 = A$.

Step 2. For $y$ in $e_3^{\perp}$, $B(A_1 y, e_3) = B(A_1 y, A_1 e_3) = B(y, e_3) = 0$. So $A_1$ maps the plane $e_3^{\perp}$ to itself and keeps the dot product on it. In the basis $e_1, e_2, e_3$ its matrix is $\operatorname{diag}(Q, 1)$ with $Q$ in $\mathrm{O}(2)$, since its third column is $e_3$ and $B(A_1 e_i, e_3) = 0$ for $i = 1, 2$.

Step 3. By @prop:ipl-o2, $Q$ is a reflection $S_\varphi$ or a rotation $R_\theta = S_{\theta/2} S_0$. For a unit vector $u$ of $e_3^{\perp}$ the reflection $r_u$ of $B$ has the matrix $\operatorname{diag}(H_u, 1)$, where $H_u$ is the Householder reflection of $\mathbb{R}^2$, and each $S_\varphi$ is such an $H_u$. So $A_1$ is a product of at most two reflections $r_u$, and $A = r_v A_1$ of at most three.
:::

The proof gives more. If $A$ fixes $e_3$, at most two reflections are needed, and the number of reflections is even exactly when $\det A = 1$.

**The sphere.** For $\varepsilon = 1$, $\mathrm{O}(B) = \mathrm{O}(3)$ is the isometry group of $S^2$ (@thm:sph-isometries), and the theorem is @thm:sph-three-reflections. Step 1 is the reflection in the great circle that bisects $e_3$ and $w$.

**The hyperbolic plane.** For $\varepsilon = -1$, $B$ is the Lorentz form. Let $A$ lie in $\mathrm{O}^+(2,1)$. Then $w$ lies in $\mathbf{H}^2$, $B(v, v) = 2 (\cosh d(w, e_3) - 1) > 0$, and $v$ is spacelike. The vectors $u$ of step 3 are spacelike too. So all reflections are hyperbolic reflections, and the theorem is @thm:hyb-three-reflections. For $A$ outside $\mathrm{O}^+(2,1)$ the vector $w$ lies on the lower sheet, $v$ is timelike, and $r_v$ exchanges the two sheets.

**The Euclidean plane.** The plane is not a quadric of a nondegenerate form, but the proof still applies through the affine chart. For $\varepsilon = \pm 1$, $J^2 = I$, and with the covector $m = J v$ we have $B(x, v) = m \cdot x$ and $B(v, v) = m^{\mathsf T} J m$. So
$$r_v(x) = x - 2 \frac{m \cdot x}{m^{\mathsf T} J m} \, J m,$$
the reflection that fixes the plane $m \cdot x = 0$. This formula makes sense also for $\varepsilon = 0$, with $J = \operatorname{diag}(1, 1, 0)$, as long as $m_1^2 + m_2^2 \ne 0$. On the chart $x = (u, 1)$ it gives
$$(u, 1) \mapsto \Big( u - 2 \frac{m_1 u_1 + m_2 u_2 + m_3}{m_1^2 + m_2^2} (m_1, m_2), \ 1 \Big),$$
the reflection of $\mathbb{R}^2$ in the line $m_1 u_1 + m_2 u_2 + m_3 = 0$ (@def:ipl-reflection). The covector of step 1 is $m = J(w - e_3) = (w_1, w_2, \varepsilon (w_3 - 1))$. On $S^2$ and $\mathbf{H}^2$ we have $w_1^2 + w_2^2 = \varepsilon (1 - w_3^2)$, so for $w_3 \ne -1$
$$m = \Big( w_1, \ w_2, \ -\frac{w_1^2 + w_2^2}{1 + w_3} \Big). \qquad (\ast)$$
For $\varepsilon = 0$ an isometry $u \mapsto Q u + t$ has the matrix with the rows $(Q, t)$ and $(0, 1)$, and $w = (t, 1)$. Then $(\ast)$ gives $m = (t, -|t|^2/2)$, whose line $t \cdot u = |t|^2 / 2$ is the perpendicular bisector of $0$ and $t$. Steps 2 and 3 are unchanged, since the reflections in lines through the base point have $m_3 = 0$ and do not see $\varepsilon$. So the same three steps prove @thm:ipl-three-reflections, and the formula $(\ast)$ for the first mirror is one formula for the three planes.

::: example ex:erl-milestone (One isometry in three planes)
Let $S$ be the reflection in the line $x_2 = 0$, $R$ the rotation by the angle $1$ about the base point, and $T$ the translation by the distance $1$ along the line $x_2 = 0$. So $T$ is the rotation about $e_2$ that maps $e_3$ to $(\sin 1, 0, \cos 1)$ on $S^2$, the translation by $(1, 0)$ in $\mathrm{E}^2$, and the hyperbolic translation $B_1$ of @def:hyb-translation on $\mathbf{H}^2$. Let $f = T R S$ in each plane, so $w = (\sin 1, 0, \cos 1)$, $(1, 0, 1)$ or $(\sinh 1, 0, \cosh 1)$. The formula $(\ast)$ gives the first mirror
$$m_1 = (0.8415, 0, -0.4597), \qquad (1, 0, -0.5), \qquad (1.1752, 0, -0.5431).$$
Then $A_1 = r_{m_1} f$ is the rotation by $\pi - 1$ about $e_3$, so the other two mirrors are the same in all three planes: $m_2 = (-\cos \tfrac12, \sin \tfrac12, 0)$ and $m_3 = (0, 1, 0)$. @fig:erl-three-reflections draws them.
:::

::: figure fig:erl-three-reflections {fig=g2-erl-three-reflections width=1.0}
The isometry $f = T R S$ of @ex:erl-milestone on $S^2$, in $\mathrm{E}^2$ and in $\mathbf{H}^2$ (drawn in the Klein model), with the triangle $T_0$ and its image $f(T_0)$. The first mirror $m_1$ lies halfway between the base point $o$ and $f(o)$. The mirrors $m_2$ and $m_3$ pass through $o$ and have the same equations in the three pictures.
:::

::: check chk:erl-three-reflections
1. For the dot product on $\mathbb{R}^3$ and $v = (1, 1, 0)$, write the matrix of $r_v$.
2. For the Lorentz form, is there a reflection $r_v$ with $v = (1, 0, 1)$?
3. In @ex:erl-milestone, check that $m_1 = (1, 0, -\tfrac12)$ is the line $u_1 = \tfrac12$ in $\mathrm{E}^2$, and that the line of $m_1$ in $\mathbf{H}^2$ is the chord $u_1 = \tanh \tfrac12$ of the Klein model.
:::
