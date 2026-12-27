---
title: No local invariants
---

Which maps keep a contact structure? The flow of a Reeb field does, but there are many more. This section finds all vector fields whose flows keep $\xi$. There is one for each function. Then it shows that all contact forms of one dimension look the same near a point.

::: definition def:cntc-contactomorphism (Contactomorphism) {lean="none: Mathlib has no differential forms on manifolds"}
Let $\xi = \ker\alpha$ and $\xi' = \ker\alpha'$ be contact structures on $N$ and $N'$. A **contactomorphism** is a diffeomorphism $\varphi \colon N \to N'$ with $d\varphi(\xi) = \xi'$. Equivalently, $\varphi^*\alpha' = f\alpha$ for a function $f$ without zeros.
:::

## Contact Hamiltonians

::: proposition prop:cntc-hamiltonian (Contact Hamiltonians) {lean="none: Mathlib has no flows of vector fields on manifolds"}
Let $\alpha$ be a contact form on $N$ with the Reeb field $R$.

1. For each smooth function $h$ on $N$ there is exactly one vector field $X_h$ with
$$ \alpha(X_h) = h , \qquad i_{X_h}d\alpha = dh(R)\,\alpha - dh . $$ {#eq:cntc-hamiltonian}
2. Where the flow $\varphi_t$ of $X_h$ is defined, it satisfies
$$ \varphi_t^*\alpha = \exp\Big(\int_0^t dh(R) \circ \varphi_s \, ds\Big)\,\alpha . $$ {#eq:cntc-factor}
So it keeps $\xi$.
3. If the flow of a vector field $X$ keeps $\xi$, then $X = X_h$ for $h = \alpha(X)$.
:::

::: proof
*Part 1.* A field with $\alpha(X) = h$ has the form $X = hR + Y$ with $Y \in \xi$, and then $i_Xd\alpha = i_Yd\alpha$. Since $d\alpha$ is nondegenerate on $\xi$, there is exactly one $Y \in \xi$ for which $i_Yd\alpha$ and $-dh$ agree on $\xi$. It is smooth. On $\xi$ the second equation of @eq:cntc-hamiltonian says this. On $R$ both sides are $0$, because $\alpha(R) = 1$. So the equation holds on the whole tangent space.

*Part 2.* By Cartan's formula $L_{X_h}\alpha = dh + i_{X_h}d\alpha = dh(R)\,\alpha$. So
$$ \frac{d}{dt}\varphi_t^*\alpha = \varphi_t^*L_{X_h}\alpha = \big(dh(R) \circ \varphi_t\big)\,\varphi_t^*\alpha . $$
At a fixed point this is a linear differential equation in one cotangent space, and @eq:cntc-factor is its solution.

*Part 3.* If $\varphi_t^*\alpha = g_t\alpha$ for all small $t$, the derivative at $t = 0$ is $L_X\alpha = g\alpha$ with a function $g$. For $h = \alpha(X)$ this says $dh + i_Xd\alpha = g\alpha$. The value on $R$ gives $g = dh(R)$. So $X$ satisfies @eq:cntc-hamiltonian.
:::

The function $h$ is the *contact Hamiltonian* of the field. It depends on the form $\alpha$, not only on $\xi$. For $h = 1$ the field is $R$. The flow keeps the form $\alpha$ itself exactly if $dh(R) = 0$, that is, if $h$ is constant along the Reeb orbits. In contrast to a symplectic flow, a contact flow does not have to keep $h$: the derivative of $h$ along $X_h$ is $dh(R)\,h$.

The proposition gives the Reeb field of $f\alpha$ for a function $f$ without zeros. Its flow keeps $\xi$, and $\alpha$ takes the value $1/f$ on it. So it is the field $X_{1/f}$ of $\alpha$. Now @eq:cntc-hamiltonian shows how the derivative of $f$ turns the Reeb field.

For $\alpha_0 = dz - p \, dq$ on $\mathbb{R}^3$ the equations of $X_h$ are
$$ q' = -\frac{\partial h}{\partial p} , \qquad p' = \frac{\partial h}{\partial q} + p\,\frac{\partial h}{\partial z} , \qquad z' = h - p\,\frac{\partial h}{\partial p} . $$ {#eq:cntc-hamilton-coordinates}
Indeed $z' - pq' = h$, and $q' \, dp - p' \, dq$ is the right side of @eq:cntc-hamiltonian. In more dimensions the formulas are the same with sums. Take $h = -H(q, p)$, without $z$. Then $q' = H_p$ and $p' = -H_q$ are Hamilton's equations, and $z' = pq' - H$. So $z$ grows by the action $\int p \, dq - H \, dt$, and the flow keeps $\alpha_0$. A dependence on $z$ gives new motions. For $h = z$ the flow is $(q, p, z) \mapsto (q, e^tp, e^tz)$. It keeps the planes and multiplies $\alpha_0$ by $e^t$. @exr:cntc-friction treats a pendulum with friction in this way.

## The theorem of Darboux

::: theorem thm:cntc-darboux (Darboux's theorem for contact forms) {lean="none: Mathlib has no Darboux theorem"}
Let $\alpha$ be a contact form on a manifold $N$ of dimension $2n + 1$, and let $x \in N$. There is a chart $(q_1, \dots, q_n, p_1, \dots, p_n, z)$ around $x$, with $x$ at the origin, in which
$$ \alpha = dz - \sum_{i=1}^n p_i \, dq_i . $$
:::

::: proof
*Step 1: a flow box.* The Reeb field has no zeros. By @thm:vff-flow-box there is a chart $(s, w)$ around $x$, with values in $(-\varepsilon, \varepsilon) \times W$ for an open ball $W \subset \mathbb{R}^{2n}$ around $0$, in which $R = \partial_s$. Then $\alpha(\partial_s) = 1$. As $L_{\partial_s}\alpha = 0$, the coefficients of $\alpha$ do not depend on $s$. So $\alpha = ds + \beta$ with a 1-form $\beta$ on $W$. For $n = 0$ there is no $\beta$, and $z = s$ is the chart.

*Step 2: coordinates on the slice.* We have $d\alpha = d\beta$. The projection to $W$ maps each hyperplane of $\ker\alpha$ isomorphically onto the tangent space of $W$, because its kernel is the line of $R$. So the closed form $d\beta$ is nondegenerate on $W$. By @thm:darb-darboux there are coordinates $(q, p)$ around $0 \in W$ with $d\beta = \sum_i dq_i \wedge dp_i$. We make $W$ smaller, so that it is a ball in these coordinates.

*Step 3: the last coordinate.* The form $\beta + \sum_i p_i \, dq_i$ is closed, since $d(\sum_i p_i \, dq_i) = -\sum_i dq_i \wedge dp_i$. On a ball it is $df$ for a function $f$ with $f(0) = 0$ (@thm:drc-poincare-lemma). Put $z = s + f$. Then $(q, p, z)$ is a chart, and $\alpha = ds + df - \sum_i p_i \, dq_i = dz - \sum_i p_i \, dq_i$.
:::

So the form itself has no local invariants, and not only its planes. Near each point the Reeb field is $\partial_z$. What can differ between two contact forms is global, as the closed orbits of the last section.

::: example ex:cntc-skate-darboux (The skate in standard coordinates)
For the skate form @eq:cntc-skate-form there are standard coordinates on all of $\mathbb{R}^3$:
$$ q = \theta , \qquad z = x\sin\theta - y\cos\theta , \qquad p = x\cos\theta + y\sin\theta . $$ {#eq:cntc-skate-darboux}
The derivative of $z$ is $\sin\theta \, dx - \cos\theta \, dy + p \, d\theta$, so $\alpha = dz - p \, dq$. The numbers have a meaning. Seen from the skate, the starting point $0$ of the plane lies at the distance $\lvert z\rvert$ from the line of the blade, and $\lvert p\rvert$ is the distance along this line. A turn in place is a motion in $q$ with $z' = pq'$.
:::

::: check chk:cntc-darboux
1. Compute the flow of $X_h$ for $h = q$ and for $h = p$ on $(\mathbb{R}^3, dz - p \, dq)$.
2. Let $h$ be constant along the Reeb orbits. Show that $X_h$ and $R$ have commuting flows.
3. Is there a contact form whose Reeb field has a zero?
:::
