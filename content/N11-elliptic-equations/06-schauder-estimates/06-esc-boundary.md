---
title: Up to the boundary
---

## Reflection

Let $B_R^+(y) = \{ x \in B_R(y) : x_n > 0 \}$ for a point $y$ of the plane $\{ x_n = 0 \}$, and let $u = 0$ on the flat side of this half-ball. How smooth is $u$ up to the flat side? For harmonic functions the answer is a reflection: the odd extension of $u$ is harmonic in the whole ball. So the decay lemma holds in half-balls. We only have to see what the reflection does to the gradient (@fig:esc-reflection).

::: figure fig:esc-reflection {fig=n11-esc-reflection width=0.9}
Level lines of the harmonic function $v = x_2 (1 + x_1 + \frac12 x_1^2 - \frac16 x_2^2)$ in the upper half-disc and of its odd reflection in the lower half. (a) $v$; positive levels are solid and negative ones dashed. (b) $\partial_1 v$, which is odd again. (c) $\partial_2 v$, which is even, so it need not be small at the flat side.
:::

In the figure $\partial_1 v = 0$ on the flat side, but $\partial_2 v$ is not. So the right constants to compare $\nabla v$ with are the multiples of $e_n$. For $g \in L^2(E)$ with values in $\mathbb{R}^n$ let
$$ J_n(g, E) = \min_{m \in \mathbb{R}} \int_E |g - m e_n|^2 \, dx = \sum_{i<n} \int_E g_i^2 \, dx + J(g_n, E) . $$ {#eq:esc-oscillation-flat}
Then $J(g, E) \le J_n(g, E)$, and the rules @eq:esc-oscillation-rules hold for $J_n$ too.

::: lemma lem:esc-half-decay (Decay in half-balls)
Let $A_0$ be a constant symmetric matrix as in @lem:esc-comparison. Let $F \in L^2(B_R^+)$ with values in $\mathbb{R}^n$, and let $w \in H^1(B_R^+)$ have trace $0$ on the flat side and satisfy $-\operatorname{div}(A_0 \nabla w) = -\operatorname{div} F$ in $B_R^+$. Then for $0 < r \le R$
$$ J_n(\nabla w, B_r^+) \le C \Big( \frac rR \Big)^{n+2} J_n(\nabla w, B_R^+) + C \, J(F, B_R^+) , $$ {#eq:esc-half-decay}
where $C$ depends only on $n$, $a_0$ and $a_1$.
:::

::: proof
*The Laplacian without a right side.* Let $A_0 = I$ and $F = 0$, and call the function $v$. Extend it by $v(x', -x_n) = -v(x', x_n)$. Since the trace is $0$, the extension is in $H^1(B_R)$. For $\varphi \in C_c^\infty(B_R)$ let $\varphi^*(x) = \varphi(x', x_n) - \varphi(x', -x_n)$. It is $0$ on the flat side, so it is in $H_0^1(B_R^+)$, and
$$ \int_{B_R} \nabla v \cdot \nabla \varphi \, dx = \int_{B_R^+} \nabla v \cdot \nabla \varphi^* \, dx = 0 . $$
So $v$ is harmonic in $B_R$. For $i < n$ the function $\partial_i v$ is odd in $x_n$, so its mean over each ball $B_r$ is $0$, and $\int_{B_r^+} |\partial_i v|^2 \, dx = \frac12 J(\partial_i v, B_r)$. The function $\partial_n v$ is even, so its means over $B_r$ and $B_r^+$ are equal, and $J(\partial_n v, B_r^+) = \frac12 J(\partial_n v, B_r)$. Now @lem:esc-decay for $\nabla v$ gives @eq:esc-half-decay with $F = 0$.

*A general matrix without a right side.* There is a linear map $S$ with $S A_0 S^T = I$ that takes the half-space $\{ x_n > 0 \}$ to itself: take $A_0^{-1/2}$ and then a rotation. So $S^T e_n = \sigma e_n$ with some $\sigma > 0$. Let $v(x) = \tilde v(Sx)$. Then $\tilde v$ is harmonic by @eq:edq-transformed, and $\nabla v - m e_n = S^T \big( \nabla \tilde v - \frac m\sigma e_n \big)$. The map $S$ and its inverse have norms at most $\frac1\kappa$, with $\kappa \in (0, 1)$ that depends only on $a_0$ and $a_1$. So $B_{\kappa r}^+ \subset S(B_r^+) \subset B_{r/\kappa}^+$. For $r \le \kappa^2 R$ the result for $\tilde v$ on $B_{r/\kappa}^+ \subset B_{\kappa R}^+$ gives the result for $v$. For $r > \kappa^2 R$ it holds with $C = \kappa^{-2(n+2)}$.

*With a right side.* Repeat the proof of @lem:esc-comparison with $z \in H_0^1(B_R^+)$ and $v = w - z$. The function $v$ has trace $0$ on the flat side.
:::

## The half-ball

::: lemma lem:esc-half-ball (Schauder estimate in a half-ball)
Let $L$ have the bounds $a_0$, $\Lambda$ on $B_1^+$, and let $f \in C^{0,\gamma}(\bar B_1^+)$. Let $u \in C^2(\bar B_1^+)$ satisfy $Lu = f$ in $B_1^+$ and $u = 0$ on the flat side. Then $u \in C^{2,\gamma}(\bar B_{1/2}^+)$ and
$$ \lVert u \rVert_{C^{2,\gamma}(\bar B_{1/2}^+)} \le C \big( \sup |u| + \lVert f \rVert_{C^{0,\gamma}(\bar B_1^+)} \big) , $$
where $C$ depends only on $n$, $\gamma$, $a_0$ and $\Lambda$.
:::

::: proof
We follow the proof of @thm:esc-interior with $\frac12 \le s < t \le \frac78$, $N_t = \sup_{B_t^+} (|u| + |\nabla u| + |D^2 u|)$, and we put $Q = [f]_\gamma + N_t$. As there we show
$$ [D^2 u]_{\gamma; B_s^+} \le C_1 (t - s)^{-\gamma} \, Q . $$ {#eq:esc-one-pair-half}
Then the step "Absorbing" works word for word, because @lem:esc-interpolation holds on half-balls.

*Tangential derivatives at the flat side.* Let $k < n$ and $w = \partial_k u$. Then $w = 0$ on the flat side. Let $y$ be a point of the flat side of $B_s^+$, and freeze the coefficients at $y$. As in @thm:esc-interior $w$ satisfies the equation of @lem:esc-half-decay in $B_R^+(y)$ with $J(F, B_R^+(y)) \le C R^{n+2\gamma} Q^2$ for $R \le R_0 = t - s$. By @lem:esc-iteration
$$ J_n \big( \nabla w, B_r^+(y) \big) \le C \, \frac{r^{n+2\gamma}}{R_0^{2\gamma}} \, Q^2 \qquad (r \le R_0) . $$ {#eq:esc-flat-point}

*Tangential derivatives at the other points.* Let $x_0 \in B_s^+$ have the distance $d$ to the flat side, let $y$ be its projection to this side, and let $r \le \frac12 R_0$. If $d \le r$, then $B_r(x_0) \cap B_1^+ \subset B_{2r}^+(y)$, and @eq:esc-flat-point bounds $J(\nabla w, B_r(x_0) \cap B_1^+)$ by $C r^{n+2\gamma} R_0^{-2\gamma} Q^2$. If $r < d$, let $\rho = \min(d, \frac12 R_0)$. The ball $B_\rho(x_0)$ lies in the half-ball. The interior argument on this ball gives
$$ J \big( \nabla w, B_r(x_0) \big) \le C \Big( \frac r\rho \Big)^{n+2\gamma} J \big( \nabla w, B_\rho(x_0) \big) + C r^{n+2\gamma} Q^2 . $$
If $\rho = d$, then $B_d(x_0) \subset B_{2d}^+(y)$ with $2d \le R_0$, and @eq:esc-flat-point bounds the first term. If $\rho = \frac12 R_0$, use $J \le C R_0^n Q^2$. In all cases $J(\nabla w, B_r(x_0) \cap B_1^+) \le C r^{n+2\gamma} R_0^{-2\gamma} Q^2$. The set $U = B_1^+$ is convex, so @thm:esc-campanato applies with $V = B_s^+$ and gives @eq:esc-one-pair-half for all $\partial_{ik} u$ with $k < n$.

*The last derivative.* The equation gives
$$ \partial_{nn} u = -\frac{1}{a_{nn}} \Big( f + \sum_{(i,j) \ne (n,n)} a_{ij} \, \partial_{ij} u - b \cdot \nabla u - cu \Big) , \qquad a_{nn} \ge a_0 . $$ {#eq:esc-last}
By @prop:esc-rules the right side has a seminorm of at most $C (t - s)^{-\gamma} Q$ on $B_s^+$.
:::

## The global estimate

For $n \ge 2$ let $U$ be bounded. The boundary is *of class $C^{m,\gamma}$* if the functions $\psi$ in @def:esb-lipschitz-domain can be chosen of class $C^{m,\gamma}$. For $n = 1$ each bounded interval has this property.

::: theorem thm:esc-global (Global Schauder estimate)
Let $U$ be bounded with a boundary of class $C^{2,\gamma}$, and let $L$ have the bounds $a_0$, $\Lambda$ on $U$. Let $f \in C^{0,\gamma}(\bar U)$ and $G \in C^{2,\gamma}(\bar U)$, and let $u \in C^2(\bar U)$ satisfy
$$ Lu = f \ \text{ in } U , \qquad u = G \ \text{ on } \partial U . $$
Then $u \in C^{2,\gamma}(\bar U)$ and
$$ \lVert u \rVert_{C^{2,\gamma}(\bar U)} \le C \big( \sup_U |u| + \lVert f \rVert_{C^{0,\gamma}(\bar U)} + \lVert G \rVert_{C^{2,\gamma}(\bar U)} \big) , $$ {#eq:esc-global}
where $C$ depends only on $U$, $\gamma$, $a_0$ and $\Lambda$. If $c \ge 0$, the term $\sup_U |u|$ can be left out.
:::

The proof covers $\bar U$ by small sets of two kinds, as in @fig:esc-cover.

::: figure fig:esc-cover {fig=n11-esc-cover width=0.6}
The cover in the proof. The images of half-balls cover a neighborhood of the boundary, and balls inside $U$ cover the rest. Each set is drawn at half size, in which the estimate holds; the dashed curve around one of each kind shows the full size.
:::

::: proof
*Boundary value 0.* The function $u - G$ solves the equation with the right side $f - LG$, whose norm in $C^{0,\gamma}(\bar U)$ is at most $\lVert f \rVert + C \lVert G \rVert_{C^{2,\gamma}}$ by @prop:esc-rules, since $G$ and $\nabla G$ are in $C^{0,\gamma}(\bar U)$ by @thm:esm-embedding. So let $G = 0$.

*Flattening.* Let $x_0 \in \partial U$. The map $\Phi$ of @eq:edq-flatten and its inverse $\Psi = \Phi^{-1}$ are of class $C^{2,\gamma}$. After a translation and a change of scale $\Phi$ is defined on $\bar B_1$ with $\Phi(0) = x_0$, it maps $\bar B_1^+$ into $\bar U$, and the flat side goes to $\partial U$. Let $w = u \circ \Phi$, so $u = w \circ \Psi$. By the chain rule
$$ \partial_{ij} u = \sum_{k,l} (\partial_{kl} w \circ \Psi) \, \partial_i \Psi_k \, \partial_j \Psi_l + \sum_k (\partial_k w \circ \Psi) \, \partial_{ij} \Psi_k . $$ {#eq:esc-chain}
So $\tilde L w = f \circ \Phi$ with
$$ \tilde a_{kl} = \Big( \sum_{i,j} a_{ij} \, \partial_i \Psi_k \, \partial_j \Psi_l \Big) \circ \Phi , \qquad \tilde b_k = \Big( \sum_i b_i \, \partial_i \Psi_k - \sum_{i,j} a_{ij} \, \partial_{ij} \Psi_k \Big) \circ \Phi , \qquad \tilde c = c \circ \Phi . $$ {#eq:esc-flat-operator}
Here we see why the boundary must be of class $C^{2,\gamma}$: the second derivatives of $\Psi$ are in the coefficients. By @prop:esc-rules $\tilde L$ has bounds $\tilde a_0$, $\tilde \Lambda$ that depend only on $U$, $a_0$ and $\Lambda$. By @lem:esc-half-ball $w$ is bounded in $C^{2,\gamma}(\bar B_{1/2}^+)$ by $C (\sup |u| + \lVert f \rVert_{C^{0,\gamma}})$. By @eq:esc-chain so is $u$ on $\Phi(B_{1/2}^+)$.

*The cover.* Finitely many sets $\Phi(B_{1/2})$ cover the compact set $\partial U$, and with balls $B_{R/2}(x)$, $B_R(x) \subset U$, they cover $\bar U$. On the balls use @eq:esc-interior-scaled. There is a number $\delta > 0$ such that two points of $\bar U$ at a distance less than $\delta$ lie in one set of the cover. For such points the seminorm of $D^2 u$ is bounded by the local estimates. For $|x - y| \ge \delta$ use $|D^2 u(x) - D^2 u(y)| \le 2 \delta^{-\gamma} \sup |D^2 u| \, |x - y|^\gamma$. This proves @eq:esc-global.

*The case $c \ge 0$.* By @prop:emx-bound $\sup_U |u| \le \sup_{\partial U} |G| + C \sup_U |f|$, with $C$ that depends only on $U$, $a_0$ and $\Lambda$.
:::

The term $\sup |u|$ cannot be left out for every $c$. If $\lambda_1$ is the first eigenvalue of $-\Delta$ and $u_1$ its eigenfunction, then $-\Delta u - \lambda_1 u = 0$ has the solutions $t u_1$ for all $t$ (@exr:esc-uniqueness-needed). In general the term is needed exactly if the homogeneous problem has a solution that is not $0$.

::: check chk:esc-boundary
1. Why does the proof of @lem:esc-half-ball treat only $\partial_k u$ with $k < n$ by the decay lemma?
2. Let $u = 0$ on the flat side. Which of the second derivatives $\partial_{ij} u$ are $0$ there?
3. A domain has a boundary of class $C^{1,1}$ that is not of class $C^2$. Which coefficients of $\tilde L$ are not Hölder continuous?
4. Write down @eq:esc-global for $n = 1$, $L u = -u''$, and prove it directly.
:::
