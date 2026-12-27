---
title: Hamiltonians that depend on time
---

We now let the function change with the time. This gives more maps, and the maps at the end of the flows are closed under products.

Let $(M, \omega)$ be a symplectic manifold. In this chapter a *Hamiltonian with compact support* is a smooth function $H \colon [0, 1] \times M \to \mathbb{R}$, $H_t = H(t, \cdot)$, that is $0$ outside $[0, 1] \times K$ for some compact set $K \subseteq M$. Smooth on $[0, 1] \times M$ means that $H$ extends to a smooth function on $J \times M$ for an open interval $J \supset [0, 1]$. A cutoff in $x$ makes the extension $0$ outside $J \times K'$ with $K'$ compact. If $M$ is closed, then each smooth $H$ is allowed.

The fields $X_{H_t}$ are $0$ outside a compact set. So the argument of fact 3 in @sec:darb-moser shows that the flow exists on all of $M$ for $0 \le t \le 1$. We write $\varphi_H^t$ for it, and $\varphi_H = \varphi_H^1$ for the last map:
$$ \frac{d}{dt}\varphi_H^t(x) = X_{H_t}(\varphi_H^t(x)) , \qquad \varphi_H^0(x) = x . $$ {#eq:hflw-time-flow}
Since $L_{X_{H_t}}\omega = 0$, @lem:darb-time-derivative gives $(\varphi_H^t)^*\omega = \omega$. The value of $H_t$ along a solution is in general not constant. Its derivative in $t$ is $\frac{\partial H}{\partial t}$ (@prop:cano-first-integral).

::: example ex:hflw-sphere-height (The height with period one)
Let $S^2$ have the area form $\sigma = d\theta \wedge dh$ of @ex:darb-cylinder. Since $\sigma(\partial_\theta, \cdot) = dh$, the field of the height is $X_h = \partial_\theta$. At the point $u$ this is the vector $e_3 \times u$, as in @prop:hmec-sphere. Its flow turns the sphere counterclockwise, seen from above, and has the period $2\pi$. So the function $H = 2\pi h$ has a flow with the period $1$, and $\varphi_H$ is the identity. The function is not constant. So $\varphi_H$ does not determine $H$, and a Hamiltonian flow can be a loop of maps. The numbers fit: $H$ takes the values from $-2\pi$ to $2\pi$, and the length $4\pi$ of this interval is the area of the sphere.
:::

@fig:hflw-sphere-height shows this flow. A point near a pole moves slowly, and all points need the same time for one turn.

::: figure fig:hflw-sphere-height {fig=g16-hflw-sphere-height width=0.85}
The flow of $H = 2\pi h$ on the unit sphere. The orbits are the circles of constant height, and the two poles are fixed. The dots on one meridian are at the time $0$. At the time $\frac18$ they are on the second meridian, at the ends of the arrows.
:::

## The rules

::: proposition prop:hflw-group-rules (Products, inverses, conjugates) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
Let $H$ and $K$ be Hamiltonians with compact support, let $\psi$ be a symplectomorphism of $M$, and let $\rho \colon [0, 1] \to [0, 1]$ be smooth with $\rho(0) = 0$. Then the following paths of maps are the flows of the functions on the right, and these functions have compact support.
$$ \begin{aligned} \varphi_H^t \circ \varphi_K^t &: \quad H_t + K_t \circ (\varphi_H^t)^{-1} , \\ (\varphi_H^t)^{-1} &: \quad -H_t \circ \varphi_H^t , \\ \psi^{-1} \circ \varphi_H^t \circ \psi &: \quad H_t \circ \psi , \\ \varphi_H^{\rho(t)} &: \quad \rho'(t)\,H_{\rho(t)} . \end{aligned} $$ {#eq:hflw-rules}
:::

::: proof
*Transport.* For a symplectomorphism $\psi$ and a function $f$ let $(\psi_*X_f)(\psi(x)) = d\psi_x(X_f(x))$. We claim that
$$ \psi_*X_f = X_{f \circ \psi^{-1}} . $$ {#eq:hflw-transport}
Indeed the pullback of the form $i_{\psi_*X_f}\omega$ by $\psi$ is $i_{X_f}(\psi^*\omega) = i_{X_f}\omega = df$. This is also the pullback of $d(f \circ \psi^{-1})$.

*Products.* By the chain rule the derivative of $\varphi_H^t(\varphi_K^t(x))$ in $t$ is
$$ X_{H_t}(y) + d\varphi_H^t\bigl( X_{K_t}(\varphi_K^t(x)) \bigr) , \qquad y = \varphi_H^t(\varphi_K^t(x)) . $$
By @eq:hflw-transport the second term is the field of $K_t \circ (\varphi_H^t)^{-1}$ at the point $y$.

*Inverses.* Let $K_t = -H_t \circ \varphi_H^t$. By the first rule $\varphi_H^t \circ \varphi_K^t$ is the flow of the function $0$, so it is the identity for all $t$.

*Conjugates and changes of time.* The derivative of $\psi^{-1} \circ \varphi_H^t \circ \psi$ is the image of $X_{H_t}$ under $\psi^{-1}$, and this is the field of $H_t \circ \psi$. The last rule is the chain rule.

*Supports.* Let $H$ and $K$ be $0$ outside $[0, 1] \times A$ and $[0, 1] \times B$ with compact sets $A$ and $B$. The maps $\varphi_H^t$ fix each point outside $A$, so they map $A$ onto $A$. Hence the first function is $0$ for $x \notin A \cup B$, the second for $x \notin A$, the third for $x \notin \psi^{-1}(A)$, and the last for $x \notin A$. All four are smooth in $(t, x)$, because $\varphi_H^t$ and its inverse are.
:::

The function of a product is not $H_t + K_t$. The first flow carries the second function along.

::: example ex:hflw-two-rotations (Two rotations of the sphere)
Let $H = \frac{\pi}{2}u_3$ and $K = \frac{\pi}{2}u_1$ on $S^2$. Then $\varphi_H^t$ is the rotation $R_t$ around $e_3$ by the angle $\frac{\pi}{2}t$, and $\varphi_K^t$ is the rotation around $e_1$ by the same angle. The product has the function
$$ H(u) + K(R_t^{-1}u) = \tfrac{\pi}{2}\,\bigl\langle u,\, e_3 + R_te_1 \bigr\rangle = \tfrac{\pi}{2}\bigl( u_3 + u_1\cos\tfrac{\pi t}{2} + u_2\sin\tfrac{\pi t}{2} \bigr) , $$
and it depends on the time, although $H$ and $K$ do not. At $t = 1$ the product takes $e_1$ to $e_2$, $e_2$ to $e_3$ and $e_3$ to $e_1$. So it is the rotation around $w = (1, 1, 1)/\sqrt3$ by the angle $\frac{2\pi}{3}$. By @ex:hflw-sphere-height, applied to the axis $w$, it is also the map $\varphi_G$ of the function $G(u) = \frac{2\pi}{3}\langle u, w \rangle$, which does not depend on the time.
:::

## The group

::: definition def:hflw-hamiltonian-diffeomorphism (Hamiltonian diffeomorphism) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
A **Hamiltonian diffeomorphism** of $(M, \omega)$ is a map $\varphi_H$ for a Hamiltonian $H$ with compact support. The set of these maps is $\operatorname{Ham}(M)$, the **group of Hamiltonian diffeomorphisms**.
:::

::: theorem thm:hflw-ham-group (The Hamiltonian maps form a group) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
$\operatorname{Ham}(M)$ is a [[normal-subgroup|normal subgroup]] of $\operatorname{Symp}(M)$. Each $\varphi_H$ is joined to the identity by the path $\varphi_H^t$ inside $\operatorname{Ham}(M)$. The group contains the group $\mathcal{G}(M)$ of @sec:darb-transitive.
:::

::: proof
Take $t = 1$ in the first three rules of @prop:hflw-group-rules. They say that products, inverses and conjugates of elements are elements. For $s \in [0, 1]$ the last rule with $\rho(t) = st$ shows that $\varphi_H^s$ is the last map of the flow of $sH_{st}$. The group $\mathcal{G}(M)$ consists of finite products of maps $\varphi_H$ for functions $H$ of compact support that do not depend on $t$. These products are in $\operatorname{Ham}(M)$.
:::

So a function that depends on time replaces a product of several flows. If $M$ is connected, @thm:darb-transitive shows that $\operatorname{Ham}(M)$ takes any $k$ different points to any $k$ different points.

Two flows can also run one after the other. Let $h$ be the smooth step of @lem:pou-step. By the last rule $\varphi_H^{h(t)}$ is a flow that starts and ends with speed $0$. So the path that is $\varphi_K^{h(2t)}$ for $t \le \frac12$ and $\varphi_H^{h(2t - 1)} \circ \varphi_K$ for $t \ge \frac12$ is smooth. It is the flow of the function
$$ 2h'(2t)\,K_{h(2t)} \quad (t \le \tfrac12) , \qquad 2h'(2t - 1)\,H_{h(2t - 1)} \quad (t \ge \tfrac12) . $$ {#eq:hflw-join}
Its last map is again $\varphi_H \circ \varphi_K$.

## Recognizing a Hamiltonian flow

Often we have a path of maps and not a function. An *isotopy through symplectomorphisms* is a family of diffeomorphisms $\varphi_t$ of $M$, $0 \le t \le 1$, that is smooth in $(t, x)$, with $\varphi_0 = \mathrm{id}$ and $\varphi_t^*\omega = \omega$ for all $t$. Its field is $X_t = \bigl( \frac{d}{dt}\varphi_t \bigr) \circ \varphi_t^{-1}$, and by @lem:darb-time-derivative each $X_t$ is symplectic. If each $i_{X_t}\omega$ is exact, we can choose a function for each time. The next lemma chooses them smoothly in $t$.

::: lemma lem:hflw-primitive (Primitives that are smooth in time) {lean="none: Mathlib has no de Rham cohomology of manifolds"}
Let $\alpha_t$, $0 \le t \le 1$, be a family of $1$-forms on a manifold $N$ that is smooth in $(t, x)$. Suppose that $\int_\gamma \alpha_t = 0$ for each $t$ and each piecewise smooth closed curve $\gamma$. Choose a point $x_j$ in each component of $N$. Then there is exactly one family of functions $H_t$ with $dH_t = \alpha_t$ and $H_t(x_j) = 0$ for all $j$. It is smooth in $(t, x)$.
:::

::: proof
Two primitives of $\alpha_t$ differ by a locally constant function, so there is at most one. For $x$ in the component of $x_j$ let $H_t(x)$ be the integral of $\alpha_t$ along a piecewise smooth curve from $x_j$ to $x$. By the hypothesis the choice of the curve does not matter. In a chart around a point $x'$ take a fixed curve from $x_j$ to $x'$, and then the segment from $x'$ to $x$. The integral is a smooth function of $(t, x)$, and its differential at $x'$ is $\alpha_t$. The point $x'$ was arbitrary.
:::

An exact form satisfies the hypothesis. So if $M$ is closed and $\varphi_t$ is an isotopy through symplectomorphisms with exact $i_{X_t}\omega$ for each $t$, then $\varphi_t = \varphi_H^t$ for a smooth $H$. If $M$ is not compact, the primitives must also have compact support. On $\mathbb{R}/\mathbb{Z} \times \mathbb{R}$ with $\omega = dq \wedge dp$ let $H = f(p)$, where $f$ is $0$ for $p \le 0$ and $1$ for $p \ge 1$. The field $f'(p)\,\partial_q$ has compact support, but no primitive of $f'(p)\,dp$ has. @exr:hflw-annulus shows that the map at the time $1$ is not in $\operatorname{Ham}$.

A *smooth path in* $\operatorname{Ham}(M)$ will always mean a flow $\varphi_H^t$ of this kind, followed by a fixed element of the group if it does not start at the identity.

::: check chk:hflw-time
1. Find the function for $\varphi_H^t \circ \varphi_H^t$ when $H$ does not depend on $t$. Which rule do you use?
2. On $\mathbb{R}^2$ the translations by $ta$ and by $tb$ have linear functions $H$ and $K$. Find $K \circ (\varphi_H^t)^{-1}$, and compare the flow of $H + K$ with the product.
3. Is each element of $\operatorname{Ham}(\mathbb{R}^2)$ equal to the identity outside some ball? Is the translation by $(1, 0)$ in $\operatorname{Ham}(\mathbb{R}^2)$?
:::
