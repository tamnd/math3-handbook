---
title: Related fields and pushforwards
---

A smooth map $F \colon M \to N$ carries tangent vectors forward by its differential. It does not always carry a vector field to a vector field: two points with the same image may give two different vectors there, and points outside the image get none. So we ask when a field on $N$ matches a field on $M$.

::: definition def:vff-related (Related fields)
Let $F \colon M \to N$ be smooth, and let $X$ and $Y$ be smooth vector fields on $M$ and $N$. Then $X$ and $Y$ are **related** by $F$, or $F$-related, when
$$ dF_p(X_p) = Y_{F(p)} \qquad \text{for all } p \in M . $$ {#eq:vff-related}
:::

::: lean def:vff-related
:::

::: example ex:vff-related-circle (The line and the circle)
Let $F \colon \mathbb{R} \to S^1$, $F(t) = (\cos t, \sin t)$. The differential sends $d/dt$ at $t$ to the velocity of $F$ at $t$, which is $\partial_\theta$ at $F(t)$. So $d/dt$ and the rotation field $\partial_\theta$ of @ex:vff-circle are $F$-related. The field $t \, d/dt$ is related to no field of $S^1$, since the points $0$ and $2\pi$ have the same image but $d F(t\, d/dt)$ is $0$ at the first and $2\pi \, \partial_\theta$ at the second.
:::

The inclusion $\iota \colon S^2 \to \mathbb{R}^3$ gives a second example. By @prop:vff-restriction, the field $Z = (-y, x, 0)$ of $\mathbb{R}^3$ restricts to a field on $S^2$, and with $d\iota$ as the identification of @prop:sie-tangent-subspace, the two are $\iota$-related.

::: lemma lem:vff-related-functions (Related fields on functions) {lean="none: this library has not stated it yet"}
$X$ and $Y$ are $F$-related exactly when $X(f \circ F) = (Yf) \circ F$ for each $f \in C^\infty(N)$.
:::

::: proof
At $p$, the left side is $X_p(f \circ F) = dF_p(X_p) f$ by @def:tgt-differential, and the right side is $Y_{F(p)} f$. Two tangent vectors at $F(p)$ agree when they agree on all smooth functions.
:::

## Pushforwards

If $F$ is a diffeomorphism, each point of $N$ is the image of exactly one point of $M$, and each field on $M$ has a partner on $N$.

::: definition def:vff-pushforward (Pushforward)
Let $F \colon M \to N$ be a diffeomorphism and $X$ a smooth vector field on $M$. The **pushforward of a vector field** $X$ by $F$ is the field $F_*X$ on $N$ with
$$ (F_*X)_q = dF_{F^{-1}(q)}\big( X_{F^{-1}(q)} \big) . $$ {#eq:vff-pushforward}
:::

::: lean def:vff-pushforward
:::

As a map $N \to TN$, $F_*X = dF \circ X \circ F^{-1}$, a composite of smooth maps by @prop:tgt-global-differential. So $F_*X$ is smooth. It is the only field on $N$ that is $F$-related to $X$. On functions, @lem:vff-related-functions gives $(F_*X)f = \big( X(f \circ F) \big) \circ F^{-1}$. In charts, the components of $F_*X$ at $F(p)$ are the Jacobian matrix of the local representative of $F$ applied to the components of $X$ at $p$.

## Related fields have related flows

::: proposition prop:vff-related-flows (Related flows) {lean="none: the statement uses the maximal flow of a vector field, which this library has not defined yet"}
Let $F \colon M \to N$ be smooth, and let $X$ on $M$ and $Y$ on $N$ be $F$-related, with the flows $\theta$ and $\psi$.

1. If $\gamma$ is an integral curve of $X$, then $F \circ \gamma$ is an integral curve of $Y$.
2. For each $t$, $F(M_t) \subseteq N_t$ and $\psi_t \circ F = F \circ \theta_t$ on $M_t$.
3. If $F$ is a diffeomorphism, the flow of $F_*X$ is $\psi_t = F \circ \theta_t \circ F^{-1}$.
:::

::: proof
1. By @thm:tgt-chain-rule and @eq:vff-related, $(F \circ \gamma)'(t) = dF\big( \gamma'(t) \big) = dF\big( X_{\gamma(t)} \big) = Y_{F(\gamma(t))}$.
2. Let $p \in M$. By item 1, $F \circ \gamma_p$ is an integral curve of $Y$ on $J_p$ that starts at $F(p)$. By @thm:vff-integral-curves, $J_p \subseteq J_{F(p)}$ and $F(\gamma_p(t)) = \gamma_{F(p)}(t)$ for $t \in J_p$.
3. Apply item 2 to $F$, with $X$ and $F_*X$. Then apply it to $F^{-1}$, with $F_*X$ and $X$, which are $F^{-1}$-related. The two inclusions give $F(M_t) = N_t$.
:::

## The rotation field in a chart

The stereographic chart $\varphi_N(x, y, z) = (x, y)/(1 - z)$ of @eq:smf-stereographic is a diffeomorphism of $S^2 \setminus \{N\}$ onto $\mathbb{R}^2$. It does not change $z$, and it commutes with the rotations about the $z$-axis:
$$ \varphi_N(R_t \, p) = \frac{1}{1 - z} \begin{pmatrix} x\cos t - y\sin t \\ x\sin t + y\cos t \end{pmatrix} = \rho_t \, \varphi_N(p) , $$
where $\rho_t$ is the rotation of the plane by $t$. By @prop:vff-related-flows, the field $(\varphi_N)_*Z$ has the flow $\rho_t$, so it is the rotation field of the plane:
$$ (\varphi_N)_* Z = -u^2 \, \frac{\partial}{\partial u^1} + u^1 \, \frac{\partial}{\partial u^2} . $$ {#eq:vff-stereographic-rotation}
A direct computation agrees: the differential of $\varphi_N$ sends $(-y, x, 0)$ to $(-y, x)/(1 - z) = (-u^2, u^1)$, since the derivative along this vector does not change $z$. @fig:vff-stereographic-rotation shows four circles of latitude and their images, circles about the origin. The circles of the southern half go inside the unit circle and those of the northern half outside it. The zero of $Z$ at the south pole is the zero of the plane field at the origin.

::: figure fig:vff-stereographic-rotation {fig=g4-vff-stereographic-rotation width=1.0}
(a) The rotation field $Z$ on $S^2$ along four circles of latitude, at the latitudes $-50°$, $-20°$, $10°$ and $35°$. (b) Their images under the chart $\varphi_N$: circles about the origin with the field $(-u^2, u^1)$, in the same colours. The circle at the latitude $v$ has the radius $\cos v/(1 - \sin v)$.
:::

The same computation works for each rotation that fixes the axis through $N$, and it fails for the other rotations. For the rotation field about the $x$-axis, the pushforward by $\varphi_N$ is a field of the plane with zeros at $(\pm 1, 0)$, the images of the fixed points $(\pm 1, 0, 0)$. Its curves are circles around these zeros, together with one line, as @exr:vff-stereographic-x asks you to show.

::: check chk:vff-related
1. Let $F(x) = 2x$ on $\mathbb{R}$. Find $F_*(d/dx)$ and $F_*(x \, d/dx)$.
2. Let $F \colon \mathbb{R}^2 \to \mathbb{R}$, $F(x, y) = x$. Is $\partial/\partial x + y \, \partial/\partial y$ $F$-related to $d/dx$?
3. What is the image of the equator of $S^2$ under $\varphi_N$?
:::
