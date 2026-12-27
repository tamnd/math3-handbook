---
title: Differentiable in quadratic mean
---

Which models are smooth enough for a normal limit of the likelihood ratio? One derivative of $\sqrt{p_\theta}$ at one point is enough, if we measure the error in $L^2$.

## The definition

Let $\{P_\theta : \theta \in \Theta\}$, $\Theta \subseteq \mathbb{R}^k$, be a model with densities $p_\theta$ for a σ-finite measure $\mu$ on $\mathcal{X}$. Let $\Theta$ contain a ball around $\theta_0$. The norm in $L^2(\mu)$ is $\lVert \cdot \rVert$. The function $\sqrt{p_\theta}$ has the norm $1$, and $\lVert \sqrt{p_\theta} - \sqrt{p_{\theta_0}} \rVert$ is the Hellinger distance (@def:umpt-hellinger).

::: definition def:cgla-dqm (Derivative in quadratic mean)
The model is **differentiable in quadratic mean** at $\theta_0$ if there is a measurable map $s_{\theta_0} \colon \mathcal{X} \to \mathbb{R}^k$ with
$$ \int \Big( \sqrt{p_{\theta_0 + h}} - \sqrt{p_{\theta_0}} - \tfrac12 h^{\mathsf T} s_{\theta_0} \sqrt{p_{\theta_0}} \Big)^2 d\mu = o(\lvert h \rvert^2) , \quad h \to 0 . $$ {#eq:cgla-dqm}
The map $s_{\theta_0}$ is the [[score-function|score]] at $\theta_0$.
:::

*Why the factor $\frac12$?* If $\theta \mapsto p_\theta(x)$ has a derivative, then $\nabla \sqrt{p_\theta} = \frac12 (\nabla \ln p_\theta) \sqrt{p_\theta}$. So the new score is the old one where both exist. But the definition asks for no derivative at any single $x$.

*Uniqueness.* If $s$ and $\tilde s$ both satisfy @eq:cgla-dqm, then $\lVert h^{\mathsf T} (s - \tilde s) \sqrt{p_{\theta_0}} \rVert = o(\lvert h \rvert)$. The left side is homogeneous in $h$, so it is $0$. Hence $s = \tilde s$ holds $P_{\theta_0}$-almost surely, and nothing more is fixed.

*Moving mass.* On the set $\{ p_{\theta_0} = 0 \}$ the integrand is $p_{\theta_0 + h}$. So @eq:cgla-dqm contains the condition
$$ P_{\theta_0 + h} ( p_{\theta_0} = 0 ) = o(\lvert h \rvert^2) . $$ {#eq:cgla-new-mass}

::: proposition prop:cgla-dqm-score (Score, information and distance) {lean="none: not in Mathlib"}
Let the model be differentiable in quadratic mean at $\theta_0$. Then $E_{\theta_0} \lvert s_{\theta_0} \rvert^2 < \infty$ and $E_{\theta_0} s_{\theta_0} = 0$. With the information matrix $I(\theta_0) = E_{\theta_0} s_{\theta_0} s_{\theta_0}^{\mathsf T}$
$$ H^2(P_{\theta_0 + h}, P_{\theta_0}) = \tfrac14 \, h^{\mathsf T} I(\theta_0) \, h + o(\lvert h \rvert^2) , \quad h \to 0 . $$ {#eq:cgla-hellinger}
:::

::: proof
Let $r_h = \sqrt{p_{\theta_0 + h}}$, let $g_h = \frac12 h^{\mathsf T} s_{\theta_0} r_0$, and let $R_h = r_h - r_0 - g_h$. For small $h$ the integral in @eq:cgla-dqm is finite, so $g_h = r_h - r_0 - R_h$ is in $L^2(\mu)$. With $h$ along the axes this shows that $E_{\theta_0} \lvert s_{\theta_0} \rvert^2$ is finite. We have $\lVert g_h \rVert^2 = \frac14 h^{\mathsf T} I(\theta_0) h$ and $\lVert R_h \rVert = o(\lvert h \rvert)$.

*The distance.* $H^2 = \lVert r_h - r_0 \rVert^2 = \lVert g_h + R_h \rVert^2 = \lVert g_h \rVert^2 + o(\lvert h \rvert^2)$.

*The mean.* Both $r_h$ and $r_0$ have the norm $1$. So
$$ 0 = \lVert r_h \rVert^2 - \lVert r_0 \rVert^2 = 2 \langle r_0, g_h \rangle + 2 \langle r_0, R_h \rangle + \lVert r_h - r_0 \rVert^2 . $$
The last two terms are $o(\lvert h \rvert)$. So $h^{\mathsf T} E_{\theta_0} s_{\theta_0} = 2 \langle r_0, g_h \rangle = o(\lvert h \rvert)$. The left side is linear in $h$, so it is $0$.
:::

With $h/\sqrt n$ for $h$ we get $n H^2(P_{\theta_0 + h/\sqrt n}, P_{\theta_0}) \to \frac14 h^{\mathsf T} I(\theta_0) h$. If $I(\theta_0)$ is invertible, @prop:cgla-products says that samples begin to separate the parameters at the distance $1/\sqrt n$.

## A simple sufficient condition

::: proposition prop:cgla-dqm-sufficient (The information conditions are enough) {lean="none: Mathlib has no differentiable statistical models"}
Let the model satisfy the information conditions (@def:unbi-regular) on an open set $\Theta \subseteq \mathbb{R}^k$. Then it is differentiable in quadratic mean at every $\theta_0 \in \Theta$, with the score $\nabla_\theta \ln p_\theta$ at $\theta_0$.
:::

::: proof
Part 2 of @lem:unbi-interchange says that $\lVert r_{\theta_0 + h} - r_{\theta_0} - h^{\mathsf T} \dot r_{\theta_0} \rVert = o(\lvert h \rvert)$ with $r_\theta = \sqrt{p_\theta}$ and $\dot r_\theta = \frac12 s_\theta \sqrt{p_\theta}$. This is the square root of @eq:cgla-dqm.
:::

So the natural exponential families and the location families with a smooth positive density have the property, if the information is finite and continuous. The definition is useful since it covers more.

::: example ex:cgla-laplace (A corner does no harm)
Let $p_\theta(x) = \frac12 e^{-\lvert x - \theta \rvert}$ and $\theta_0 = 0$. For each $x$ the function $\theta \mapsto p_\theta(x)$ has a corner at $\theta = x$. So the information conditions fail. Let $s(x) = \operatorname{sgn} x$. For $t > 0$ the integral over $x < 0$, $0 < x < t$ and $x > t$ gives the affinity
$$ \int \sqrt{p_t \, p_0} \, dx = \tfrac12 e^{-t/2} + \tfrac t2 e^{-t/2} + \tfrac12 e^{-t/2} = \big( 1 + \tfrac t2 \big) e^{-t/2} . $$
With the sign $s$ the first and the third integral cancel, and $\int s \sqrt{p_t \, p_0} \, dx = \frac t2 e^{-t/2}$. Also $\int s \, p_0 \, dx = 0$ and $\int s^2 p_0 \, dx = 1$. So the integral in @eq:cgla-dqm is
$$ \begin{aligned} & \lVert \sqrt{p_t} - \sqrt{p_0} \rVert^2 - t \int s \sqrt{p_0} \, \big( \sqrt{p_t} - \sqrt{p_0} \big) \, dx + \tfrac{t^2}{4} \\ & \quad = 2 - (2 + t) e^{-t/2} - \tfrac{t^2}{2} e^{-t/2} + \tfrac{t^2}{4} = O(t^3) . \end{aligned} $$
For $t < 0$ the symmetry of $p_0$ gives the same. So the model is differentiable in quadratic mean with the score $\operatorname{sgn} x$ and the information $1$. The two slopes at the corner matter only on a set of the length $\lvert t \rvert$ (@fig:cgla-root-density).
:::

::: example ex:cgla-uniform-fails (A jump does harm)
Let $P_\theta$ be the uniform law on $(0, \theta)$. For $h > 0$ we have $P_{\theta_0 + h}(p_{\theta_0} = 0) = h/(\theta_0 + h)$. This is not $o(h^2)$, so @eq:cgla-new-mass fails. For $h < 0$ no mass is new, but the distance is too large on both sides:
$$ H^2(P_{\theta_0 + h}, P_{\theta_0}) = 2 - 2 \sqrt{ \frac{\min(\theta_0, \theta_0 + h)}{\max(\theta_0, \theta_0 + h)} } = \frac{\lvert h \rvert}{\theta_0} + O(h^2) . $$
By @eq:cgla-hellinger it would have to be $O(h^2)$. So the model is not differentiable in quadratic mean at any $\theta_0$, not even from one side.
:::

::: figure fig:cgla-root-density {fig=p7-cgla-root-density width=0.98 panels=2}
The function $\sqrt{p_\theta}$ for $\theta = \theta_0$ (solid) and for a near parameter (dashed), with the change that the derivative predicts (dotted, added to the solid curve). (a) The Laplace law with the shift $0.4$: the prediction is wrong only between the two corners. (b) The uniform law on $(0, 1)$ and on $(0, 1.2)$: on the tinted interval the new function has a height near $1$, and the old one is $0$. There is no dotted curve, since no derivative fits.
:::

::: check chk:cgla-dqm
1. Compute $H^2(P_t, P_0)$ for the Laplace law up to the order $t^2$, and check it with @eq:cgla-hellinger.
2. A coin has the chance $\theta^2$ of heads, $-1 < \theta < 1$. Is the model differentiable in quadratic mean at $\theta_0 = 0$?
3. Let the model be differentiable in quadratic mean at $\theta_0$, with $k = 1$. What is the score of the model $\eta \mapsto P_{\theta_0 + 2 \eta}$ at $\eta = 0$?
:::
