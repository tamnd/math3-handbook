---
title: Regular homotopy
---

Which immersions can be moved into each other? For closed curves in the plane one integer gives the answer, and for closed curves in space there is no obstruction at all.

## Two definitions

In this chapter $M$ is a manifold of dimension $m$ and $N$ is a manifold of dimension $n$, both without boundary.

::: definition def:hpri-regular-homotopy (Regular homotopy) {lean="none: Mathlib has immersions of manifolds, but no homotopies through immersions"}
Let $f_0, f_1 \colon M \to N$ be immersions. A **regular homotopy** from $f_0$ to $f_1$ is a [[smooth-homotopy|smooth homotopy]] $H \colon M \times \mathbb{R} \to N$ from $f_0$ to $f_1$ such that $H_t$ is an immersion for each $t \in [0, 1]$. The immersions $f_0$ and $f_1$ are then *regularly homotopic*.
:::

As for smooth homotopies, only the times in $[0, 1]$ count. With the step $h$ of @eq:pou-step we replace $H_t$ by $H_{h(3t - 1)}$. The new homotopy is constant for $t \leq 1/3$ and for $t \geq 2/3$. So two regular homotopies can be joined into one, and to be regularly homotopic is an equivalence relation.

The differential of an immersion is a [[bundle-homomorphism|bundle homomorphism]] $TM \to TN$ that is injective on each fibre. Now we forget that it is a differential.

::: definition def:hpri-formal-immersion (Formal immersion) {lean="none: Mathlib has no type of the injective bundle maps between two tangent bundles"}
A **formal immersion** of $M$ in $N$ is a pair $(f, A)$ of a smooth map $f \colon M \to N$ and a smooth bundle homomorphism $A \colon TM \to TN$ over $f$ whose maps $A_x \colon T_xM \to T_{f(x)}N$ are all injective. It is *holonomic* if $A = df$.

A *homotopy* of formal immersions is a family $(f_t, A_t)$, $0 \leq t \leq 1$, of formal immersions that depends smoothly on $(x, t)$.
:::

The holonomic formal immersions are the immersions. A regular homotopy $H$ gives the homotopy $(H_t, dH_t)$ of formal immersions. The converse is the subject of this chapter: does a homotopy of formal immersions from $df_0$ to $df_1$ give a regular homotopy? The question makes sense only for $m \leq n$, since for $m > n$ there is no injective linear map $T_xM \to T_yN$. @fig:hpri-formal shows a formal immersion that is not holonomic. @lem:hpri-smoothing will show that it makes no difference if homotopies are only continuous.

::: figure fig:hpri-formal {fig=g9-hpri-formal width=1.0}
A formal immersion of a surface in space. (a) The planes $A_x(T_xM)$ are the tangent planes of the surface: the pair is holonomic. (b) The same map with another field of planes. Each plane is turned out of the tangent plane, but the map $T_xM \to \mathbb{R}^3$ is still injective.
:::

## The turning number

We write a point of the plane as a complex number and take $S^1 = \mathbb{R}/\mathbb{Z}$. So a regular closed curve is an immersion $S^1 \to \mathbb{C}$, or a smooth function $c \colon \mathbb{R} \to \mathbb{C}$ with $c(s + 1) = c(s)$ and $c'(s) \neq 0$. Its *tangent loop* is $c'/|c'| \colon S^1 \to S^1$.

By the lifting of paths (@prop:fgrp-path-lifting) there is a continuous function $u \colon \mathbb{R} \to \mathbb{R}$ with
$$ c'(s) = |c'(s)| \, e^{i u(s)} . $$ {#eq:hpri-angle}
The function $u$ is smooth, since $u \mapsto e^{iu}$ is a local diffeomorphism onto the circle. It is unique up to a constant in $2\pi\mathbb{Z}$. We call it an *angle* of $c$.

::: definition def:hpri-turning (Turning number) {lean="none: Mathlib has no degree of a loop in the circle and no turning number"}
The *turning number* of a regular closed curve $c$ is the [[loop-degree|degree]] of its tangent loop. So it is the integer
$$ \operatorname{tn}(c) = \frac{u(1) - u(0)}{2\pi} $$ {#eq:hpri-turning}
for an angle $u$ of $c$.
:::

::: proposition prop:hpri-turning (Properties of the turning number) {lean="none: Mathlib has no turning number"}
Let $c$ be a regular closed curve with an angle $u$.

1. $u(s + 1) - u(s) = 2\pi \operatorname{tn}(c)$ for each $s$. So $\operatorname{tn}(c)$ does not depend on the base point.
2. For the curve $\bar{c}(s) = c(-s)$ and for the mirror image $c^*$ of $c$ in a line, $\operatorname{tn}(\bar{c}) = \operatorname{tn}(c^*) = -\operatorname{tn}(c)$.
3. Regularly homotopic curves have the same turning number.
:::

::: proof
1. Since $c'$ has period $1$, the continuous function $u(s + 1) - u(s)$ has its values in $2\pi\mathbb{Z}$. So it is constant, and at $s = 0$ it is $2\pi \operatorname{tn}(c)$. Another angle differs from $u$ by a constant, which cancels.

2. We have $\bar{c}'(s) = -c'(-s)$, so $u(-s) + \pi$ is an angle of $\bar{c}$. It changes by $u(-1) - u(0) = -2\pi \operatorname{tn}(c)$. The reflection in a line has the form $z \mapsto a \bar{z} + b$ with $a = e^{i\alpha}$. So $\alpha - u$ is an angle of $c^*$.

3. For a regular homotopy $c_t$ the map $(s, t) \mapsto c_t'(s) / |c_t'(s)|$ is a homotopy of loops in the circle. So the degree is constant (@lem:fgrp-degree-homotopy).
:::

::: example ex:hpri-turning (Turning numbers)
For $k \neq 0$ the curve $e^{2\pi i k s}$ runs $|k|$ times around the circle, in the negative direction if $k < 0$. Its derivative is $2\pi i k \, e^{2\pi i k s}$, so its turning number is $k$. In particular, the circle and the circle with the opposite direction have the turning numbers $1$ and $-1$. By @prop:hpri-turning no regular homotopy in the plane turns the circle inside out.

The figure eight $c(s) = \bigl( \sin 2\pi s, \sin 4\pi s \bigr)$ has $c'(s) = 2\pi (\cos 2\pi s, 2\cos 4\pi s)$. If $\cos 2\pi s = 0$, then $\cos 4\pi s = -1$, so $c$ is regular. Further $c'(-s) = c'(s)$. So $u(-s) - u(s)$ is constant, and it is $0$ at $s = 0$. This gives $u(1/2) = u(-1/2)$, and the turning number is $0$. @fig:hpri-turning shows curves with four different turning numbers.
:::

::: figure fig:hpri-turning {fig=g9-hpri-turning width=1.0}
Four regular closed curves with some of their tangent directions, and below each curve its tangent loop as an angle $u / 2\pi$. (a) The figure eight has turning number $0$. (b) An oval has turning number $1$. (c) A curve with a small inner loop has turning number $2$. (d) A circle with the negative direction has turning number $-1$.
:::

## Curves in the plane

::: theorem thm:hpri-whitney-graustein (Whitney-Graustein theorem) {lean="none: Mathlib has no turning number and no regular homotopy"}
Two regular closed curves in the plane are regularly homotopic if and only if they have the same turning number.
:::

For each integer $k$ there is a curve with the turning number $k$, by @ex:hpri-turning. So the **Whitney-Graustein theorem** says that the classes of regular closed curves correspond to the integers.

::: proof
*Plan.* One direction is @prop:hpri-turning. For the other one, we bring both curves into a normal form. Then we join the two *angles* by a segment, and we find the curves by integration. An integral of a periodic function is not periodic unless the mean is $0$, so we subtract the mean. We must show that this does not make the derivative $0$.

*Normal form.* Let $c$ be regular with the length $L$ and the turning number $k$. The following homotopies are regular.

- Multiply $c$ by the numbers from $1$ to $1/L$. Now the length is $1$.
- Let $\sigma(s) = \int_0^s |c'|$. This is a diffeomorphism of $\mathbb{R}$ with $\sigma(s + 1) = \sigma(s) + 1$. The functions $\varphi_r(s) = (1 - r) s + r \sigma^{-1}(s)$ have positive derivatives and $\varphi_r(s + 1) = \varphi_r(s) + 1$. So $c \circ \varphi_r$, $0 \leq r \leq 1$, is a regular homotopy from $c$ to a curve with $|c'| = 1$.
- Change the base point: $c(s + rb)$ for $0 \leq r \leq 1$ and a fixed number $b$. Then rotate $c$ and translate it.

By the last two moves we may assume that $c(0) = 0$ and $c'(s) = e^{iu(s)}$ with $u(0) = 0$. If $k = 0$, the angle $u$ has period $1$. In this case we choose the new base point as a point where $u$ has its maximum. After the rotation $u(0) = 0$ and $u \leq 0$.

*The homotopy.* Let $c_0$ and $c_1$ be in normal form with the same turning number $k$ and the angles $u_0$ and $u_1$. For $0 \leq r \leq 1$ put
$$ u_r = (1 - r) u_0 + r u_1, \qquad m_r = \int_0^1 e^{i u_r(s)} \, ds, \qquad c_r(s) = \int_0^s \bigl( e^{i u_r(\sigma)} - m_r \bigr) \, d\sigma . $$ {#eq:hpri-wg}
Since $u_r(s + 1) = u_r(s) + 2\pi k$, the function $e^{iu_r}$ has period $1$. The integrand has period $1$ and mean $0$, so $c_r$ has period $1$. It is smooth in $(r, s)$. For $r = 0$ we have $m_0 = \int_0^1 c_0' = 0$, so @eq:hpri-wg gives back $c_0$, and in the same way $c_1$.

*The function $u_r$ is not constant.* For $k \neq 0$ this follows from $u_r(1) - u_r(0) = 2\pi k$. Let $k = 0$, and suppose that $u_r$ is constant. Then $u_r = u_r(0) = 0$. Both $(1 - r) u_0$ and $r u_1$ are $\leq 0$, so both are $0$. At least one of the numbers $1 - r$ and $r$ is not $0$, so $u_0 = 0$ or $u_1 = 0$ everywhere. The curve with this angle is $c_i(s) = s$, which is not closed. This is a contradiction.

*The curve $c_r$ is regular.* We show $|m_r| < 1$. Then $c_r'(s) = e^{iu_r(s)} - m_r \neq 0$. Write $m_r = |m_r| e^{i\alpha}$. Then
$$ |m_r| = \int_0^1 \operatorname{Re} \bigl( e^{i(u_r(s) - \alpha)} \bigr) \, ds = \int_0^1 \cos \bigl( u_r(s) - \alpha \bigr) \, ds . $$
The continuous integrand is at most $1$. It is not $1$ everywhere, since then $u_r$ would have all its values in $\alpha + 2\pi\mathbb{Z}$ and would be constant. So the integral is less than $1$.
:::

For $k = 0$ the choice of the base point matters. Without it, $u_1 = -u_0$ is possible, and then $u_{1/2} = 0$ and $c_{1/2}' = 0$.

## Curves in space

For a regular closed curve $c$ in $\mathbb{R}^3$ the tangent loop lies in the sphere $S^2$. A loop in $S^2$ has no degree, so we expect no obstruction.

::: proposition prop:hpri-space-curves (Closed curves in space) {lean="none: Mathlib has no regular homotopy"}
Any two regular closed curves in $\mathbb{R}^3$ are regularly homotopic.
:::

::: proof
As in the last proof we may assume $|c_i'| = 1$ and $c_i(0) = \mathbf{0}$ for $i = 0, 1$. The tangent loops $T_i = c_i' \colon S^1 \to S^2$ have the mean $\int_0^1 T_i = \mathbf{0}$. So they are not constant.

*A path of loops that are not constant.* Every point of $S^1$ is a critical point of $T_i$. So both images have measure zero in $S^2$ by Sard's theorem (@thm:pou-sard), and there is a point $q$ outside both. The stereographic projection from $q$ is a diffeomorphism $\psi \colon S^2 \setminus \{q\} \to \mathbb{R}^2$. Let $a_i = \psi \circ T_i$. For $j = 1, 2, 3$ let $e_j(s) = (\cos 2\pi j s, 0)$. Suppose that one of the loops $(1 - r) a_i + r e_j$ is constant. Then $r \neq 0$, and $e_j' = \mu a_i'$ with a number $\mu \neq 0$. No two of the functions $e_1', e_2', e_3'$ are proportional, so for each $i$ this happens for at most one $j$. So there is a $j$ for which it happens neither for $a_0$ nor for $a_1$. We go along segments from $a_0$ to $e_j$ and from $e_j$ to $a_1$, and we join the two pieces smoothly at $e_j$ with the step $h$. With $\psi^{-1}$ this gives a smooth family $T_r$, $0 \leq r \leq 1$, of loops in $S^2$ that starts at $T_0$, ends at $T_1$ and contains no constant loop.

*Integration.* Let $m_r = \int_0^1 T_r$ and $c_r(s) = \int_0^s (T_r - m_r)$. As before $c_r$ has period $1$. If $m_r \neq \mathbf{0}$, then $|m_r|$ is the mean of the function $\langle T_r(s), m_r / |m_r| \rangle$. It is at most $1$, and it is not $1$ everywhere, since $T_r$ is not constant. So $|m_r| < 1$ and $c_r' = T_r - m_r \neq \mathbf{0}$. Since $m_0 = m_1 = \mathbf{0}$, the family joins the two given curves.
:::

## Curves on the sphere

On the sphere the plane picture misleads. There is more room, since a curve can go around the back. But there is also something new to count.

::: example ex:hpri-sphere-curves (The two directions of a circle on the sphere)
The circles of latitude
$$ c_h(s) = \bigl( \sqrt{1 - h^2} \cos 2\pi s, \ \sqrt{1 - h^2} \sin 2\pi s, \ h \bigr), \qquad -1 < h < 1, $$
are regular curves on $S^2$. Move $h$ from $1/2$ to $-1/2$, over the equator. Then turn the sphere by the angle $\pi$ around the first axis. This map sends $(x, y, z)$ to $(x, -y, -z)$. The end is $c_{1/2}(-s)$. So on the sphere the circle and the circle with the opposite direction are regularly homotopic. In the plane they are not.

*An invariant.* For a regular closed curve $c$ on $S^2$ let $v = c'/|c'|$, and let $\Phi_c(s) \in SO(3)$ be the matrix with the columns $c(s)$, $v(s)$ and $c(s) \times v(s)$. This is a loop in $SO(3)$. The covering $\rho \colon S^3 \to SO(3)$ of @thm:lgp-su2-so3 sends $q$ and $-q$ to the same rotation. Lift $\Phi_c$ to a path $\tilde{\Phi}$ in $S^3$ (@lem:lgp-lifting). Then $\tilde{\Phi}(1) = \varepsilon(c) \tilde{\Phi}(0)$ with a sign $\varepsilon(c) = \pm 1$. The other lift is $-\tilde{\Phi}$, and it has the same sign. For a regular homotopy $c_t$ the matrices $\Phi_{c_t}(s)$ depend continuously on $(s, t)$. They lift to a continuous map on the square, so the sign cannot change.

*The value for a curve that comes from the plane.* Let $\psi \colon \mathbb{R}^2 \to S^2 \setminus \{q\}$ be the inverse of a stereographic projection. Let $c$ be a regular closed curve in the plane with an angle $u$ and the turning number $k$. We show $\varepsilon(\psi \circ c) = (-1)^k$. The curves $\psi(tc)$ with $0 < t \leq 1$ are regular. Their unit tangent vector is $v_t = d\psi_{tc}(c') / |d\psi_{tc}(c')|$, and this formula makes sense for $t = 0$ too. So the loops $\Phi_{\psi(tc)}$ extend continuously to $t = 0$. The limit has the first column $x_0 = \psi(\mathbf{0})$. The second column is $d\psi_{\mathbf{0}}(e^{iu(s)})$ divided by its length. Since $\psi$ preserves angles, this vector is a fixed unit vector turned around $x_0$ by the angle $u(s)$ or $-u(s)$. So the limit loop is $R(x_0, \pm u(s)) \, \Phi$ with a fixed matrix $\Phi$. By part 2 of @thm:lgp-su2-so3 it lifts to
$$ \bigl( \cos \tfrac{u(s)}{2} \pm \sin \tfrac{u(s)}{2} \, x_0 \bigr) \, q_0 . $$
From $s = 0$ to $s = 1$ the number $u/2$ grows by $k\pi$, so the factor changes its sign $k$ times. This gives $(-1)^k$.

*The figure eight.* On the sphere the circle has the sign $-1$, and the figure eight has the sign $+1$. So they are not regularly homotopic, even on the sphere. @exr:hpri-sphere-two-classes shows that this sign is the only invariant.
:::

::: check chk:hpri-regular
1. What is the turning number of the curve $c(s) = e^{2\pi i s} + \frac{1}{4} e^{6 \pi i s}$? Show first that $c$ is regular.
2. In the proof of @thm:hpri-whitney-graustein let $c_0$ be the circle and $c_1$ the same circle with another base point. What is $c_r$ in normal form?
3. Where does the proof of @prop:hpri-space-curves fail for curves in the plane?
:::
