---
title: Darboux's theorem
---

Now we use Moser's method near one point. The path of forms is a segment, and the primitive comes from the lemma of Poincaré. We need a little more than a primitive: it must vanish at the point, so that the point does not move. We prove the lemma for a submanifold in place of a point, because @sec:darb-tubular needs it in this form.

## A primitive that vanishes on a submanifold

::: lemma lem:darb-relative-poincare (The relative lemma of Poincaré) {lean="none: Mathlib has no homotopy formula for forms on manifolds"}
Let $U$ be a manifold and $Q \subseteq U$ an embedded submanifold. Let $H \colon U \times \mathbb{R} \to U$ be a smooth map such that $H(x, 1) = x$ and $H(x, 0) \in Q$ for all $x \in U$, and $H(x, t) = x$ for all $x \in Q$. Let $\eta$ be a closed $k$-form on $U$, $k \ge 1$, whose restriction to $Q$ is $0$.

1. There is a $(k-1)$-form $\beta$ on $U$ with $d\beta = \eta$ and $\beta_x = 0$ for each $x \in Q$.
2. If $\eta_x = 0$ on all of $T_xU$ for each $x \in Q$, then $\beta$ can be chosen such that in each chart also the first partial derivatives of its coefficients vanish on $Q$.
:::

::: proof
Let $K$ be the homotopy operator of @def:drc-homotopy-operator, and let $\beta = K(H^*\eta)$. We write $H_t(x) = H(x, t)$. By @lem:drc-homotopy-formula and $d\eta = 0$,
$$ d\beta = H_1^*\eta - H_0^*\eta = \eta - 0 . $$
The second term is $0$ because $H_0$ is a map to $Q$ and the restriction of $\eta$ to $Q$ is $0$. By the definition of $K$,
$$ \beta_x(v_2, \dots, v_k) = \int_0^1 \eta_{H_t(x)}\bigl( \partial_tH(x, t),\, dH_t(v_2), \dots, dH_t(v_k) \bigr)\,dt . $$ {#eq:darb-relative-primitive}
For $x \in Q$ the point $H(x, t)$ does not move, so $\partial_tH(x, t) = 0$ and $\beta_x = 0$. This is part 1. For part 2 use a chart around a point $x \in Q$. For $x'$ near $x$ the points $H(x', t)$, $0 \le t \le 1$, stay in this chart. The coefficients of the integrand are sums of products. Each product contains one coefficient of $\eta$ at $H(x', t)$ and one coordinate of $\partial_tH(x', t)$. Both factors are $0$ at the points of $Q$. So the first derivatives of the product are $0$ there, and the integral has the same property.
:::

For a point $Q = \{ 0 \}$ in a ball $U$ of $\mathbb{R}^m$ we take $H(x, t) = h(t)x$ with the smooth step $h$ of @lem:pou-step. Then $H$ is defined for all $t \in \mathbb{R}$. For a $2$-form, @eq:darb-relative-primitive becomes
$$ \beta_x(v) = \int_0^1 s\,\eta_{sx}(x, v)\,ds $$ {#eq:darb-radial-primitive}
after the substitution $s = h(t)$. For constant coefficients this is $\frac12\eta(x, v)$.

## The theorem

::: theorem thm:darb-darboux (Darboux's theorem) {lean="none: Mathlib has no symplectic manifolds"}
Let $(M, \omega)$ be a symplectic manifold of dimension $2n$, and let $x \in M$. Then there is a chart $\Phi \colon W \to \mathbb{R}^{2n}$ with $x \in W$, $\Phi(x) = 0$ and $\omega = \Phi^*\omega_0$ on $W$. In other words, there are coordinates $q_1, \dots, q_n, p_1, \dots, p_n$ near $x$ with $\omega = \sum_i dq_i \wedge dp_i$.
:::

::: proof
*A chart that is right at the point.* Take a chart around $x$ that sends $x$ to $0$. The form $\omega$ becomes a symplectic form near $0$ in $\mathbb{R}^{2n}$. Its value at $0$ is a nondegenerate alternating form, so it has a symplectic basis (@thm:form-symplectic-basis). After a linear change of coordinates the value at $0$ is $\omega_0$. We call the form in these coordinates $\omega_1$. It is defined on a ball $V$ around $0$, and $\omega_1 = \omega_0$ at the point $0$.

*The path.* Let $\eta = \omega_1 - \omega_0$ and $\omega_t = \omega_0 + t\eta$. These forms are closed. At $0$ they are all equal to $\omega_0$. The set of the $(t, y) \in \mathbb{R} \times V$ for which $\omega_t$ is nondegenerate at $y$ is open and contains $[0, 1] \times \{ 0 \}$. So we can make $V$ smaller such that $\omega_t$ is symplectic on $V$ for all $t$ in an open interval $J \supset [0, 1]$.

*The flow.* By @lem:darb-relative-poincare there is a $1$-form $\beta$ on $V$ with $d\beta = \eta$ and $\beta_0 = 0$. Let $X_t$ be the field with $i_{X_t}\omega_t = -\beta$. Then $X_t(0) = 0$ for all $t$. By fact 4 of @sec:darb-moser, the flow $\varphi_t$ is defined for $0 \le t \le 1$ on a neighborhood $U$ of $0$. By @lem:darb-moser-equation, $\varphi_1^*\omega_1 = \omega_0$ on $U$. The map $\varphi_1$ is a diffeomorphism from $U$ onto a neighborhood of $0$, and $\varphi_1(0) = 0$. So the first chart followed by $\varphi_1^{-1}$ is the chart $\Phi$.
:::

This result is the **Darboux theorem**. A chart as in the theorem is a **Darboux chart**. Its coordinates are the [[canonical-coordinates|canonical coordinates]] of C8. There the theorem was stated without proof (@thm:cano-darboux), and this is the proof. A Darboux chart is far from unique: composing it with any symplectomorphism between open sets of $\mathbb{R}^{2n}$ gives another one.

::: example ex:darb-chart-by-hand (Darboux coordinates by hand)
Let $\omega = (1 + q^2)\,dq \wedge dp$ on $\mathbb{R}^2$. The factor depends on $q$ only, so
$$ Q = q + \tfrac13q^3 , \quad P = p $$
satisfy $dQ \wedge dP = (1 + q^2)\,dq \wedge dp$. The map $(q, p) \mapsto (Q, P)$ is a diffeomorphism of $\mathbb{R}^2$, so here one Darboux chart covers everything. Another chart is
$$ Q = q , \quad P = (1 + q^2)\,p , $$
because $dP = (1 + q^2)\,dp + 2qp\,dq$, and the last term drops out in $dQ \wedge dP$.

Moser's method with the primitive $\sigma = \frac13q^3dp$ of $q^2dq \wedge dp$ gives the first chart. For $\omega_t = (1 + tq^2)\,dq \wedge dp$ the field is $-\frac{q^3}{3(1 + tq^2)}\,\partial_q$, and $q + \frac13tq^3$ is constant along its flow. So $\varphi_1^{-1}(q, p) = (q + \frac13q^3, p)$. Another primitive gives another field and another chart.
:::

@fig:darb-chart shows what a Darboux chart does. All cells have the same area for $\omega$, but their shapes and their usual areas are different.

::: figure fig:darb-chart {fig=g16-darb-chart width=0.95}
The second chart of @ex:darb-chart-by-hand. (a) The lines on which $Q$ or $P$ is constant, in the plane of $q$ and $p$. (b) The same lines in the plane of $Q$ and $P$. Each cell on the left has the area $\frac14$ for $\omega$, and so has each square on the right. Two cells and their images are shaded.
:::

## Two comparisons

*With a metric.* For a Riemannian metric one can also choose coordinates in which the metric is standard at one point. There is a path of metrics too, but nothing plays the role of the primitive. For a metric, coordinates in which it is standard near a point exist only when the curvature is $0$ near the point. A symplectic form has no such local invariant. So symplectic geometry is global from the start. Any question on a symplectic manifold that can be answered in a small neighborhood of a point is a question on $(\mathbb{R}^{2n}, \omega_0)$.

*With the older proof.* The proof before Moser goes by induction on $n$. Choose a function $p_1$ with $p_1(x) = 0$ and $dp_1 \ne 0$ at $x$. The flow box of the field $X_{p_1}$ (@thm:vff-flow-box) gives a function $q_1$ whose derivative along $X_{p_1}$ is $1$. Then $\omega(X_{q_1}, X_{p_1}) = dq_1(X_{p_1}) = 1$, so the set $q_1 = p_1 = 0$ is a symplectic submanifold of dimension $2n - 2$ near $x$. The induction gives coordinates on it. They are carried to a neighborhood by the flows of $X_{q_1}$ and $X_{p_1}$, which commute. This proof needs no path and no lemma of Poincaré. But it does not extend to a whole submanifold or to a group action, and Moser's method does.

::: check chk:darb-darboux
1. Find Darboux coordinates for $\omega = e^{q_1}dq_1 \wedge dp_1 + dq_2 \wedge dp_2$ on $\mathbb{R}^4$.
2. In the proof of @thm:darb-darboux, where is it used that $\omega$ is closed?
3. Compute the primitive @eq:darb-radial-primitive for $\eta = x_1\,dx_1 \wedge dx_2$ on $\mathbb{R}^2$, and check its derivative.
:::
