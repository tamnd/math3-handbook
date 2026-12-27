---
title: The nondegenerate case
---

If all fixed points are nondegenerate, then there are at least $4^n$ of them. For $n = 1$ this is $4$ in the place of $3$, and for large $n$ the difference is great. The proof counts how much the cohomology of $X^b$ can change when $b$ passes the value of a nondegenerate critical point.

## The Morse lemma

Let $f$ be a smooth function near a critical point $p$. In a chart let $A$ be the matrix of the second derivatives of $f$ at $p$. The point is *nondegenerate* if $A$ is invertible, and the number $\lambda$ of negative squares of $A$ is its *index*. Both do not depend on the chart, since at a critical point $A$ changes like the matrix of a quadratic form.

::: lemma lem:genf-morse-lemma (Morse lemma) {lean="none: Mathlib has no Morse lemma"}
Let $p$ be a nondegenerate critical point of the index $\lambda$. Then there is a chart $v = (v^-, v^+)$ around $p$ with $v(p) = 0$, $v^- \in \mathbb{R}^\lambda$ and
$$ f = f(p) - |v^-|^2 + |v^+|^2 . $$ {#eq:genf-morse-form}
:::

::: proof
We use the path method of Moser, as for the theorem of Darboux in Chapter 2. Take a chart $z$ with $p = 0$, let $f(p) = 0$, and put $f_0(z) = \frac12\langle Az, z \rangle$ and $f_t = (1 - t)f_0 + tf$. We look for a field $X_t$ with $X_t(0) = 0$ whose flow $\psi_t$ satisfies $f_t \circ \psi_t = f_0$. The derivative in $t$ must be $0$, so we need
$$ f - f_0 + \langle \nabla f_t, X_t \rangle = 0 . $$ {#eq:genf-moser}
By Taylor's formula along the segment from $0$ to $z$,
$$ f(z) - f_0(z) = \langle R(z)z, z \rangle , \quad R(z) = \int_0^1(1 - r)\bigl( D^2f(rz) - A \bigr)\,dr , \qquad \nabla f_t(z) = B_t(z)z , \quad B_t(z) = \int_0^1D^2f_t(rz)\,dr . $$
The matrices $R$ and $B_t$ are symmetric, and $B_t(0) = A$ is invertible. So $B_t(z)$ is invertible for all $t \in [0, 1]$ if $z$ is near $0$. The field $X_t(z) = -B_t(z)^{-1}R(z)z$ solves @eq:genf-moser, because $\langle B_tz, X_t \rangle = \langle z, B_tX_t \rangle$. It is $0$ at $0$, so its flow exists near $0$ up to the time $1$. Then $f \circ \psi_1 = f_0$, and a linear change of the variables brings $f_0$ to the form @eq:genf-morse-form.
:::

In this chart the point $p$ is the only critical point. So nondegenerate critical points are isolated.

## Passing a critical level

::: proposition prop:genf-morse-inequality (Inequalities of Morse) {lean="none: Mathlib has no singular cohomology of pairs"}
Let $E$ be a generating function quadratic at infinity on $T^m \times \mathbb{R}^k$, and let $r$ be the index of its quadratic form.

1. Let $a < b$ not be critical values, and let all critical points with values in $(a, b)$ be nondegenerate. Then $\dim H^q(X^b, X^a)$ is at most the number of the critical points of index $q$ with values in $(a, b)$.
2. If all critical points of $E$ are nondegenerate, then for each $q$ at least $\binom mq$ of them have the index $r + q$. So $E$ has at least $2^m$ critical points.
:::

::: proof
*One level.* The critical points in question are isolated and form a compact set, so they are finite in number. Suppose first that they have the same value $\gamma$. Call them $p_1, \dots, p_l$ and their indices $\lambda_1, \dots, \lambda_l$. Take disjoint charts as in @lem:genf-morse-lemma. In the chart of $p_i$ let $P_i$ be the box $|v^-| < \rho$, $|v^+| < \rho$, with a small $\rho$. Let $P$ be the union of the boxes. By part 3 of @lem:genf-flow there are $\varepsilon < \rho^2$ and $T$ with $\varphi_T(X^{\gamma + \varepsilon}) \subseteq X^{\gamma - \varepsilon} \cup P$. We take $\varepsilon$ so small that $a < \gamma - \varepsilon$ and $\gamma + \varepsilon < b$. Let
$$ Y = X^{\gamma + \varepsilon} , \qquad B = X^{\gamma - \varepsilon} , \qquad W = (P \cap Y) \cup B . $$
Let $i \colon (W, B) \to (Y, B)$ be the inclusion and $h \colon (Y, B) \to (W, B)$ the map $\varphi_T$. Then $i \circ h$ is homotopic to the identity of $(Y, B)$ through the maps $\varphi_t$. So $h^* \circ i^* = \mathrm{id}$, and $i^*$ is injective. Hence
$$ \dim H^q(Y, B) \le \dim H^q(W, B) . $$

*The handles.* The set $W \setminus P$ is closed in $W$ and lies in the open set $B$. So by excision $H^*(W, B) \cong H^*(P \cap Y, P \cap B)$, and this is the direct sum over the boxes. In the box $P_i$ the two sets are
$$ |v^+|^2 - |v^-|^2 < \varepsilon \quad \text{and} \quad |v^+|^2 - |v^-|^2 < -\varepsilon . $$
The homotopy $v^+ \mapsto (1 - t)v^+$ keeps both. It ends in the pair of the ball $|v^-| < \rho$ and the shell $\sqrt\varepsilon < |v^-| < \rho$ in $\mathbb{R}^\lambda$, with $\lambda = \lambda_i$. If $\lambda = 0$, this is a point and the empty set. If $\lambda \ge 1$, stretch the ball radially to $\mathbb{R}^\lambda$. Then the pair is the one in the proof of @lem:genf-classes with a point in the place of $T^m$. In both cases the cohomology is $\mathbb{F}_2$ in the degree $\lambda$ and $0$ in all other degrees. So $\dim H^q(W, B)$ is the number of the $i$ with $\lambda_i = q$.

*Several levels.* The exact sequence @eq:genf-triple gives $\dim H^q(Y, A) \le \dim H^q(Y, B) + \dim H^q(B, A)$ for each triple. Between two levels without critical values the group is $0$ by @lem:genf-flow. So we cut $[a, b]$ into pieces at noncritical levels such that each piece contains at most one critical value, and add. This proves part 1.

*Part 2.* All critical points are nondegenerate, so there are finitely many. Take $a < -C$ and $b > C$ such that all critical values are in $(a, b)$. By @lem:genf-classes the map $\alpha \mapsto \alpha w$ is injective from $H^q(T^m)$ to $H^{r + q}(X^b, X^a)$. By @thm:cup-kunneth the dimension of $H^q(T^m)$ is $\binom mq$. Now part 1 gives the first claim, and $\sum_q\binom mq = 2^m$.
:::

@fig:genf-morse shows the step for a saddle in the plane. The set $W$ is $B$ with a bridge. For an index $\lambda$ the bridge is a ball of dimension $\lambda$, made a little thick, and it is attached along its boundary.

::: figure fig:genf-morse {fig=g16-genf-morse width=0.95}
The level set of a saddle $f = v_+^2 - v_-^2$ with $\varepsilon = .3$ and a box with $\rho = 1$. (a) The set $B = \{ f < -\varepsilon \}$, dark, has two parts, on the left and on the right. The set $Y = \{ f < \varepsilon \}$, light, joins them. The dashed square is the box $P$. (b) The set $W$ consists of $B$ and the part of $Y$ in the box. The arrows show the flow of $-\nabla f$, which moves $Y$ into $W$.
:::

## The Hessian of the discrete action

To use the proposition we must know when a critical point of $\mathcal{A}$ is nondegenerate.

::: lemma lem:genf-hessian (The kernel of the Hessian) {lean="none: planned for the Lean file of this chapter"}
Let $\Phi_j$, $V_j$ and $\Phi = \Phi_{N - 1} \circ \dots \circ \Phi_0$ be as in @def:genf-discrete-action, and let $(z_0, \dots, z_{N - 1})$ be a critical point of $\mathcal{A}$. Let $S$ be the matrix of the second derivatives of $\mathcal{A}$ there. Then
$$ \ker S \to \ker\bigl( d\Phi(z_0) - 1 \bigr) , \qquad (\delta z_0, \dots, \delta z_{N - 1}) \mapsto \delta z_0 $$
is an isomorphism. So the critical point is nondegenerate exactly if the fixed point $z_0$ of $\Phi$ is.
:::

::: proof
A list $(\delta z_j)$ is in $\ker S$ exactly if the derivatives of the expressions in @eq:genf-gradient in its direction vanish. We put $\delta z_N = \delta z_0$, and write $V = V_j$ with the derivatives taken at $(x_{j + 1}, y_j)$. The conditions are
$$ (1 - \partial_x\partial_yV)\,\delta x_{j + 1} = \delta x_j + \partial_y^2V\,\delta y_j , \qquad \delta y_{j + 1} = \delta y_j - \partial_x^2V\,\delta x_{j + 1} - \partial_y\partial_xV\,\delta y_j $$ {#eq:genf-linear-step}
for each $j$. The matrix $1 - \partial_x\partial_yV$ is invertible, because the map $(x', y) \mapsto (x' - \partial_yV(x', y), y)$ is the inverse of the diffeomorphism $G_j(x, y) = (x', y)$. So for each $\delta z_j$ there is exactly one solution $\delta z_{j + 1}$. If we differentiate @eq:genf-step at $z_j$ in the direction $\delta z_j$, we see that this solution is $d\Phi_j(z_j)\,\delta z_j$.

So $\ker S$ consists of the lists with $\delta z_{j + 1} = d\Phi_j(z_j)\,\delta z_j$ for all $j$ and $\delta z_N = \delta z_0$. Such a list is determined by $\delta z_0$. By the chain rule, a vector $\delta z_0$ gives a closed list exactly if $d\Phi(z_0)\,\delta z_0 = \delta z_0$.
:::

For a small map with $N = 1$ this says that $z$ is a nondegenerate critical point of $V$ exactly if it is a nondegenerate fixed point of $\Phi$.

::: theorem thm:genf-nondegenerate-torus (Nondegenerate maps of the torus) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
Let $\varphi \in \operatorname{Ham}(T^{2n})$ be such that all its contractible fixed points are nondegenerate. Then there are at least $4^n$ of them.
:::

::: proof
As in the proof of @thm:genf-arnold-torus the contractible fixed points are the critical points of $\mathcal{A}$ on $T^{2n} \times \mathbb{R}^{2n(N - 1)}$. By @lem:genf-hessian all of them are nondegenerate. By @prop:genf-morse-inequality with $m = 2n$ there are at least $2^{2n} = 4^n$.
:::

The proof gives more. At least $\binom{2n}{q}$ of the critical points have the index $n(N - 1) + q$. In @ex:genf-two-steps the indices are $1$, $2$, $2$ and $3$, and the bounds for $q = 0, 1, 2$ are $1$, $2$ and $1$. So there the bounds are exact.

::: check chk:genf-morse
1. Find the indices of the critical points of $\cos 2\pi x + \cos 2\pi y$ on $T^2$, and compare them with the bounds of @prop:genf-morse-inequality for $k = 0$.
2. In @fig:genf-morse, what is the pair in the box $P$ after the homotopy $v^+ \mapsto (1 - t)v^+$? Compute its cohomology.
3. Why does @thm:genf-nondegenerate-torus not apply to the identity of $T^{2n}$?
:::
