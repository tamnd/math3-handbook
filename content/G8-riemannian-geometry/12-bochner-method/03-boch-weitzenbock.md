---
title: "Weitzenböck's formula"
---

A form with $\Delta_H\omega = 0$ is closed and coclosed. We want more: that it is parallel. For this we compare $\Delta_H$ with an operator whose null space consists of parallel forms.

## The rough Laplacian

Let $T$ be a tensor field, for example a vector field or a form. Its second covariant derivative is
$$ \nabla^2_{X,Y} T = \nabla_X \nabla_Y T - \nabla_{\nabla_X Y} T . $$ {#eq:boch-second}
The value at $p$ depends only on $X_p$ and $Y_p$. In a frame that is parallel at $p$ we have $\nabla^2_{e_i,e_j}T = \nabla_{e_i}\nabla_{e_j}T$ at $p$. Since $\nabla_X Y - \nabla_Y X = [X, Y]$,
$$ \nabla^2_{X,Y} T - \nabla^2_{Y,X} T = R(X, Y) T . $$ {#eq:boch-commute}

::: definition def:boch-rough (Rough Laplacian)
The **rough Laplacian** is $\nabla^*\nabla T = -\sum_i \nabla^2_{e_i,e_i} T$, for any orthonormal frame.
:::

On functions $\nabla^*\nabla f = -\Delta f$. So all operators agree up to the sign (@fig:boch-signs).

::: figure fig:boch-signs {fig=g8-boch-signs width=0.8}
The function $f(\theta) = \cos\theta + \frac14 \cos 2\theta$ on the unit circle, with $\Delta f = f''$ and $\Delta_H f = \nabla^*\nabla f = -f''$. At the maximum $\theta = 0$ we have $\Delta f = -2$ and $\Delta_H f = 2$.
:::

::: proposition prop:boch-rough (The square of the length)
For each tensor field $T$, with $|\nabla T|^2 = \sum_i |\nabla_{e_i} T|^2$,
$$ \tfrac12 \Delta |T|^2 = |\nabla T|^2 - \langle \nabla^*\nabla T, T \rangle . $$ {#eq:boch-rough}
If $M$ is compact, then $(\nabla^*\nabla T, T) = \int_M |\nabla T|^2 \, dV_g$. So $\nabla^*\nabla T = 0$ exactly if $T$ is parallel.
:::

::: proof
In a frame that is parallel at $p$ we have $\frac12 \Delta|T|^2 = \sum_i e_i \langle \nabla_{e_i} T, T \rangle = \sum_i \langle \nabla_{e_i}\nabla_{e_i} T, T \rangle + \sum_i |\nabla_{e_i} T|^2$ at $p$. The integral of the left side of @eq:boch-rough is $0$ on a compact $M$.
:::

## The formula for 1-forms

For a $1$-form $\omega$ let $\operatorname{Ric}(\omega)$ be the $1$-form $Y \mapsto \operatorname{Ric}(\omega^\sharp, Y)$. In the same way, for a field $X$ let $\operatorname{Ric}(X)$ be the field with $\langle \operatorname{Ric}(X), Y \rangle = \operatorname{Ric}(X, Y)$.

::: theorem thm:boch-weitzenbock (Weitzenböck's formula)
For each $1$-form $\omega$
$$ \Delta_H \omega = \nabla^*\nabla \omega + \operatorname{Ric}(\omega) . $$ {#eq:boch-weitzenbock}
:::

This is the **Weitzenböck formula**.

::: proof
Take a frame that is parallel at $p$. We compute at $p$ and write $\nabla^2_{ij} = \nabla^2_{e_i,e_j}$. Since $\delta\omega = -\sum_i (\nabla_{e_i}\omega)(e_i)$,
$$ (d\delta\omega)(e_j) = -\sum_i (\nabla^2_{ji} \omega)(e_i) . $$
By @lem:boch-d $d\omega(X, Y) = (\nabla_X\omega)(Y) - (\nabla_Y\omega)(X)$. So
$$ (\delta d\omega)(e_j) = -\sum_i (\nabla_{e_i} d\omega)(e_i, e_j) = -\sum_i (\nabla^2_{ii}\omega)(e_j) + \sum_i (\nabla^2_{ij}\omega)(e_i) . $$
The first sum on the right is $(\nabla^*\nabla\omega)(e_j)$. By @eq:boch-commute the other terms add to $\sum_i (R(e_i, e_j)\omega)(e_i)$. By @eq:boch-nabla-form $(R(X, Y)\omega)(Z) = -\omega(R(X, Y)Z)$. With the symmetries of @prop:rcur-symmetries this gives
$$ -\sum_i \langle R(e_i, e_j) e_i, \omega^\sharp \rangle = \sum_i \langle R(e_i, e_j) \omega^\sharp, e_i \rangle = \operatorname{Ric}(e_j, \omega^\sharp) . $$ {#eq:boch-ricci-term}
:::

To test the sign, take $dz$ on $S^2$. By @ex:lcc-sphere-curvature and @ex:stk-cap $\operatorname{Hess} z = -z g$, since the restriction of a linear function to $S^2$ has the second derivative $-z$ along each great circle. So $\nabla_X dz = -z \langle X, \cdot \rangle$, and $\nabla^*\nabla dz = \sum_i e_i(z) \, e^i = dz$. With $\operatorname{Ric}(dz) = dz$ the sum is $2 \, dz$, as in @eq:boch-dz.

The two sides of @eq:boch-weitzenbock are of a different kind. The left side is $0$ for harmonic forms, which topology provides. On the right, $\nabla^*\nabla$ is never negative, and the last term is curvature.

## Bochner's formula

::: corollary cor:boch-formula (Bochner's formula)
For each $1$-form $\omega$
$$ \tfrac12 \Delta|\omega|^2 = |\nabla\omega|^2 - \langle \Delta_H\omega, \omega \rangle + \operatorname{Ric}(\omega^\sharp, \omega^\sharp) . $$ {#eq:boch-formula}
:::

This is the **Bochner formula**. It follows from @eq:boch-rough and @eq:boch-weitzenbock. In particular it holds for $\omega = df$.

::: corollary cor:boch-functions (The formula for functions)
For each function $f$, with $\nabla f = \operatorname{grad} f$,
$$ \tfrac12 \Delta|\nabla f|^2 = |\operatorname{Hess} f|^2 + \langle \nabla f, \nabla \Delta f \rangle + \operatorname{Ric}(\nabla f, \nabla f) . $$ {#eq:boch-functions}
:::

::: proof
Put $\omega = df$ in @eq:boch-formula. Then $\omega^\sharp = \nabla f$, $\nabla df = \operatorname{Hess} f$, and $\Delta_H \, df = d\Delta_H f = -d\Delta f$.
:::

In $\mathbb{R}^n$ there is no curvature, and @eq:boch-functions says $\frac12 \Delta |\nabla f|^2 = \sum_{i,j} (\partial_i\partial_j f)^2 + \sum_i \partial_i f \, \partial_i \Delta f$. This is the product rule and $\partial_i\partial_j = \partial_j\partial_i$. On $M$ the exchange of two derivatives costs the Ricci term. @exr:boch-normal does the computation in normal coordinates.

::: check chk:boch-weitzenbock
1. Check @eq:boch-functions for $f = \frac12 |x|^2$ in $\mathbb{R}^n$.
2. What does @eq:boch-weitzenbock say on a hyperbolic surface, $K = -1$?
3. A harmonic $1$-form $\omega$ has constant length on a manifold with $\operatorname{Ric} \ge 0$. Show that it is parallel.
:::
