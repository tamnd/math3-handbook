---
title: All plurisubharmonic weights, and smooth solutions
---

Until now the weight was smooth. For the applications we want weights with poles, such as $\log \lvert z \rvert^2$, because they force the solution to be 0 at a point.

## Weights that are not smooth

::: theorem thm:dbar-singular (Every plurisubharmonic weight) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be pseudoconvex and $\varphi \in \operatorname{PSH}(\Omega)$. Let $f$ be a $(0, 1)$-form with measurable coefficients on $\Omega$ such that $I = \int_\Omega \lvert f \rvert^2 e^{-\varphi} \, d\lambda < \infty$ and $\bar\partial f = 0$ in the sense of distributions. Then there is $u \in L^2_{\mathrm{loc}}(\Omega)$ with $\bar\partial u = f$ in the sense of distributions and
$$ \int_\Omega \frac{\lvert u \rvert^2 \, e^{-\varphi}}{(1 + \lvert z \rvert^2)^2} \, d\lambda \le \frac12 \int_\Omega \lvert f \rvert^2 e^{-\varphi} \, d\lambda . $$ {#eq:dbar-singular}
:::

At points with $\varphi = -\infty$ we put $e^{-\varphi} = \infty$, and $0 \cdot \infty = 0$. An upper semicontinuous function is bounded above on compact sets. So $e^{-\varphi}$ has a positive lower bound there, and $f$ has coefficients in $L^2_{\mathrm{loc}}(\Omega)$.

::: proof
*Components.* If $\varphi = -\infty$ on a component of $\Omega$, then $f = 0$ almost everywhere on it, and we take $u = 0$ there. The union of the other components is pseudoconvex by part 1 of @prop:plsh-operations. So we may assume that $\varphi \ne -\infty$ on each component.

*The extra weight.* Let $\sigma = \log(1 + \lvert z \rvert^2)$. Then $\bar\partial_k \sigma = z_k / (1 + \lvert z \rvert^2)$ and
$$ L_\sigma(z; w) = \frac{(1 + \lvert z \rvert^2) \lvert w \rvert^2 - \lvert \langle w, z \rangle \rvert^2}{(1 + \lvert z \rvert^2)^2} \ge \frac{\lvert w \rvert^2}{(1 + \lvert z \rvert^2)^2} , $$ {#eq:dbar-sigma}
since $\lvert \langle w, z \rangle \rvert^2 \le \lvert w \rvert^2 \lvert z \rvert^2$.

*Smooth weights on smaller sets.* Let $p$ be the function of @thm:plsh-exhaustion and $\Omega_m = \{ p < m \}$. This set is pseudoconvex by part 5 of @prop:plsh-operations, and its closure in $\Omega$ is compact. Let $\varphi_\varepsilon$ be the mollified function of part 4 of @prop:plsh-calculus. For small $\varepsilon$ it is smooth and plurisubharmonic on a neighborhood of $\{ p \le m \}$. At each point it decreases to $\varphi$ as $\varepsilon \to 0$. For each $m$ we choose $\varepsilon_m$ so small, with $\varepsilon_1 > \varepsilon_2 > \ldots \to 0$, and apply @thm:dbar-hormander on $\Omega_m$ with the weight $\varphi_{\varepsilon_m} + 2 \sigma$. By @eq:dbar-sigma its Levi form is at least $2 \lvert w \rvert^2 / (1 + \lvert z \rvert^2)^2$. So @lem:dbar-levi-norm gives $\lvert f \rvert_{\varphi_{\varepsilon_m} + 2\sigma}^2 \le \frac12 (1 + \lvert z \rvert^2)^2 \lvert f \rvert^2$. Since $e^{-2\sigma} = (1 + \lvert z \rvert^2)^{-2}$, there is $u_m$ on $\Omega_m$ with $\bar\partial u_m = f$ and
$$ \int_{\Omega_m} \lvert u_m \rvert^2 e^{-\varphi_{\varepsilon_m} - 2\sigma} \, d\lambda \le \frac12 \int_{\Omega_m} \lvert f \rvert^2 e^{-\varphi_{\varepsilon_m}} \, d\lambda \le \frac{I}{2} . $$
The last step uses $\varphi_{\varepsilon_m} \ge \varphi$.

*The limit.* Fix $b \in \mathbb{N}$ and $l \ge b$. For $m \ge l$ we have $\varphi_{\varepsilon_m} \le \varphi_{\varepsilon_l}$ on $\Omega_b$. So
$$ \int_{\Omega_b} \lvert u_m \rvert^2 e^{-\varphi_{\varepsilon_l} - 2\sigma} \, d\lambda \le \frac{I}{2} \qquad \text{for } m \ge l . $$ {#eq:dbar-fixed-weight}
On $\Omega_b$ the weight $\varphi_{\varepsilon_l} + 2\sigma$ is bounded. As in step 4 for @thm:dbar-hormander, a diagonal sequence converges weakly in $L^2(\Omega_b)$ for all $b$, and its limit $u$ satisfies $\bar\partial u = f$. By @cor:wtop-lower-semicontinuous $u$ has the bound of @eq:dbar-fixed-weight for each $l \ge b$. Now let $l \to \infty$ with $b$ fixed: $e^{-\varphi_{\varepsilon_l}}$ increases to $e^{-\varphi}$, and we use @thm:mct-monotone. Then let $b \to \infty$.
:::

@thm:dbar-higher also holds if $\varphi - c \lvert z \rvert^2$ is plurisubharmonic and not smooth, by the same proof: mollify $v = \varphi - c \lvert z \rvert^2$, use the weights $v_{\varepsilon_m} + c \lvert z \rvert^2$ on $\Omega_m$, and leave out $\sigma$.

## Smooth solutions

::: lemma lem:dbar-weyl (Distributions with $\bar\partial u = 0$) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be open, and let $u$ be a distribution on $\Omega$ with $\bar\partial_j u = 0$ for $j = 1, \ldots, n$. Then there is $h \in \mathcal{O}(\Omega)$ with $\langle u, \beta \rangle = \int_\Omega h \beta \, d\lambda$ for all $\beta \in C^\infty_c(\Omega)$.
:::

::: proof
Let $\kappa$ be a mollifier that depends on $\lvert z \rvert$ only, and let $\Omega^\varepsilon$ be the set of $z \in \Omega$ whose closed ball of radius $\varepsilon$ lies in $\Omega$. For $z \in \Omega^\varepsilon$ we put $u_\varepsilon(z) = \langle u, \kappa_\varepsilon(z - \cdot) \rangle$. As in the proof of @prop:lcvx-solve, $u_\varepsilon$ is smooth and derivatives go to the test function. So
$$ \bar\partial_j u_\varepsilon(z) = \langle u, (\bar\partial_j \kappa_\varepsilon)(z - \cdot) \rangle = \langle \bar\partial_j u, \kappa_\varepsilon(z - \cdot) \rangle = 0 , $$
and $u_\varepsilon$ is holomorphic.

*A formula.* If $\beta$ has its support in $\Omega^\varepsilon$, then
$$ \int u_\varepsilon \, \beta \, d\lambda = \langle u, \kappa_\varepsilon * \beta \rangle . $$ {#eq:dbar-smear}
The Riemann sums of $\int \kappa_\varepsilon(z - \cdot) \beta(z) \, d\lambda(z)$ have their supports in one compact subset of $\Omega$. They converge uniformly with all derivatives, and $\kappa_\varepsilon$ is even.

*Independence of $\varepsilon$.* Let $\beta$ have compact support in $\Omega^{\varepsilon + \delta}$. We use @eq:dbar-smear for $u_\varepsilon$ and $\kappa_\delta * \beta$, and then with $\varepsilon$ and $\delta$ exchanged:
$$ \int (\kappa_\delta * u_\varepsilon) \, \beta \, d\lambda = \langle u, \kappa_\varepsilon * \kappa_\delta * \beta \rangle = \int (\kappa_\varepsilon * u_\delta) \, \beta \, d\lambda . $$
So $\kappa_\delta * u_\varepsilon = \kappa_\varepsilon * u_\delta$ on $\Omega^{\varepsilon + \delta}$. A holomorphic function does not change: $\kappa_\delta * u_\varepsilon = u_\varepsilon$. This is the proof of part 1 of @prop:hsev-mean with the factor $\kappa_\delta$ under the integral, which is constant on circles around the center. So $u_\varepsilon = u_\delta$ on $\Omega^{\varepsilon + \delta}$. Let $h(z)$ be the common value of all $u_\varepsilon(z)$ with $\varepsilon$ less than half the distance from $z$ to the boundary. Then $h \in \mathcal{O}(\Omega)$. For $\varepsilon \to 0$ the right side of @eq:dbar-smear goes to $\langle u, \beta \rangle$ by part 2 of @thm:lcvx-mollifier-density.
:::

::: theorem thm:dbar-smooth (Smooth solutions) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be open, and let $f$ be a $(0, 1)$-form with coefficients in $C^\infty(\Omega)$ and $\bar\partial f = 0$.

1. Each distribution $u$ on $\Omega$ with $\bar\partial u = f$ is a function in $C^\infty(\Omega)$.
2. If $\Omega$ is pseudoconvex, there is $u \in C^\infty(\Omega)$ with $\bar\partial u = f$.
3. If $\Omega$ is pseudoconvex, $\varphi \in \operatorname{PSH}(\Omega)$ and $\int_\Omega \lvert f \rvert^2 e^{-\varphi} \, d\lambda < \infty$, there is $u \in C^\infty(\Omega)$ with $\bar\partial u = f$ and the bound @eq:dbar-singular.
:::

::: proof
*Part 1.* Let $P$ be a polydisc with $\overline P \subset \Omega$. By @cor:hart-polydisc there is $v \in C^\infty(P)$ with $\bar\partial v = f$ on $P$. The distribution $u - v$ on $P$ satisfies @lem:dbar-weyl, so $u = v + h$ with $h \in \mathcal{O}(P)$, and $u$ is smooth on $P$. On the intersection of two polydiscs the two smooth functions agree by @prop:lcvx-function-determined.

*Part 3.* The function $u$ of @thm:dbar-singular is smooth by part 1, after a change on a set of measure 0. The change does not alter the integral.

*Part 2.* Let $p$ be the function of @thm:plsh-exhaustion, and let $A_m$ be the integral of $\lvert f \rvert^2$ over $\{ m - 1 \le p < m \}$. Choose a convex increasing $\chi \in C^\infty(\mathbb{R})$ with $\chi \ge 0$ and $\chi(t) \ge \log(2^m (1 + A_m))$ for $t \ge m - 1 \ge 0$. Then $\int_\Omega \lvert f \rvert^2 e^{-\chi(p)} \, d\lambda \le \int_{\{ p < 0 \}} \lvert f \rvert^2 \, d\lambda + \sum_{m \ge 1} 2^{-m} < \infty$. By part 3 of @prop:plsh-calculus $\chi(p)$ is plurisubharmonic, and we use part 3 of the theorem with $\varphi = \chi(p)$.
:::

## Values at a point

::: lemma lem:dbar-vanish (A zero from the weight) {lean="none: not in Mathlib"}
Let $U \subseteq \mathbb{C}^n$ be a neighborhood of $a$, let $\varphi \colon U \to [-\infty, \infty)$ be measurable with $\int_V e^{-\varphi} \, d\lambda = \infty$ for each neighborhood $V \subseteq U$ of $a$. Let $u$ be continuous on $U$ with $\int_U \lvert u \rvert^2 e^{-\varphi} \, d\lambda < \infty$. Then $u(a) = 0$.

The function $\varphi = 2n \log \lvert z - a \rvert$ satisfies the hypothesis.
:::

::: proof
If $u(a) \ne 0$, there is a neighborhood $V$ of $a$ with $\lvert u \rvert \ge \frac12 \lvert u(a) \rvert$ on $V$. Then $\int_V e^{-\varphi} \, d\lambda \le 4 \lvert u(a) \rvert^{-2} \int_V \lvert u \rvert^2 e^{-\varphi} \, d\lambda < \infty$, a contradiction.

For $\varphi = 2n \log \lvert z - a \rvert$ we have $e^{-\varphi} = \lvert z - a \rvert^{-2n}$. In polar coordinates of $\mathbb{R}^{2n}$, @thm:cvar-polar, the integral over a ball of radius $r$ is $c \int_0^r \varrho^{-2n} \varrho^{2n-1} \, d\varrho = \infty$ with $c > 0$.
:::

::: example ex:dbar-pole (A pole at 0)
Let $\Omega = \Delta$, $\varphi = \log \lvert z \rvert^2$ and $f = \bar z \, d\bar z$. Then $\int_\Delta \lvert f \rvert^2 e^{-\varphi} \, d\lambda = \int_\Delta 1 \, d\lambda = \pi$. All solutions are $\frac12 \bar z^2 + h$ with $h$ holomorphic. The function of @thm:dbar-singular has a finite integral with the factor $\lvert z \rvert^{-2}$, so $h(0) = 0$. In @fig:dbar-pole the solution $\frac12 \bar z^2 + \frac14$ is not allowed.

For $f = d\bar z$ the right side of @eq:dbar-singular is $\frac12 \int_\Delta \lvert z \rvert^{-2} \, d\lambda = \infty$, and the theorem says nothing. But the solution $\bar z$ is 0 at 0, and $\int_\Delta \lvert \bar z \rvert^2 e^{-\varphi} \, d\lambda = \pi$. So a finite right side is sufficient, not necessary.
:::

::: figure fig:dbar-pole {fig=n15-dbar-pole width=0.95 panels=2}
On the real axis. Left: the weight $\log \lvert z \rvert^2$ and the factor $e^{-\varphi} = \lvert z \rvert^{-2}$. Right: the solutions $\frac12 \bar z^2$ and $\frac12 \bar z^2 + \frac14$ of $\bar\partial u = \bar z \, d\bar z$.
:::

This is the way to prescribe values. Let $\chi$ be smooth with compact support and equal to 1 near $a$, and let $\bar\partial u = \bar\partial \chi$ with a weight that has a pole at $a$. Then $F = \chi - u$ is holomorphic and $F(a) = 1$. @exr:dbar-entire-value and Chapter 6 use this.

## Without pseudoconvexity

::: example ex:dbar-shell (The theorem fails on a shell)
Let $D = \{ (z, w) \in \mathbb{C}^2 : \frac12 < \lvert (z, w) \rvert < 1 \}$ and $N = \lvert z \rvert^2 + \lvert w \rvert^2$. We take the form $f = (\bar z \, d\bar w - \bar w \, d\bar z) / N^2$ of @eq:hart-form. It is smooth and closed on $D$, and $\lvert f \rvert^2 = N^{-3} < 64$. So for $\varphi = \lvert z \rvert^2 + \lvert w \rvert^2$ the right side of @eq:dbar-hormander is finite.

But no $u \in L^2_{\mathrm{loc}}(D)$ satisfies $\bar\partial u = f$. By part 1 of @thm:dbar-smooth such a $u$ is smooth. By @eq:hart-first the function $h = z u - \bar w / N$ is holomorphic on $D$. By @thm:hart-extension it extends to a holomorphic function on the ball. So $w \mapsto h(0, w)$ is holomorphic for $\lvert w \rvert < 1$, and its integral over the circle $\lvert w \rvert = \frac34$ is 0. But $h(0, w) = - \frac1w$ on this circle, and the integral is $- 2\pi i$.
:::

So the theorems need a hypothesis on $\Omega$, and $D$ is not pseudoconvex.

::: check chk:dbar-singular
1. For which real $s$ does $\varphi = s \log \lvert z \rvert^2$ on $\Delta$ force $u(0) = 0$ for each continuous $u$ with $\int_\Delta \lvert u \rvert^2 e^{-\varphi} \, d\lambda < \infty$?
2. Let $\Omega = \mathbb{C}$, $\varphi = 0$ and $f = g \, d\bar z$ with $g \in C^\infty_c(\mathbb{C})$. What does @thm:dbar-smooth give? Must the solution have compact support?
3. In the proof of @thm:dbar-singular, why can we not use @cor:wtop-lower-semicontinuous with the weight $\varphi$ at once?
:::
