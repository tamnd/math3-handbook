---
title: Fixed points and zeros
---

A fixed point of $f \colon M \to M$ is a point where the graph of $f$ meets the diagonal. A zero of a vector field is a fixed point of its flow. So one intersection number counts both, and cohomology computes it.

## The class of the diagonal

Let $M$ be a compact connected oriented manifold of dimension $m \geq 1$ without boundary. The manifold $M \times M$ has the product orientation, and the diagonal $\Delta$ has the orientation of $M$. We write $H^q(M)$ for the de Rham cohomology. Let $a_1, a_2, \dots$ be a basis of $H^*(M)$, where $a_i$ has the degree $q_i$. By Poincaré duality (@prop:drc-poincare-duality) there is a dual basis $b_1, b_2, \dots$, where $b_j$ has the degree $m - q_j$ and
$$ \int_M a_i \wedge b_j = \delta_{ij} . $$ {#eq:oint-dual-basis}
For different degrees $q_i \neq q_j$ the form $a_i \wedge b_j$ does not have the degree $m$, and the integral is $0$ by definition. Let $\pi_1, \pi_2 \colon M \times M \to M$ be the projections. The manifold $M$ is a finite CW complex by @thm:pou-triangulation. Chapter 6 gives the homotopy type of such a complex without a triangulation. By the Künneth formula (@thm:cup-kunneth) and the theorem of de Rham (@thm:drc-de-rham) the products $\pi_1^*a_k \wedge \pi_2^*b_l$ are a basis of $H^*(M \times M)$. In this basis
$$ [\eta_\Delta] = \sum_i (-1)^{q_i m} \, \pi_1^* b_i \wedge \pi_2^* a_i . $$ {#eq:oint-diagonal-class}

We check this formula. By @prop:oint-dual-form it is enough to check the rule @eq:oint-dual-rule for the forms $\omega = \pi_1^*a_k \wedge \pi_2^*b_l$ of degree $m$, so for $q_k = q_l = q$. On the diagonal both projections are the identity of $M$. So $\int_\Delta \omega = \int_M a_k \wedge b_l = \delta_{kl}$. On the other side
$$ \pi_1^* b_i \wedge \pi_2^* a_i \wedge \pi_1^*a_k \wedge \pi_2^*b_l = (-1)^{q_i q} \, \pi_1^*(b_i \wedge a_k) \wedge \pi_2^*(a_i \wedge b_l) . $$
The integral over $M \times M$ is $(-1)^{q_i q} \int_M b_i \wedge a_k \int_M a_i \wedge b_l$. It is $0$ for $i \neq l$. For $i = l$ we have $q_i = q$ and $b_i \wedge a_k = (-1)^{(m - q)q} a_k \wedge b_i$, so it is $(-1)^{q^2 + (m - q)q} \delta_{kl} = (-1)^{qm} \delta_{kl}$. The factor $(-1)^{q_i m}$ in @eq:oint-diagonal-class makes this $\delta_{kl}$, as the rule asks.

## Counting fixed points

A fixed point $x$ of a smooth map $f$ is nondegenerate if $\det(1 - df_x) \neq 0$, so if $1$ is not an eigenvalue of $df_x \colon T_xM \to T_xM$. The Lefschetz number $L(f)$ is the alternating sum of the traces of $f$ on the homology groups (@def:lef-number). The **Lefschetz fixed point formula** says that $L(f)$ counts the fixed points of $f$ with signs.

::: theorem thm:oint-lefschetz-count (Lefschetz fixed point formula) {lean="none: Mathlib has no Lefschetz number and no intersection theory"}
Let $M$ be a compact connected oriented manifold of dimension $m \geq 1$ without boundary. Let $f \colon M \to M$ be continuous with the graph map $\gamma_f(x) = (x, f(x))$.

1. $I(\gamma_f, \Delta) = L(f)$.
2. If $f$ is smooth and all its fixed points are nondegenerate, then they are finitely many, and
$$ \sum_{f(x) = x} \operatorname{sign} \det(1 - df_x) = L(f) . $$ {#eq:oint-lefschetz}
:::

::: proof
1. Both sides depend only on the homotopy class of $f$, so let $f$ be smooth. By @thm:oint-intersection-form and @eq:oint-diagonal-class
$$ I(\gamma_f, \Delta) = \int_M \gamma_f^* \eta_\Delta = \sum_i (-1)^{q_i m} \int_M b_i \wedge f^* a_i . $$
Let $f^*a_i = \sum_j c_{ji} a_j$, where only $j$ with $q_j = q_i$ occur. Then $\int_M b_i \wedge f^*a_i = c_{ii} (-1)^{(m - q_i) q_i}$. The sign $(-1)^{q_i m + (m - q_i) q_i}$ is $(-1)^{q_i}$. So the sum is $\sum_q (-1)^q \operatorname{tr}(f^* | H^q(M))$. The space $H^q(M)$ is dual to $H_q(M; \mathbb{R})$, and $f^*$ is the transpose of $f_*$ (@thm:drc-de-rham, @thm:coh-uct). So the traces are those of $f_*$, also over $\mathbb{Q}$, and the sum is $L(f)$.

2. Let $A = df_x$ in a positive basis of $T_xM$. By @eq:oint-sign the sign of the crossing of $\gamma_f$ and $\Delta$ at $x$ is that of
$$ \det \begin{pmatrix} I & I \\ A & I \end{pmatrix} = \det \begin{pmatrix} I & I \\ 0 & I - A \end{pmatrix} = \det (I - A) . $$ {#eq:oint-graph-det}
So $\gamma_f \pitchfork \Delta$ exactly if all fixed points are nondegenerate. The left side of @eq:oint-lefschetz is $I(\gamma_f, \Delta)$.
:::

The result @thm:lef-lefschetz says that $f$ has a fixed point if $L(f) \neq 0$. For a smooth map with nondegenerate fixed points we now know how many there are, with signs.

::: example ex:oint-fixed-points (Three maps)
*A rotation of $S^2$* by an angle $s$ that is not a multiple of $2\pi$ fixes the two poles. At a pole $df$ is the rotation by $\pm s$, and $\det(1 - df) = 2 - 2\cos s > 0$. The sum is $2$, and $L = 1 + 1 = 2$.

*The map of $T^2$ with the matrix $A = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$.* Here $\det(1 - A) = (-1) \cdot 0 - 1 = -1$. By @thm:lef-torus there is one fixed point, $\mathbf{0}$, with the sign $-1$. The traces on $H_0$, $H_1$, $H_2$ are $1$, $3$, $1$, so $L = 1 - 3 + 1 = -1$.

*The map $z \mapsto z^d$ of $S^1$.* The traces are $1$ and $d$, so $L = 1 - d$. For $d \neq 1$ there are $|d - 1|$ fixed points with $df = d$. Each has the sign of $1 - d$.
:::

## The flow of a field

Let $V$ be a smooth field on a compact manifold without boundary, and $\theta_t$ its flow, which is defined for all $t$ (@thm:vff-compact-complete). A zero of $V$ is a fixed point of each $\theta_t$. A closed orbit with period $t$ also consists of fixed points of $\theta_t$, but for small $t \neq 0$ there are no such orbits. @fig:oint-flow shows the smallest example.

::: figure fig:oint-flow {fig=g9-oint-flow width=0.95}
(a) The field $v(x) = \frac{1}{2\pi}\sin(2\pi x)$ on the circle $\mathbb{R}/\mathbb{Z}$. It leaves $0$ and goes to $\frac{1}{2}$. (b) The graph $\Gamma$ of $\theta_{-t}$ for $t = 0.8$ meets the diagonal $\Delta$ only at the two zeros. At $0$ the slope of $\Gamma$ is less than $1$, so $1 - \theta_{-t}' > 0$. At $\frac{1}{2}$ it is larger than $1$. The signs are the indices.
:::

::: lemma lem:oint-short-time (Fixed points of the flow for a short time) {lean="none: Mathlib has no index of a zero of a vector field"}
Let $M$ be a compact manifold of dimension $m \geq 1$ without boundary, and $V$ a smooth field whose zeros are all nondegenerate, with the flow $\theta_t$. There is an $\varepsilon > 0$ such that

1. for $0 < |t| < \varepsilon$ the fixed points of $\theta_t$ are exactly the zeros of $V$;
2. for $0 < t < \varepsilon$ and each zero $p$, the sign of $\det \bigl( 1 - d(\theta_{-t})_p \bigr)$ is $\operatorname{ind}_p(V)$.
:::

::: proof
Let $x_0 \in M$, and work in a chart at $x_0$. For $|t|$ small and $x$ near $x_0$
$$ \theta_t(x) - x = \int_0^1 \frac{\partial}{\partial s} \theta_{st}(x) \, ds = t \, G(t, x) , \qquad G(t, x) = \int_0^1 V(\theta_{st}(x)) \, ds . $$ {#eq:oint-quotient}
The function $G$ is smooth, and $G(0, x) = V(x)$. For $t \neq 0$ the point $x$ is fixed by $\theta_t$ exactly if $G(t, x) = \mathbf{0}$.

*Near a zero $p$.* The map $(t, x) \mapsto (t, G(t, x))$ has an invertible derivative at $(0, p)$, since $dV_p$ is invertible. So it is injective for $|t| < \varepsilon_p$ and $x$ in a neighbourhood $O_p$ (@thm:tgt-inverse-function). We have $G(t, p) = \mathbf{0}$ for all these $t$, so no other $x \in O_p$ has $G(t, x) = \mathbf{0}$.

*Away from the zeros.* If $V(x_0) \neq \mathbf{0}$, then $G(t, x) \neq \mathbf{0}$ for all $(t, x)$ near $(0, x_0)$. The set $M \setminus \bigcup_p O_p$ is compact, so finitely many such neighbourhoods cover it. The zeros are finitely many too, so a common $\varepsilon$ exists for part 1.

*The sign.* Differentiate @eq:oint-quotient with $-t$ in place of $t$ at the point $p$. This gives $1 - d(\theta_{-t})_p = t \, D_xG(-t, p)$. The determinant is $t^m \det D_xG(-t, p)$. For small $t > 0$ it has the sign of $\det D_xG(0, p) = \det dV_p$, which is the index by @lem:oint-index-diffeo.
:::

The time $-t$ is the right one. For the time $t > 0$ the sign of $\det(1 - d\theta_t)$ is $(-1)^m \operatorname{ind}_p(V)$.

## The theorem of Poincaré and Hopf

We now apply the formula to the flow of a vector field. The result is the **Poincaré-Hopf theorem for manifolds**.

::: theorem thm:oint-poincare-hopf (Poincaré-Hopf theorem for manifolds) {lean="none: Mathlib has no index of a zero of a vector field"}
Let $M$ be a compact manifold without boundary, and $V$ a continuous vector field on $M$ with finitely many zeros. Then
$$ \sum_{V(p) = 0} \operatorname{ind}_p(V) = \chi(M) . $$ {#eq:oint-poincare-hopf}
:::

::: proof
For $m = 0$ both sides are the number of points. Let $m \geq 1$. Both sides are additive over the components, so let $M$ be connected. By @thm:pou-triangulation $\chi(M)$ is defined, and by @prop:lef-homotopy-invariance it is $L(\mathrm{id}_M)$.

*$M$ is orientable.* Step 1 of the proof of @thm:oint-index-sum gives a smooth field with nondegenerate zeros and the same sum of indices. So let $V$ be such a field, and choose $t$ with $0 < t < \varepsilon$ as in @lem:oint-short-time. The map $\theta_{-t}$ is homotopic to the identity by $\theta_{-st}$, $s \in [0, 1]$. So
$$ \chi(M) = L(\theta_{-t}) = \sum_{\theta_{-t}(p) = p} \operatorname{sign} \det \bigl( 1 - d(\theta_{-t})_p \bigr) = \sum_{V(p) = 0} \operatorname{ind}_p(V) . $$

*$M$ is not orientable.* Let $\pi \colon \widetilde{M} \to M$ be the orientation double cover (@prop:stk-double-cover). It is a compact oriented manifold, and $\pi$ is a local diffeomorphism. The field $\widetilde{V}(q) = d\pi_q^{-1}(V(\pi(q)))$ has two zeros over each zero $p$ of $V$, and both have the index $\operatorname{ind}_p(V)$ by @lem:oint-index-diffeo. So twice the sum for $V$ is the sum for $\widetilde{V}$, which is $\chi(\widetilde{M})$. By @prop:cell-covering-euler $\chi(\widetilde{M}) = 2\chi(M)$.
:::

For oriented surfaces this is a theorem of G3. G5 proves one consequence in general: a closed manifold with $\chi(M) \neq 0$ has no field without zeros (@thm:lef-euler). Now each field with finitely many zeros computes $\chi(M)$.

## Fields without zeros

If $\chi(M) = 0$, the zeros of a field can still be there, but their indices cancel. The degree theorem lets us remove them.

::: theorem thm:oint-hopf-field (Fields without zeros) {lean="none: Mathlib has no index of a zero of a vector field"}
Let $M$ be a compact connected manifold of dimension $m \geq 1$ without boundary. Then $M$ has a smooth vector field without zeros exactly if $\chi(M) = 0$.
:::

::: proof
If there is a field without zeros, then $\chi(M) = 0$ by @thm:oint-poincare-hopf. Now let $\chi(M) = 0$. For $m = 1$ the manifold is a circle, and it has the field $\partial_\theta$. Let $m \geq 2$. As in Step 2 of the proof of @thm:oint-index-sum, choose smooth fields $w_i$ that span $T_xM$ at each $x$. By @thm:trnv-parametric some field $V = \sum_i s_i w_i$ is transverse to the zero section, so its zeros are nondegenerate. By @lem:oint-move-points there is a diffeomorphism $\phi$ of $M$ that brings all zeros into the interior of a closed ball $B$ in one chart. Replace $V$ by the field $\phi_*V$, which has the same indices. On $B$ it is a map $v \colon B \to \mathbb{R}^m$. By @lem:oint-direction the degree of $v/|v|$ on $\partial B$ is the sum of the indices, which is $\chi(M) = 0$. So, as in Step 1 of the proof of @thm:oint-hopf-degree, there is a continuous map $g \colon B \to \mathbb{R}^m$ without zeros and with $g = v$ on $\partial B$. The field that is $g$ on $B$ and $V$ outside $B$ is continuous and has no zero. Its length has a positive minimum on $M$. So a smooth field that is close enough to it has no zero either.
:::

In dimension $0$ the only field is zero, and $\chi(M) > 0$. So of all closed connected surfaces only the torus and the Klein bottle have a field without zeros. Every closed manifold of odd dimension has one, by @prop:pdual-odd-euler. For $S^1$ and $S^3$ we can write it down; for a general $3$-manifold the theorem gives it without a formula.

::: check chk:oint-poincare-hopf
1. A field on a closed surface has three zeros, with the indices $2$, $-1$ and $-3$. Which surfaces are possible?
2. Why does the field on the circle in @fig:oint-flow have the sum $0$, and what does @eq:oint-lefschetz say for its flow?
3. Is there a map $f \colon S^2 \to S^2$ of degree $1$ without fixed points? And of degree $-1$?
:::
