---
title: Pullback
---

The substitution rule of one variable reads $\int_{\varphi(a)}^{\varphi(b)} f(y) \, dy = \int_a^b f(\varphi(x)) \, \varphi'(x) \, dx$. We replace $y$ by $\varphi(x)$ and $dy$ by $\varphi'(x) \, dx$. The pullback does the same for forms in several variables.

## The definition

Let $U \subseteq \mathbb{R}^m$ and $V \subseteq \mathbb{R}^n$ be open, with the coordinates $x_1, \dots, x_m$ on $U$ and $y_1, \dots, y_n$ on $V$. Let $\boldsymbol{\varphi} = (\varphi_1, \dots, \varphi_n) \colon U \to V$ be smooth.

::: definition def:pullback-form (Pullback of a form)
The **pullback** of a $k$-form $\omega = \sum_I a_I \, dy_I$ on $V$ by $\boldsymbol{\varphi}$ is the $k$-form on $U$
$$ \boldsymbol{\varphi}^{*} \omega = \sum_I (a_I \circ \boldsymbol{\varphi}) \; d\varphi_{i_1} \wedge \dots \wedge d\varphi_{i_k} , \qquad d\varphi_i = \sum_{j=1}^{m} \frac{\partial \varphi_i}{\partial x_j} \, dx_j . $$ {#eq:df-pullback}
For a function $f$ on $V$, $\boldsymbol{\varphi}^{*} f = f \circ \boldsymbol{\varphi}$.
:::

::: lean def:pullback-form
:::

So we substitute $\mathbf{y} = \boldsymbol{\varphi}(\mathbf{x})$ in the coefficients and replace $dy_i$ by $d\varphi_i$. The value of $d\varphi_i$ on a vector $\mathbf{v}$ is the $i$-th coordinate of $D\boldsymbol{\varphi}(\mathbf{x}) \, \mathbf{v}$. With part 3 of @prop:df-wedge-rules this gives the meaning of the pullback:
$$ (\boldsymbol{\varphi}^{*} \omega)(\mathbf{x})(\mathbf{v}_1, \dots, \mathbf{v}_k) = \omega(\boldsymbol{\varphi}(\mathbf{x}))\big( D\boldsymbol{\varphi}(\mathbf{x}) \, \mathbf{v}_1, \dots, D\boldsymbol{\varphi}(\mathbf{x}) \, \mathbf{v}_k \big) . $$ {#eq:df-pullback-value}
To measure vectors at $\mathbf{x}$, the pullback pushes them forward by the derivative and measures the images with $\omega$ (@fig:df-pullback). From @eq:df-pullback, $\boldsymbol{\varphi}^{*}(\alpha \wedge \beta) = \boldsymbol{\varphi}^{*} \alpha \wedge \boldsymbol{\varphi}^{*} \beta$. From @eq:df-pullback-value and the chain rule $D(\boldsymbol{\psi} \circ \boldsymbol{\varphi}) = D\boldsymbol{\psi} \, D\boldsymbol{\varphi}$ (@thm:chain-rule-rn), $(\boldsymbol{\psi} \circ \boldsymbol{\varphi})^{*} \omega = \boldsymbol{\varphi}^{*}(\boldsymbol{\psi}^{*} \omega)$.

::: figure fig:df-pullback {fig=n2-pullback width=0.95}
The polar map $\mathbf{P}(r, \theta) = (r \cos\theta, r \sin\theta)$. (a) The domain, with the vectors $\mathbf{e}_1$, $\mathbf{e}_2$ at the point $(r, \theta) = (1.5, 0.6)$ and a small cell of the grid. (b) The image: the cell becomes a piece of a ring, and $D\mathbf{P}$ takes $\mathbf{e}_1$ and $\mathbf{e}_2$ to $(\cos\theta, \sin\theta)$ and $r(-\sin\theta, \cos\theta)$. Their parallelogram has the area $r = 1.5$, so $\mathbf{P}^{*}(dx \wedge dy) = r \, dr \wedge d\theta$.
:::

::: example ex:df-polar-pullback (Polar coordinates)
For the polar map $\mathbf{P}$ of @def:polar-map, with $x = r \cos\theta$ and $y = r \sin\theta$,
$$ \mathbf{P}^{*} dx = \cos\theta \, dr - r \sin\theta \, d\theta , \qquad \mathbf{P}^{*} dy = \sin\theta \, dr + r \cos\theta \, d\theta . $$
Their wedge product is $r \cos^2\theta \, dr \wedge d\theta - r \sin^2\theta \, d\theta \wedge dr = r \, dr \wedge d\theta$. The factor $r$ is the factor of the polar integral (@thm:polar-integral).
:::

## Pullback and d

::: theorem thm:pullback-commutes-d (Pullback commutes with d)
Let $\boldsymbol{\varphi} \colon U \to V$ be of class $C^2$, and let $\omega$ be a $k$-form of class $C^1$ on $V$. Then $\boldsymbol{\varphi}^{*}(d\omega) = d(\boldsymbol{\varphi}^{*} \omega)$.
:::

::: proof
For a function $f$ on $V$, the chain rule gives
$$ \boldsymbol{\varphi}^{*}(df) = \sum_{i=1}^{n} \Big( \frac{\partial f}{\partial y_i} \circ \boldsymbol{\varphi} \Big) \sum_{j=1}^{m} \frac{\partial \varphi_i}{\partial x_j} \, dx_j = \sum_{j=1}^{m} \frac{\partial (f \circ \boldsymbol{\varphi})}{\partial x_j} \, dx_j = d(f \circ \boldsymbol{\varphi}) . $$
Now let $\omega = a \, dy_I$. Then $\boldsymbol{\varphi}^{*} \omega = (a \circ \boldsymbol{\varphi}) \, d\varphi_{i_1} \wedge \dots \wedge d\varphi_{i_k}$. Each $d\varphi_i$ is exact, so $d(d\varphi_i) = 0$ by @thm:d-squared-zero, and the product rule @eq:df-d-product gives $d(d\varphi_{i_1} \wedge \dots \wedge d\varphi_{i_k}) = 0$. By the product rule again, and by the case of functions,
$$ d(\boldsymbol{\varphi}^{*} \omega) = d(a \circ \boldsymbol{\varphi}) \wedge d\varphi_{i_1} \wedge \dots \wedge d\varphi_{i_k} = \boldsymbol{\varphi}^{*}(da) \wedge \boldsymbol{\varphi}^{*}(dy_I) = \boldsymbol{\varphi}^{*}(da \wedge dy_I) = \boldsymbol{\varphi}^{*}(d\omega) . $$
:::

::: lean thm:pullback-commutes-d
:::

## Change of variables

Let $m = n$. A form of degree $n$ on $V$ is $g \, dy_1 \wedge \dots \wedge dy_n$. Part 3 of @prop:df-wedge-rules on the vectors $\mathbf{e}_1, \dots, \mathbf{e}_n$ gives $d\varphi_1 \wedge \dots \wedge d\varphi_n = \det D\boldsymbol{\varphi} \; dx_1 \wedge \dots \wedge dx_n$, and so
$$ \boldsymbol{\varphi}^{*}\big( g \, dy_1 \wedge \dots \wedge dy_n \big) = (g \circ \boldsymbol{\varphi}) \, \det D\boldsymbol{\varphi} \; dx_1 \wedge \dots \wedge dx_n . $$ {#eq:df-pullback-det}
For a compact Jordan measurable set $D$, define the integral of a form of degree $n$ by
$$ \int_D g \, dx_1 \wedge \dots \wedge dx_n = \int_D g , $$ {#eq:df-integral-top}
the integral of Chapter 10. The order $x_1, \dots, x_n$ of the factors matters: $\int_D g \, dx_2 \wedge dx_1 \wedge \dots = -\int_D g$. Now let $\boldsymbol{\varphi}$ be a diffeomorphism with $\det D\boldsymbol{\varphi} > 0$ on $U$. Then @thm:change-of-variables, with @eq:df-pullback-det, says
$$ \int_{\boldsymbol{\varphi}(D)} \omega = \int_D \boldsymbol{\varphi}^{*} \omega $$ {#eq:df-cov-forms}
for each continuous form $\omega$ of degree $n$. If $\det D\boldsymbol{\varphi} < 0$ on $U$, the right side gets a minus sign. The absolute value of @eq:cov-formula is replaced by the sign of the determinant, which tells if $\boldsymbol{\varphi}$ keeps or reverses the orientation.

In dimension 1 the formula @eq:df-cov-forms is the substitution rule. A curve $\boldsymbol{\gamma} \colon [a, b] \to U$ pulls a 1-form back to $\boldsymbol{\gamma}^{*} \omega = \omega(\boldsymbol{\gamma}(t))(\boldsymbol{\gamma}'(t)) \, dt$, so @eq:df-line-integral says $\int_{\boldsymbol{\gamma}} \omega = \int_{[a, b]} \boldsymbol{\gamma}^{*} \omega$. The rule $(\boldsymbol{\gamma} \circ \varphi)^{*} = \varphi^{*} \boldsymbol{\gamma}^{*}$ with the substitution rule gives the invariance of line integrals under a change of parameter (@thm:line-integral-reparametrization).

::: check chk:df-pullback
1. Let $\boldsymbol{\varphi}(u, v) = (u^2, uv)$. Compute $\boldsymbol{\varphi}^{*}(x \, dy)$.
2. Let $\boldsymbol{\varphi}(u, v) = (u + v, u - v)$. Compute $\boldsymbol{\varphi}^{*}(dx \wedge dy)$. Does $\boldsymbol{\varphi}$ keep the orientation?
:::
