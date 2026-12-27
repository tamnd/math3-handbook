---
title: An estimate with two weights
---

Hörmander's theorem has one weight. We now prove an estimate that has a second function $\psi$ in it. This function need not be plurisubharmonic. Only the size of $\bar\partial \psi$ matters, measured with the Levi form of the first weight as in @eq:dbar-levi-norm.

Let $\Omega \subseteq \mathbb{C}^n$ be open. In this section $\psi$ is a bounded continuous real function on $\Omega$ whose derivatives $\bar\partial_j \psi$ in the sense of distributions are locally bounded functions. An example is $\psi = g_T(t)$ with $g_T$ of @lem:otex-tail and a smooth function $t > t_0 > 0$ on $\Omega$, if the set $\{ t = T \}$ has measure 0. We see this if we replace $g_T$ by mollified functions $\gamma_\varepsilon$. They converge to $g_T$ uniformly on $[t_0, \infty)$. Their derivatives are bounded there by one number and converge to $g_T'$ off $T$. So in the limit $\bar\partial \psi = g_T'(t) \, \bar\partial t$ almost everywhere.

::: lemma lem:otex-product (Product rule) {lean="none: not in Mathlib"}
Let $\psi$ be as above. Let $u \in L^2_{\mathrm{loc}}(\Omega)$ have derivatives $\bar\partial_j u = \alpha_j \in L^2_{\mathrm{loc}}(\Omega)$ in the sense of distributions. Then
$$ \bar\partial_j (u e^\psi) = e^\psi \bigl( \alpha_j + u \, \bar\partial_j \psi \bigr) , \qquad j = 1, \ldots, n . $$ {#eq:otex-product}
:::

::: proof
Let $\beta \in C^\infty_c(\Omega)$, and let $\psi_\varepsilon = \psi * \kappa_\varepsilon$ be mollified functions. For small $\varepsilon$ they are smooth near the support of $\beta$. So $e^{\psi_\varepsilon} \beta$ is a test function, and the equation for $u$ gives
$$ \int_\Omega u \, e^{\psi_\varepsilon} \, \bar\partial_j \beta \, d\lambda = - \int_\Omega e^{\psi_\varepsilon} \bigl( \alpha_j + u \, \bar\partial_j \psi_\varepsilon \bigr) \beta \, d\lambda . $$
On the support of $\beta$ we have $\psi_\varepsilon \to \psi$ uniformly. There $\bar\partial_j \psi_\varepsilon = (\bar\partial_j \psi) * \kappa_\varepsilon$ converges to $\bar\partial_j \psi$ in $L^2$, by @prop:lsp-mollify. So we may let $\varepsilon \to 0$ on both sides.
:::

::: theorem thm:otex-two-weight (Estimate with two weights) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be pseudoconvex, and let $\varphi \in C^\infty(\Omega)$ be real with a positive definite Levi form at each point. Let $\psi$ be as above, with $\lvert \bar\partial \psi \rvert_\varphi^2 < 1$ almost everywhere. Let $\alpha$ be a $(0, 1)$-form with measurable coefficients such that

- $\int_\Omega \lvert \alpha \rvert_\varphi^2 \, e^{2\psi - \varphi} \, d\lambda < \infty$, and $\bar\partial \alpha = 0$ in the sense of distributions;
- $\bar\partial \psi = 0$ at almost all points where $\alpha \ne 0$.

Then there is $u \in L^2(\Omega, \varphi)$ with $\bar\partial u = \alpha$ and
$$ \int_\Omega \lvert u \rvert^2 \bigl( 1 - \lvert \bar\partial \psi \rvert_\varphi^2 \bigr) e^{2\psi - \varphi} \, d\lambda \le \int_\Omega \lvert \alpha \rvert_\varphi^2 \, e^{2\psi - \varphi} \, d\lambda . $$ {#eq:otex-two-weight}
:::

For $\psi = 0$ this is @thm:dbar-hormander. The plan is to take a solution $u$ that is minimal for one weight and to see that $u e^\psi$ is minimal for another one. Then Hörmander's bound holds for $u e^\psi$ and its own derivative.

::: proof
*A solution.* Let $M$ be the right side of @eq:otex-two-weight. Since $\psi$ is bounded, $\int_\Omega \lvert \alpha \rvert_\varphi^2 e^{-\varphi} \, d\lambda < \infty$. By @thm:dbar-hormander the equation $\bar\partial u = \alpha$ has a solution in $L^2(\Omega, \varphi)$. The spaces $L^2(\Omega, \varphi)$ and $L^2(\Omega, \varphi - \psi)$ consist of the same functions, again because $\psi$ is bounded. Let $u$ be the minimal solution for the weight $\varphi - \psi$ (@def:dbar-minimal). So
$$ \int_\Omega \overline{w} \, u \, e^{\psi - \varphi} \, d\lambda = 0 \qquad \text{for all } w \in \mathcal{O}(\Omega) \cap L^2(\Omega, \varphi) . $$ {#eq:otex-orthogonal}

*The new function.* Let $v = u e^\psi \in L^2(\Omega, \varphi)$. By @eq:otex-orthogonal $v$ is orthogonal in $L^2(\Omega, \varphi)$ to all holomorphic functions of this space. By @lem:otex-product $\bar\partial v = \beta$ with $\beta = e^\psi (\alpha + u \, \bar\partial \psi)$. So $v$ is the minimal solution of $\bar\partial v = \beta$ for the weight $\varphi$, and $\bar\partial \beta = 0$ since $\beta$ is a derivative.

*The size of its derivative.* At almost every point $\alpha = 0$ or $\bar\partial \psi = 0$. So
$$ \lvert \beta \rvert_\varphi^2 = e^{2\psi} \bigl( \lvert \alpha \rvert_\varphi^2 + \lvert u \rvert^2 \, \lvert \bar\partial \psi \rvert_\varphi^2 \bigr) $$
almost everywhere. With $\lvert \bar\partial \psi \rvert_\varphi^2 < 1$ this gives
$$ N = \int_\Omega \lvert u \rvert^2 \, \lvert \bar\partial \psi \rvert_\varphi^2 \, e^{2\psi - \varphi} \, d\lambda \le \int_\Omega \lvert u \rvert^2 e^{2\psi - \varphi} \, d\lambda < \infty , $$
and $\int_\Omega \lvert \beta \rvert_\varphi^2 e^{-\varphi} \, d\lambda = M + N$ is finite.

*Hörmander's bound.* By @thm:dbar-hormander some solution of $\bar\partial v = \beta$ has a square norm at most $M + N$ in $L^2(\Omega, \varphi)$. The minimal solution $v$ has the least norm, so
$$ \int_\Omega \lvert u \rvert^2 e^{2 \psi - \varphi} \, d\lambda = \int_\Omega \lvert v \rvert^2 e^{-\varphi} \, d\lambda \le M + N . $$
We subtract the finite number $N$, and this is @eq:otex-two-weight.
:::

The gain is a free factor $e^{2\psi}$ in both integrals. If $\psi$ is large at a place, then $u$ is small there. The price is the factor $1 - \lvert \bar\partial \psi \rvert_\varphi^2$, and @lem:otex-ode says how to pay it: this factor cancels against the weights.

::: example ex:otex-two-weight (In one variable)
Let $n = 1$. Then $\lvert \bar\partial \psi \rvert_\varphi^2 = \lvert \psi_{\bar z} \rvert^2 / \varphi_{z \bar z}$. Let $\varphi = -\log(1 - \lvert z \rvert^2)$ on $\Delta$. This function has $\varphi_{z \bar z} = (1 - \lvert z \rvert^2)^{-2}$. For $0 < \delta < 1$ and $0 < \varrho < 1$ take $\psi = \delta \min(\varphi, -\log(1 - \varrho^2))$. It is bounded, and $\lvert \bar\partial \psi \rvert_\varphi^2 = \delta^2 \lvert z \rvert^2 < \delta^2$ for $\lvert z \rvert < \varrho$. If $\alpha = 0$ for $\lvert z \rvert < \varrho$, then we get a solution with
$$ (1 - \delta^2) \int_\Delta \lvert u \rvert^2 e^{2 \psi - \varphi} \, d\lambda \le \int_\Delta \lvert \alpha \rvert^2 (1 - \lvert z \rvert^2)^2 \, e^{2\psi - \varphi} \, d\lambda . $$
In the disc $\lvert z \rvert < \varrho$ the weight is $e^{(2\delta - 1)\varphi} = (1 - \lvert z \rvert^2)^{1 - 2\delta}$. On the rest of $\Delta$ it is $(1 - \varrho^2)^{-2\delta} (1 - \lvert z \rvert^2)$.
:::

::: check chk:otex-two-weights
1. Where does the proof use that $\psi$ is bounded? Name two places.
2. What goes wrong in the step on the size of $\beta$ if $\bar\partial \psi \ne 0$ where $\alpha \ne 0$?
3. Let $\alpha = \bar\partial \chi$ with $\chi \in C^\infty_c(\Omega)$. What is the minimal solution $u$ of $\bar\partial u = \alpha$ in $L^2(\Omega, \varphi)$ in terms of $\chi$ and the projection onto the holomorphic functions?
:::
