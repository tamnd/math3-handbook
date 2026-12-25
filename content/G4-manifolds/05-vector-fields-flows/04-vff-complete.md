---
title: Complete fields
---

The rotation of the sphere goes on for all time, while the curves of $x^2 \, \partial/\partial x$ end. The difference is a property of the field.

::: definition def:vff-complete (Complete field)
A smooth vector field $X$ on $M$ is a **complete vector field** when each of its maximal integral curves is defined on all of $\mathbb{R}$, that is, when $\mathcal{D} = \mathbb{R} \times M$.
:::

::: lean def:vff-complete
:::

The fields of $S^1$, $S^2$, $T^2$ and $S^3$ in @sec:vff-fields are complete, since we found their curves on $\mathbb{R}$. The field $x^2 \, \partial/\partial x$ on $\mathbb{R}$ is not complete. Neither is $\partial/\partial x$ on $(0, 1)$, while the same formula on $\mathbb{R}$ gives a complete field. So completeness depends on the manifold as well as on the formula.

## Fields with compact support

The support of a field $X$ is the closure of the set of the points where $X_p \ne 0$.

::: lemma lem:vff-uniform-time (A uniform time) {lean="none: the statement uses the maximal flow of a vector field, which this library has not defined yet"}
Let $K \subseteq M$ be compact. There is an $\varepsilon > 0$ with $(-\varepsilon, \varepsilon) \times K \subseteq \mathcal{D}$.
:::

::: proof
By @thm:vff-fundamental-flows, $\mathcal{D}$ is open and contains $\{0\} \times K$. So each $p \in K$ has a neighbourhood $(-\varepsilon_p, \varepsilon_p) \times U_p$ in $\mathcal{D}$. Finitely many $U_p$ cover $K$. Let $\varepsilon$ be the least of their $\varepsilon_p$.
:::

::: theorem thm:vff-compact-complete (Compact support gives completeness) {lean="none: this library has not stated it yet"}
A smooth vector field with compact support is complete. In particular every smooth vector field on a compact manifold is complete.
:::

::: proof
Let $K$ be the support of $X$, and take $\varepsilon$ from @lem:vff-uniform-time. For $p \notin K$ we have $X_p = 0$, and the constant curve at $p$ is an integral curve on $\mathbb{R}$. So $(-\varepsilon, \varepsilon) \times M \subseteq \mathcal{D}$: every maximal integral curve is defined for $|t| < \varepsilon$ around each of its starting points.

Suppose that $J_p = (a, b)$ with $b < \infty$. Take $s \in J_p$ with $s > b - \varepsilon$, and let $q = \theta_s(p)$. By @lem:vff-group-law, $J_q = J_p - s$, whose right end is $b - s < \varepsilon$. But $J_q \supseteq (-\varepsilon, \varepsilon)$. This is a contradiction, so $b = \infty$. In the same way $a = -\infty$.
:::

The proof gives more. If a maximal integral curve has a finite end, it cannot stay in a compact set near that end.

::: proposition prop:vff-escape (The escape lemma) {lean="none: this library has not stated it yet"}
Let $\gamma \colon J \to M$ be a maximal integral curve of a smooth field $X$, and let $b = \sup J < \infty$. Then for each compact $K \subseteq M$ there is a $t_0 \in J$ with $\gamma(t) \notin K$ for $t_0 < t < b$.
:::

::: proof
Take $\varepsilon$ for $K$ from @lem:vff-uniform-time. If $\gamma(s) \in K$ for some $s \in J$ with $s > b - \varepsilon$, then the curve through $q = \gamma(s)$ is defined for $|t| < \varepsilon$. By @lem:vff-group-law, $J - s = J_q \supseteq (-\varepsilon, \varepsilon)$, so $J \supseteq (s - \varepsilon, s + \varepsilon)$. Since $s + \varepsilon > b = \sup J$, this is false. So any $t_0 \in J$ with $t_0 > b - \varepsilon$ works.
:::

For $x^2 \, \partial/\partial x$ the escape is visible in @fig:vff-escape: the curve through $x_0 > 0$ leaves each interval $[-R, R]$ before the time $1/x_0$. On $(0, 1)$ the field $\partial/\partial x$ escapes as well, toward the missing end point $1$. A curve on a compact manifold has nowhere to escape to, which is another proof of @thm:vff-compact-complete.

The theorem has a use beyond compact manifolds. Multiply any field $X$ by a smooth function $\beta$ with compact support. The field $\beta X$ is complete, and near the points where $\beta = 1$ its curves are the curves of $X$. This trick, with the bump functions of @lem:tgt-bump, turns many local questions about flows into questions about complete flows.

## One-parameter groups

The flow of a complete field is a smooth map $\theta \colon \mathbb{R} \times M \to M$ with
$$ \theta_0 = \mathrm{id}_M , \qquad \theta_s \circ \theta_t = \theta_{s + t} \quad \text{for all } s, t \in \mathbb{R} . $$ {#eq:vff-one-parameter}
Each $\theta_t$ is a diffeomorphism of $M$, with the inverse $\theta_{-t}$. A smooth map $\theta \colon \mathbb{R} \times M \to M$ with the properties @eq:vff-one-parameter is a **one-parameter group of diffeomorphisms** of $M$. So $t \mapsto \theta_t$ is a homomorphism from the additive group $\mathbb{R}$ to the group of the diffeomorphisms of $M$.

::: proposition prop:vff-one-parameter (One-parameter groups are flows) {lean="none: this library has not stated it yet"}
Let $\theta$ be a one-parameter group of diffeomorphisms of $M$. Define $X_p = \frac{d}{dt}\big|_{t = 0} \theta_t(p)$, the velocity at $0$ of the curve $t \mapsto \theta_t(p)$. Then $X$ is a smooth complete vector field, and $\theta$ is its flow.
:::

::: proof
In a chart, the components of $X_p$ are the partial derivatives with respect to $t$ at $t = 0$ of the smooth map $\theta$ in coordinates, so they are smooth in $p$. For fixed $p$ and $t$, @eq:vff-one-parameter gives $\theta_{t + s}(p) = \theta_s(\theta_t(p))$. The derivative with respect to $s$ at $s = 0$ is the velocity of $t \mapsto \theta_t(p)$ at $t$ on the left, and $X_{\theta_t(p)}$ on the right. So this curve is an integral curve of $X$ on $\mathbb{R}$ that starts at $p$. It is maximal, and it is $\gamma_p$.
:::

So complete fields and one-parameter groups of diffeomorphisms are the same thing. Lie called the field $X$ the infinitesimal transformation of the group. The rotations $R_t$ of @ex:vff-sphere-flow form a one-parameter group of $S^2$, with the field $Z$. The Kronecker flow on $T^2$ is the group of the translations by $(t, \alpha t)$ in the angles. On $S^{2n - 1}$, the flow of the field @eq:vff-odd-field is the one-parameter group $\theta_t(z) = e^{it} z$ in complex coordinates.

::: check chk:vff-complete
1. Is the field $(1 + x^2) \, \partial/\partial x$ on $\mathbb{R}$ complete? Find its curve through $0$.
2. Is $x \, \partial/\partial x$ complete on $\mathbb{R}$? On $(0, \infty)$? On $(0, 1)$?
3. Show that $\theta_t(x) = e^t x$ is a one-parameter group of $\mathbb{R}$, and find its field.
:::
