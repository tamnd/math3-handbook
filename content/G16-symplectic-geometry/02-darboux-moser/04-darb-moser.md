---
title: Moser's method
---

Let $\omega_0$ and $\omega_1$ be two symplectic forms on one manifold. We look for a diffeomorphism $\psi$ with $\psi^*\omega_1 = \omega_0$. This is a hard equation for one map. The idea of Moser is to join the two forms by a path $\omega_t$, and to ask for a path of maps $\varphi_t$ with $\varphi_t^*\omega_t = \omega_0$ for all $t$. The derivative in $t$ turns this into a linear equation for a vector field. In this section $\omega_0$ is the form at the time $0$ on any manifold. On $\mathbb{R}^{2n}$ it will be the standard form.

## Fields that depend on time

Let $J$ be an open interval that contains $[0, 1]$, and let $X_t$, $t \in J$, be a family of vector fields on $M$ that is smooth in $(t, x)$. We want maps with
$$ \frac{d}{dt} \varphi_t(x) = X_t(\varphi_t(x)) , \quad \varphi_0(x) = x . $$ {#eq:darb-flow}
The field $\partial_t + X_t$ on $J \times M$ does not depend on time, and its flow takes $(0, x)$ to $(t, \varphi_t(x))$. So @thm:vff-fundamental-flows gives four facts.

1. The set of the $(t, x)$ for which $\varphi_t(x)$ is defined is open in $J \times M$, and $\varphi$ is smooth on it.
2. If $\varphi_t$ is defined on an open set $U$ for all $t \in [0, 1]$, then each $\varphi_t$ is a diffeomorphism from $U$ onto an open set. The inverse is the flow from the time $t$ back to the time $0$.
3. If $M$ is compact, then $\varphi_t$ is defined on $M$ for all $t \in J$. Otherwise a maximal curve would end at a time $b \in J$, and it would stay in a compact set $[0, b] \times M$ or $[b, 0] \times M$. This contradicts @prop:vff-escape. So the maps $\varphi_t$, $0 \le t \le 1$, are an isotopy of $M$.
4. If $K$ is compact and $X_t = 0$ on $K$ for all $t \in J$, then $\varphi_t$ is defined on a neighborhood of $K$ for all $t \in [0, 1]$. Indeed the curves that start on $K$ are constant. So the open set of fact 1 contains the compact set $[0, 1] \times K$, and then it contains $[0, 1] \times U$ for an open set $U \supseteq K$.

::: lemma lem:darb-time-derivative (Pulling back along a flow) {lean="none: Mathlib has no Lie derivative of differential forms on manifolds"}
Let $U \subseteq M$ be open, and let $\varphi_t \colon U \to M$ be smooth in $(t, x)$ with $\frac{d}{dt}\varphi_t = X_t \circ \varphi_t$. Let $\omega_t$ be a family of $k$-forms on $M$ that is smooth in $(t, x)$, and let $\omega_t'$ be its derivative in $t$. Then
$$ \frac{d}{dt} \varphi_t^*\omega_t = \varphi_t^*\bigl( \omega_t' + L_{X_t}\omega_t \bigr) . $$ {#eq:darb-time-derivative}
:::

::: proof
By the chain rule for a function of two times, the derivative of $\varphi_t^*\omega_t$ is $\varphi_t^*\omega_t'$ plus the derivative of $\varphi_s^*\omega_t$ in $s$ at $s = t$. So we may take a form $\omega$ that does not depend on $t$. We compare two operators on forms:
$$ P(\omega) = \frac{d}{dt} \varphi_t^*\omega , \quad R(\omega) = \varphi_t^*(L_{X_t}\omega) . $$
For a function $f$ both give $df(X_t)$ at the point $\varphi_t(x)$. Both commute with $d$: for $P$ because partial derivatives commute, for $R$ by @thm:dfm-cartan. Both satisfy the same product rule $P(\omega \wedge \eta) = P(\omega) \wedge \varphi_t^*\eta + \varphi_t^*\omega \wedge P(\eta)$. Here the wedge product is bilinear and pullbacks respect it, so the proof of @prop:tlie-product-rule applies. Near the point $\varphi_t(x)$ each form is a sum of products $f\,dg_1 \wedge \dots \wedge dg_k$ in a chart. So $P = R$.
:::

If the field does not depend on $t$, this is @lem:tlie-flow-derivative for forms.

## The equation

::: lemma lem:darb-moser-equation (Moser's equation) {lean="none: Mathlib has no Lie derivative of differential forms on manifolds"}
Let $\omega_t$ be a smooth family of closed $k$-forms on $M$ with $\omega_t' = d\sigma_t$ for a smooth family $\sigma_t$ of $(k-1)$-forms. Let $X_t$ be a smooth family of fields with
$$ i_{X_t}\omega_t = -\sigma_t . $$ {#eq:darb-moser}
Let $U \subseteq M$ be an open set on which the flow $\varphi_t$ of $X_t$ is defined for $0 \le t \le 1$. Then $\varphi_t^*\omega_t = \omega_0$ on $U$ for all these $t$. If all $\omega_t$ are symplectic, or if all $\omega_t$ are volume forms, then exactly one family $X_t$ solves @eq:darb-moser.
:::

::: proof
By Cartan's formula and $d\omega_t = 0$, we have $L_{X_t}\omega_t = d(i_{X_t}\omega_t) = -d\sigma_t = -\omega_t'$. So the derivative in @eq:darb-time-derivative is $0$, and at $t = 0$ the form is $\omega_0$. For the last sentence, the linear map $v \mapsto i_v\omega_t$ goes from $T_xM$ to the $(k-1)$-forms at $x$. For a symplectic form it is an isomorphism. For a volume form it is one to one, and both spaces have the dimension of $M$. In a chart the inverse matrix is smooth in $(t, x)$.
:::

This is **Moser's method**: choose a path of forms, find a primitive $\sigma_t$ of its derivative, solve a linear equation at each point, and take the flow. Two steps are global: the primitive, and the existence of the flow up to the time $1$.

::: example ex:darb-torus (A path on the torus)
On $T^2 = \mathbb{R}^2/\mathbb{Z}^2$ let
$$ \omega_t = f_t\,dx \wedge dy , \quad f_t(x) = 1 + \tfrac12 t\cos 2\pi x , \quad 0 \le t \le 1 . $$
Each $\omega_t$ has the area $1$, and $f_t \ge \frac12$. The derivative is $\frac12\cos 2\pi x\,dx \wedge dy = d\sigma$ with $\sigma = \frac{1}{4\pi}\sin 2\pi x\,dy$. For $X = X^1\partial_x + X^2\partial_y$ we have $i_X\omega_t = f_t(X^1dy - X^2dx)$. So @eq:darb-moser gives
$$ X_t = -\frac{\sin 2\pi x}{4\pi f_t(x)}\,\partial_x . $$
Here the flow can be found by hand. Let $\xi_t(x) = x + \frac{t}{4\pi}\sin 2\pi x$. Then $\xi_t' = f_t$, so the map $g_t(x, y) = (\xi_t(x), y)$ satisfies $g_t^*(dx \wedge dy) = \omega_t$. Along a solution of $x' = X_t^1(x)$ the value of $\xi_t(x)$ is constant, because its derivative in $t$ is $\frac{1}{4\pi}\sin 2\pi x + f_t(x)\,x' = 0$. So $\xi_t(\varphi_t(x)) = x$ in the first coordinate, and $\varphi_t = g_t^{-1}$.

The map $\psi = \varphi_1$ with $\psi^*\omega_1 = \omega_0$ is thus the inverse of an explicit map. To find $\psi(X, y) = (x, y)$ one must solve $x + \frac{1}{4\pi}\sin 2\pi x = X$. With $E = 2\pi x + \pi$ and $\ell = 2\pi X + \pi$ this is $E - \frac12\sin E = \ell$, the equation of Kepler for the eccentricity $\frac12$. For $X = \frac14$ the solution is $x = 0.17835$.
:::

In @fig:darb-moser-flow the field points toward the line $x = 0$, where area has to be collected.

::: figure fig:darb-moser-flow {fig=g16-darb-moser-flow width=0.95}
The torus of @ex:darb-torus as a square with $x$ to the right. The first and the fourth strip are shaded. (a) The field $X_1$ and the standard grid at the time $0$. Its eight strips have equal width. In the first and the last strip the field is short, and its arrows are left out. (b) The image of the grid under $\psi$ at the time $1$. Each strip has the area $\frac18$ for $\omega_1$. The strips are thin near $x = 0$, where the density $f_1$ is $\frac32$, and wide near $x = \frac12$, where it is $\frac12$.
:::

## Stability on a closed manifold

::: theorem thm:darb-moser-stability (Moser's stability theorem) {lean="none: Mathlib has no symplectic manifolds and no de Rham cohomology"}
Let $M$ be a closed manifold, and let $\omega_t$, $0 \le t \le 1$, be a family of symplectic forms on $M$ that is smooth in $(t, x)$. Suppose that the class $[\omega_t] \in H^2(M)$ does not depend on $t$. Then there is an isotopy $\psi_t$ of $M$ with $\psi_1^*\omega_1 = \omega_0$.
:::

We would like to use the lemma at once. The hypothesis says that each $\omega_t'$ has a primitive, but not that the primitives can be chosen smoothly in $t$. The plan avoids this choice.

1. If a closed form is near to $\omega_s$, then the segment from $\omega_s$ to it consists of symplectic forms.
2. Compactness gives one size of "near" for all $s$, so finitely many segments lead from $\omega_0$ to $\omega_1$.
3. On a segment the derivative is constant in $t$, so one primitive is enough, and the lemma applies.
4. The maps of the segments are composed, and their isotopies are joined.

::: proof
*Steps 1 and 2.* Choose a Riemannian metric on $M$ (@thm:tlie-metric-exists). For a $2$-form $\eta$ let $\|\eta\|$ be the maximum of $|i_v\eta|$ over all unit vectors $v$ of $M$. The number $|i_v\omega_s|$ is positive and continuous on the compact set of all $s \in [0, 1]$ and all unit vectors. Let $c > 0$ be its minimum. If $\|\eta\| < c$, then $|i_v(\omega_s + \eta)| \ge c - \|\eta\| > 0$ for all $s$ and all unit vectors $v$, so $\omega_s + \eta$ is nondegenerate. The family is uniformly continuous in $t$, so there is an $N$ with $\|\omega_s - \omega_{s'}\| < c$ for $|s - s'| \le \frac1N$.

*Step 3.* Let $t_j = j/N$. Since the classes agree, there are $1$-forms $\beta_j$ with $\omega_{t_{j+1}} - \omega_{t_j} = d\beta_j$ for $j = 0, \dots, N - 1$. The path $\omega_{t_j} + t\,d\beta_j$ consists of symplectic forms for $t$ in an open interval that contains $[0, 1]$, by the strict inequality. By @lem:darb-moser-equation with $\sigma_t = \beta_j$, and by fact 3 on flows, there is an isotopy $\varphi^j_t$ of $M$ with $(\varphi^j_1)^*\omega_{t_{j+1}} = \omega_{t_j}$.

*Step 4.* Let $\psi_1 = \varphi^{N-1}_1 \circ \dots \circ \varphi^0_1$. Then $\psi_1^*\omega_1 = (\varphi^0_1)^* \cdots (\varphi^{N-1}_1)^*\omega_1 = \omega_0$. For the isotopy let $h$ be the smooth step of @lem:pou-step. For $t_j \le t \le t_{j+1}$ put
$$ \psi_t = \varphi^j_{h(Nt - j)} \circ \varphi^{j-1}_1 \circ \dots \circ \varphi^0_1 . $$
Since $h$ is constant on $(-\infty, 0]$ and on $[1, \infty)$, all derivatives in $t$ vanish from both sides at each $t_j$. So $\psi_t$ is smooth in $(t, x)$ on $[0, 1] \times M$.
:::

As @fig:darb-segments shows, the proof leaves the path $\omega_t$. So the isotopy satisfies $\psi_t^*\omega_t = \omega_0$ at the times $t = t_j$, and not at the times in between. There is also a version with this equation at all times. It needs primitives that depend smoothly on $t$, and the theory of harmonic forms gives them (stated here, see [@mcduffsalamon2017, Chapter 3]).

::: figure fig:darb-segments {fig=g16-darb-segments width=0.85}
The closed forms of one class, drawn as a plane. The shaded set consists of the symplectic forms. The curve is the path $\omega_t$. The discs around its points stay in the shaded set, and the chain of segments from $\omega_{t_j}$ to $\omega_{t_{j+1}}$ stays in the discs.
:::

The hypothesis on the class is necessary. If $\psi_t$ is an isotopy, then $\psi_1$ and the identity are homotopic, so $[\psi_1^*\omega_1] = [\omega_1]$ by @thm:drc-homotopy-invariance. Hence $\psi_1^*\omega_1 = \omega_0$ gives $[\omega_1] = [\omega_0]$. Compactness is necessary too, because without it a flow can leave the manifold before the time $1$. @exr:darb-infinite-area gives two forms on $\mathbb{R}^2$ with the same class $0$ that are joined by a path and are not related by any diffeomorphism.

::: check chk:darb-moser
1. Solve @eq:darb-moser for $\omega_t = (1 + t)\,dx \wedge dy$ on $\mathbb{R}^2$ with $\sigma = \frac12(x\,dy - y\,dx)$, and find $\varphi_1$.
2. On $T^2$ the family $(1 + t)\,dx \wedge dy$ has no isotopy as in @thm:darb-moser-stability. Which hypothesis fails?
3. In @ex:darb-torus, $\psi$ moves no point of the lines $x = 0$ and $x = \frac12$. Why?
:::
