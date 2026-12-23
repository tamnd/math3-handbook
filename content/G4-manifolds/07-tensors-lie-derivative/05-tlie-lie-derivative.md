---
title: The Lie derivative
---

A vector field $X$ moves the points of $M$ along its flow $\theta$, and with them it moves every object on $M$: functions, vector fields and tensor fields. The Lie derivative is the rate of change of the object under this motion. To compare the object at $\theta_t(p)$ with the object at $p$, we carry it back to $p$ by the flow.

## Pulling back by a flow

Let $X$ be a smooth vector field on $M$ with the flow $\theta \colon \mathcal{D} \to M$ (@def:vff-flow). The flow domain $\mathcal{D}$ is open and contains $\{0\} \times M$, so for each $p$ there are an open set $V \ni p$ and an $\varepsilon > 0$ with $(-\varepsilon, \varepsilon) \times V \subseteq \mathcal{D}$. For $\lvert t \rvert < \varepsilon$, $\theta_t$ is a diffeomorphism of an open set that contains $V$ onto its image, by @thm:vff-fundamental-flows. So the following pullbacks at the points of $V$ are defined.

- For a function $f$: $(\theta_t^* f)(p) = f(\theta_t(p))$.
- For a vector field $Y$: $(\theta_t^* Y)_p = d(\theta_{-t})_{\theta_t(p)}\big( Y_{\theta_t(p)} \big)$, the vector at $\theta_t(p)$ carried back to $p$.
- For a covariant $k$-tensor field $A$: $(\theta_t^* A)_p(v_1, \dots, v_k) = A_{\theta_t(p)}\big( d(\theta_t)_p v_1, \dots, d(\theta_t)_p v_k \big)$, as in @eq:tlie-pullback-tensor.

In each case $(\theta_t^* \cdot)_p$ lies in one vector space for all $t$: $\mathbb{R}$, $T_pM$ or $T^k(T_p^*M)$. So we can take its derivative in $t$.

::: definition def:tlie-lie-derivative (Lie derivative) {lean="none: Mathlib has the Lie bracket of vector fields, but not the Lie derivative of tensor fields"}
Let $X$ be a smooth vector field on $M$ with the flow $\theta$. The **Lie derivative** along $X$ of a smooth function $f$, a smooth vector field $Y$ or a smooth covariant tensor field $A$ is
$$ (\mathcal{L}_X f)(p) = \frac{d}{dt}\Big|_{t = 0} f(\theta_t(p)) , \qquad (\mathcal{L}_X Y)_p = \frac{d}{dt}\Big|_{t = 0} (\theta_t^* Y)_p , \qquad (\mathcal{L}_X A)_p = \frac{d}{dt}\Big|_{t = 0} (\theta_t^* A)_p . $$ {#eq:tlie-lie-derivative}
:::

The derivatives exist, and the results are smooth. In a chart about $p$, the components of $(\theta_t^* A)_{\mathbf{x}}$ are
$$ (\theta_t^* A)_{i_1 \dots i_k}(\mathbf{x}) = \sum_{j_1, \dots, j_k} A_{j_1 \dots j_k}(\theta_t(\mathbf{x})) \, \frac{\partial \theta_t^{j_1}}{\partial x^{i_1}}(\mathbf{x}) \cdots \frac{\partial \theta_t^{j_k}}{\partial x^{i_k}}(\mathbf{x}) , $$
by @prop:tlie-change-of-components applied to $\theta_t$. The flow is smooth in $(t, \mathbf{x})$, so these components are smooth in $(t, \mathbf{x})$. Their derivatives in $t$ at $t = 0$ are smooth in $\mathbf{x}$. The same holds for the components $D\theta_{-t}(\theta_t(\mathbf{x})) \, Y(\theta_t(\mathbf{x}))$ of $\theta_t^* Y$. So $\mathcal{L}_X A$ is a smooth tensor field of the same order as $A$, and $\mathcal{L}_X Y$ is a smooth vector field.

For a function, $t \mapsto \theta_t(p)$ is the integral curve through $p$, whose velocity at $0$ is $X_p$. So $(\mathcal{L}_X f)(p) = X_p f$, and
$$ \mathcal{L}_X f = Xf . $$ {#eq:tlie-lie-function}

## Vector fields

On a vector field, the Lie derivative is the bracket of Chapter 5. @prop:vff-lie-derivative proved this in coordinates. Here is a proof that tests the two sides on functions, without coordinates.

::: theorem thm:tlie-lie-bracket (The Lie derivative of a vector field) {lean="none: the statement uses the Lie derivative, which this library has not defined yet"}
For smooth vector fields $X$ and $Y$ on $M$, $\mathcal{L}_X Y = [X, Y]$.
:::

::: proof
Fix $p$ and a smooth function $f$ on $M$. Both sides at $p$ are vectors in $T_pM$, so it suffices to show that they agree on $f$. The vector $(\theta_t^* Y)_p$ acts on $f$ by
$$ (\theta_t^* Y)_p f = d(\theta_{-t})\big( Y_{\theta_t(p)} \big) f = Y_{\theta_t(p)}(f \circ \theta_{-t}) . $$
Applying a vector to $f$ is a linear map $T_pM \to \mathbb{R}$, so it commutes with the derivative in $t$, and $(\mathcal{L}_X Y)_p f$ is the derivative at $t = 0$ of this function of $t$. Put
$$ H(t, s) = Y_{\theta_t(p)}(f \circ \theta_{-s}) = \big( Y (f \circ \theta_{-s}) \big)(\theta_t(p)) $$
for $(t, s)$ near $(0, 0)$. The map $(s, q) \mapsto f(\theta_{-s}(q))$ is smooth, so in a chart $Y(f \circ \theta_{-s})(q) = \sum_i Y^i(q) \, \partial_i (f \circ \theta_{-s})(q)$ is smooth in $(s, q)$, and $H$ is smooth. By the chain rule, the derivative of $t \mapsto H(t, t)$ at $0$ is $\partial_t H(0, 0) + \partial_s H(0, 0)$. Now $H(t, 0) = (Yf)(\theta_t(p))$, so $\partial_t H(0, 0) = X_p(Yf)$ by @eq:tlie-lie-function. For the other term, the partial derivatives in $s$ and in the chart commute, and
$$ \partial_s H(0, s) \big|_{s = 0} = Y_p\Big( \frac{\partial}{\partial s}\Big|_{s = 0} f \circ \theta_{-s} \Big) = Y_p(-Xf) . $$
So $(\mathcal{L}_X Y)_p f = X_p(Yf) - Y_p(Xf) = [X, Y]_p f$.
:::

So $\mathcal{L}_X Y = -\mathcal{L}_Y X$, which is not clear from the definition. For $X = \partial/\partial x$ on $\mathbb{R}^n$, the flow is the translation, $\theta_t^* Y$ is the field $Y$ shifted by $t$, and $\mathcal{L}_X Y = \partial Y/\partial x$, as @exr:tlie-bracket-translation shows. @fig:tlie-lie-derivative shows a case where the flow turns the vectors.

::: figure fig:tlie-lie-derivative {fig=g4-tlie-lie-derivative width=1.0}
The Lie derivative of the constant field $Y = \partial_x$ along the rotation field $X = -y \, \partial_x + x \, \partial_y$ of the plane, at $p = (1, 0)$. (a) The flow line of $X$ through $p$, the vectors $Y$ at the points $\theta_t(p)$ for $t = 0$, $0.5$ and $1$, and the same vectors carried back to $p$ by $d\theta_{-t}$, the rotation by $-t$. (b) At $p$, the tips of the carried vectors $(\cos t, -\sin t)$ move on the unit circle. Their velocity at $t = 0$ is $(\mathcal{L}_X Y)_p = (0, -1) = [X, Y]_p$.
:::

## Tensor fields in coordinates

For a $2$-tensor field $A$ on an open set of $\mathbb{R}^n$, the Lie derivative has a formula in the components of $A$ and $X$. Write $A$ also for the matrix $(A_{ij})$. The flow satisfies $\theta_t(\mathbf{x}) = \mathbf{x} + tX(\mathbf{x}) + O(t^2)$. Its derivative satisfies $\partial_t D\theta_t(\mathbf{x}) = DX(\theta_t(\mathbf{x})) \, D\theta_t(\mathbf{x})$, so $D\theta_t(\mathbf{x}) = I + t \, DX(\mathbf{x}) + O(t^2)$. The matrix of $\theta_t^* A$ at $\mathbf{x}$ is $D\theta_t(\mathbf{x})^{\mathsf T} \, A(\theta_t(\mathbf{x})) \, D\theta_t(\mathbf{x})$, and its derivative at $t = 0$ is $DX^{\mathsf T} A + \sum_k X^k \, \partial_k A + A \, DX$. In components,
$$ (\mathcal{L}_X A)_{ij} = \sum_k \Big( X^k \, \frac{\partial A_{ij}}{\partial x^k} + A_{kj} \, \frac{\partial X^k}{\partial x^i} + A_{ik} \, \frac{\partial X^k}{\partial x^j} \Big) . $$ {#eq:tlie-lie-2-tensor}
The first term is the change of the components along $X$. The other two record how the flow stretches and turns the coordinate vectors. In a chart of a manifold the same formula holds, since the flow of the local representative of $X$ is the local representative of the flow.

::: example ex:tlie-round-rotation (The round metric along a rotation)
Let $Z = (-y, x, 0)$ be the rotation field of $S^2$ about the $z$-axis (@ex:vff-sphere-rotation). Its flow $\theta_t$ is the rotation by $t$, an isometry of the round metric $g$ by @ex:tlie-sphere-isometries. So $\theta_t^* g = g$ for all $t$, and $\mathcal{L}_Z g = 0$.

The formula gives the same result. In the stereographic chart, $Z$ is the field $-v \, \partial_u + u \, \partial_v$ (@eq:vff-stereographic-rotation), and $g = \lambda \, (du^2 + dv^2)$ with $\lambda = 4/(1 + u^2 + v^2)^2$. The function $\lambda$ depends only on $u^2 + v^2$, so $Z\lambda = -v\lambda_u + u\lambda_v = 0$. The matrix $DZ$ has the rows $(0, -1)$ and $(1, 0)$, so $DZ^{\mathsf T} + DZ = 0$. By @eq:tlie-lie-2-tensor, $\mathcal{L}_Z g = (Z\lambda) I + \lambda (DZ^{\mathsf T} + DZ) = 0$.
:::

The scaling field $S = u \, \partial_u + v \, \partial_v$ in the same chart has $DS = I$ and $S\lambda = -16(u^2 + v^2)/D^3$, with $D = 1 + u^2 + v^2$. So $\mathcal{L}_S g = 8(1 - u^2 - v^2) D^{-3} (du^2 + dv^2)$, which is not $0$. Its flow pushes the points of $S^2$ away from the south pole, and it changes lengths.

::: check chk:tlie-lie-derivative
1. Let $X = x \, \partial_x$ on $\mathbb{R}$, with the flow $\theta_t(x) = e^t x$. Compute $\mathcal{L}_X f$ for $f(x) = x^2$ from the flow, and compare with $Xf$.
2. Let $X = x \, \partial_y$ on $\mathbb{R}^2$, with the flow $\theta_t(x, y) = (x, y + tx)$. Compute $\theta_t^* dx$ and $\theta_t^* dy$, and then $\mathcal{L}_X dx$ and $\mathcal{L}_X dy$.
3. Let $S = x \, \partial_x + y \, \partial_y$ on $\mathbb{R}^2$. Find $\theta_t^* (dx^2 + dy^2)$ and $\mathcal{L}_S (dx^2 + dy^2)$.
:::
