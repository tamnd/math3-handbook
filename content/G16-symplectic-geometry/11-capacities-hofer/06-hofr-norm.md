---
title: The Hofer norm
---

A capacity measures sets. This section starts to measure maps. The size of a Hamiltonian diffeomorphism is the infimum of the total oscillation over the Hamiltonians that generate it. The rules of @prop:hflw-group-rules make this size a norm on the group, and the norm gives a distance that does not change under left or right products.

## Length and norm

Let $(M, \omega)$ be a symplectic manifold, and let $H$ be a Hamiltonian with compact support, as in @sec:hflw-time. So $H$ is smooth on $[0, 1] \times M$, and it is $0$ outside $[0, 1] \times K$ for a compact set $K$. If $M$ is closed, then each smooth $H$ is allowed. For a function $f$ on $M$ that is constant outside a compact set, the *oscillation* is
$$ \operatorname{osc} f = \max f - \min f . $$ {#eq:hofr-osc}
The oscillation does not change if we add a constant to $f$, and $\operatorname{osc}(f \circ \psi) = \operatorname{osc} f$ for each bijection $\psi$ of $M$.

Let $o(t) = \operatorname{osc} H_t$. The function $H$ is uniformly continuous on the compact set $[0, 1] \times K$, and it is $0$ outside this set. So $\max H_t$ and $\min H_t$ are continuous in $t$, and so is $o$. If $M$ is not closed, then $H_t$ takes the value $0$ outside $K$, so $\max H_t \ge 0 \ge \min H_t$.

::: definition def:hofr-hofer-norm (Hofer length and Hofer norm) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
The *Hofer length* of a Hamiltonian $H$ with compact support is
$$ L(H) = \int_0^1 \operatorname{osc} H_t \, dt . $$ {#eq:hofr-length}
The **Hofer norm** of $\varphi \in \operatorname{Ham}(M)$ is the infimum of $L(H)$ over all $H$ with compact support and $\varphi_H = \varphi$. We write it $\lVert \varphi \rVert$.
:::

The number $L(H)$ is the length of the path $\varphi_H^t$ for the size $\operatorname{osc}$ on the Hamiltonians, which are the velocities of the path. So $\lVert \varphi \rVert$ is the infimum of the lengths of the Hamiltonian paths from the identity to $\varphi$.

::: example ex:hofr-autonomous (A function that does not depend on time)
Let $F$ be a smooth function on $M$ with compact support, and let $\varphi = \varphi_F$ be the time one map of its flow. The constant path $H_t = F$ gives $\lVert \varphi \rVert \le \operatorname{osc} F$. Let $M = \mathbb{R}^2$, and let $F = g(\pi|z|^2)$ with $g$ decreasing, $g(u) = 1 - u$ for $u \le \frac12$, and $g(u) = 0$ for $u \ge 1$. As in @sec:hofr-hofer-zehnder, the flow turns the circle $\pi|z|^2 = u$ with the angular speed $-2\pi g'(u)$. For $u < \frac12$ this is $2\pi$, so $\varphi$ is the identity on the disc $\pi|z|^2 < \frac12$. And $\lVert \varphi \rVert \le 1$.
:::

The upper bound is the easy half. A lower bound for $\lVert \varphi \rVert$ is a statement about all the Hamiltonians that generate $\varphi$. @sec:hofr-energy gives the first lower bounds.

## The rules

::: proposition prop:hofr-norm-rules (Rules for the Hofer norm) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
Let $\varphi, \chi \in \operatorname{Ham}(M)$, and let $\psi$ be a symplectomorphism of $M$. Then
$$ \lVert \varphi\chi \rVert \le \lVert \varphi \rVert + \lVert \chi \rVert , \qquad \lVert \varphi^{-1} \rVert = \lVert \varphi \rVert , \qquad \lVert \psi^{-1}\varphi\psi \rVert = \lVert \varphi \rVert , $$ {#eq:hofr-norm-rules}
and $\lVert \mathrm{id} \rVert = 0$.
:::

::: proof
Let $\varphi = \varphi_H$ and $\chi = \varphi_K$. By @eq:hflw-rules the product $\varphi\chi$ is the time one map of the flow of $G_t = H_t + K_t \circ (\varphi_H^t)^{-1}$. For each $t$ we have $\max G_t \le \max H_t + \max K_t$ and $\min G_t \ge \min H_t + \min K_t$. So $\operatorname{osc} G_t \le \operatorname{osc} H_t + \operatorname{osc} K_t$, and $L(G) \le L(H) + L(K)$. Hence $\lVert \varphi\chi \rVert \le L(H) + L(K)$. Take the infimum over $H$ and then over $K$.

The inverse $\varphi^{-1}$ is the time one map of the flow of $-H_t \circ \varphi_H^t$, and $\psi^{-1}\varphi\psi$ is that of $H_t \circ \psi$. Both functions have the same oscillation as $H_t$ at each time. So $\lVert \varphi^{-1} \rVert \le \lVert \varphi \rVert$ and $\lVert \psi^{-1}\varphi\psi \rVert \le \lVert \varphi \rVert$. Apply these to $\varphi^{-1}$ and to $\psi^{-1}\varphi\psi$ with $\psi^{-1}$. This gives the opposite inequalities. The function $H = 0$ generates the identity.
:::

::: definition def:hofr-hofer-metric (Hofer distance) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
The **Hofer distance** of $\varphi, \chi \in \operatorname{Ham}(M)$ is $d(\varphi, \chi) = \lVert \varphi^{-1}\chi \rVert$.
:::

::: corollary cor:hofr-bi-invariant (The distance is bi-invariant) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
The Hofer distance is symmetric, it satisfies the triangle inequality, and $d(\varphi, \varphi) = 0$. For $\theta \in \operatorname{Ham}(M)$ we have $d(\theta\varphi, \theta\chi) = d(\varphi, \chi) = d(\varphi\theta, \chi\theta)$.
:::

::: proof
Symmetry is the rule for inverses: $(\varphi^{-1}\chi)^{-1} = \chi^{-1}\varphi$. The product rule gives $d(\varphi, \kappa) = \lVert (\varphi^{-1}\chi)(\chi^{-1}\kappa) \rVert \le d(\varphi, \chi) + d(\chi, \kappa)$. Left products cancel: $(\theta\varphi)^{-1}\theta\chi = \varphi^{-1}\chi$. For right products, $(\varphi\theta)^{-1}\chi\theta = \theta^{-1}(\varphi^{-1}\chi)\theta$, and the rule for conjugates applies.
:::

The corollary does not say that $d(\varphi, \chi) > 0$ for $\varphi \ne \chi$. This is the hard part. For $M = \mathbb{R}^{2n}$ it follows from the energy capacity inequality of @sec:hofr-energy, which Hofer proved when he introduced the norm [@hofer1990]. For all symplectic manifolds it is a theorem of Lalonde and McDuff [@lalondemcduff1995], which @sec:hofr-energy states.

The choice of the oscillation matters. Hofer's norm uses the largest values of $H_t$. Eliashberg and Polterovich asked what happens if we use the $L^p$ norm $(\int |H_t|^p \omega_0^n)^{1/p}$ on $\mathbb{R}^{2n}$ in its place. For each $1 \le p < \infty$ the answer is negative: the result is not a metric [@eliashbergpolterovich1993].

## Hamiltonians with a flat start and end

The proof in @sec:hofr-energy glues a path of maps to constant paths, and it needs a Hamiltonian that is $0$ near the times $0$ and $1$. It also needs $\operatorname{osc} K_t$ below a fixed number for each $t$, not only on average. The last rule of @eq:hflw-rules, a change of time, gives both.

::: lemma lem:hofr-flat-time (Flat start and end) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
Let $\varphi \in \operatorname{Ham}(M)$, and let $\delta > 0$. There is a Hamiltonian $K$ with compact support such that $\varphi_K = \varphi$, $K_t = 0$ for $t$ near $0$ and near $1$, and $\operatorname{osc} K_t < \lVert \varphi \rVert + \delta$ for all $t \in [0, 1]$.
:::

::: proof
Choose $H$ with $\varphi_H = \varphi$ and $L(H) < \lVert \varphi \rVert + \frac{\delta}{2}$.

*A flat start and end.* Let $\rho_1 \colon [0, 1] \to [0, 1]$ be smooth with $\rho_1' \ge 0$, $\rho_1 = 0$ near $0$ and $\rho_1 = 1$ near $1$. Such a map comes from the smooth step of @lem:pou-step. By @eq:hflw-rules the function $G_t = \rho_1'(t) H_{\rho_1(t)}$ generates the path $\varphi_H^{\rho_1(t)}$, so $\varphi_G = \varphi$. It is $0$ near $t = 0$ and $t = 1$. Since $\rho_1' \ge 0$, the substitution $u = \rho_1(t)$ gives
$$ L(G) = \int_0^1 \rho_1'(t)\, o\bigl(\rho_1(t)\bigr) \, dt = \int_0^1 o(u) \, du = L(H) , \qquad o(u) = \operatorname{osc} H_u . $$ {#eq:hofr-flat-length}

*An even speed.* Let $o_1(u) = \operatorname{osc} G_u$. It is continuous, and it is $0$ near $u = 0$ and $u = 1$. Let $\delta' = \frac{\delta}{6}$. By the theorem of Weierstrass (@thm:weierstrass-approximation) there is a polynomial $p$ with $|p - o_1 - 2\delta'| < \delta'$ on $[0, 1]$. So $o_1 + \delta' < p < o_1 + 3\delta'$, and $p > 0$. Let
$$ P = \int_0^1 p(u)\,du , \qquad \tau(u) = \frac{1}{P}\int_0^u p(v)\,dv , \qquad \rho_2 = \tau^{-1} . $$ {#eq:hofr-even-speed}
The map $\tau$ is a smooth bijection of $[0, 1]$ with $\tau' = p/P > 0$, so $\rho_2$ is smooth with $\rho_2' = P/p(\rho_2)$. Let $K_t = \rho_2'(t) G_{\rho_2(t)}$. Then $\varphi_K = \varphi_G = \varphi$, and $K_t = 0$ near $t = 0$ and $t = 1$, because $\rho_2(0) = 0$ and $\rho_2(1) = 1$. With $u = \rho_2(t)$,
$$ \operatorname{osc} K_t = \frac{P\, o_1(u)}{p(u)} < P < L(G) + 3\delta' < \lVert \varphi \rVert + \tfrac{\delta}{2} + \tfrac{\delta}{2} . $$ {#eq:hofr-even-bound}
The first inequality holds because $o_1 < p$. The second one holds because $p < o_1 + 3\delta'$ and $\int_0^1 o_1 = L(G)$.
:::

The second step makes the speed of the path even. A path that is fast for a short time and slow for a long time has the same length as a path with constant speed. The change of time spreads the length over the whole interval.

::: check chk:hofr-norm
1. Let $M$ be closed, and let $H_t = F + c(t)$ with a smooth function $c$ that depends only on $t$. Show that $\varphi_H = \varphi_F$ and $L(H) = L(F)$.
2. Use @prop:hofr-norm-rules to show $\lVert \varphi^k \rVert \le |k|\,\lVert \varphi \rVert$ for each integer $k$.
3. In @ex:hofr-autonomous, let $\widehat F = F - 1$. Why is $\widehat F$ not allowed on $\mathbb{R}^2$, although it generates the same flow?
:::
