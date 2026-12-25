---
title: The Frobenius theorem
---

The plane field $du = yu \, dx + xu \, dy$ on $\mathbb{R}^3$ looks curved, but it is flat in disguise. Put $w = u e^{-xy}$. Then
$$ dw = e^{-xy} \big( du - yu \, dx - xu \, dy \big) , $$
so the planes are $\ker dw$, and in the chart $(x, y, w)$ they are the horizontal planes. Their integral surfaces are $u = c \, e^{xy}$. @fig:frb-flat-chart shows the surfaces before and after the change of chart. This section proves that each involutive distribution has such charts.

::: figure fig:frb-flat-chart {fig=g4-frb-flat-chart width=1.0}
A flat chart. (a) The integral surfaces $u = c \, e^{xy}$ of the planes $du = yu \, dx + xu \, dy$ over the square $\lvert x \rvert, \lvert y \rvert \le 1$, for five values of $c$. (b) The same surfaces in the chart $(x, y, w)$ with $w = u e^{-xy}$, where they become the parallel planes $w = c$.
:::

::: definition def:frb-flat-chart (Flat chart)
Let $\mathcal{D}$ be a distribution of rank $k$ on $M$. A chart $(U, (x^i))$ is flat for $\mathcal{D}$ when $\mathcal{D}_q$ is spanned by $\partial/\partial x^1, \dots, \partial/\partial x^k$ at $q$, for each $q \in U$.
:::

::: lean def:frb-flat-chart
:::

In a flat chart the slices $x^{k+1} = c^{k+1}, \dots, x^n = c^n$ are integral manifolds. So a distribution with a flat chart at each point is integrable. On $\mathbb{R}^3 \setminus \{0\}$ the spherical angles and the radius, in this order, give flat charts for the planes $p^\perp$ away from the $z$-axis, and after a rotation near it.

::: theorem thm:frb-frobenius (The Frobenius theorem) {lean="none: Mathlib has no Frobenius theorem"}
For a distribution $\mathcal{D}$ of rank $k$ on $M$ the following are equivalent.

1. $\mathcal{D}$ is involutive.
2. $\mathcal{D}$ is integrable.
3. Each point of $M$ has a flat chart for $\mathcal{D}$.
:::

The statement is the **Frobenius theorem**. A flat chart gives integral manifolds, so 3 implies 2, and 2 implies 1 by @thm:frb-integrable-involutive. The work is to get from brackets to charts. The proof goes by induction on $k$, and the case $k = 1$ is the flow box theorem. In the step we straighten one field of $\mathcal{D}$, show that $\mathcal{D}$ does not change along its flow, and pass to a distribution of rank $k - 1$ on a slice.

::: proof
We prove that 1 implies 3 by induction on $k$. The question is local, so let $M$ be an open set of $\mathbb{R}^n$ and $p = 0$. For $k = 1$, a local frame $X$ of $\mathcal{D}$ has $X_0 \ne 0$, and @thm:vff-flow-box gives a chart in which $X = \partial/\partial x^1$. That chart is flat.

Let $k \ge 2$, and assume the result for rank $k - 1$. Take a local frame $X_1, \dots, X_k$ of $\mathcal{D}$ near $0$. By @thm:vff-flow-box there is a chart $(y^i)$ at $0$, with $y(0) = 0$, in which $X_1 = \partial/\partial y^1$. Replace $X_j$ by $X_j - (X_j y^1) X_1$ for $j \ge 2$. The new fields still form a local frame, and now $X_j y^1 = 0$: the component of $X_j$ along $\partial/\partial y^1$ is $0$ for $j \ge 2$. Shrink the chart to a cube $U = (-\varepsilon, \varepsilon)^n$ in the coordinates $y$.

Step 1: $\mathcal{D}$ does not change along $y^1$. In the chart $X_1$ is constant, so $[X_1, X_j] = \partial X_j / \partial y^1$, the derivative of each component. Its component along $\partial/\partial y^1$ is $\partial(X_j y^1)/\partial y^1 = 0$. By involutivity $[X_1, X_j] = \sum_l c_j^l X_l$ with smooth $c_j^l$, and applying both sides to $y^1$ gives $c_j^1 = 0$. So for $j \ge 2$
$$ \frac{\partial X_j}{\partial y^1} = \sum_{l \ge 2} c_j^l X_l . $$ {#eq:frb-frame-ode}
Fix $u = (y^2, \dots, y^n)$, and let $W(t)$ be the $n \times (k-1)$ matrix with the columns $X_2, \dots, X_k$ at $(t, u)$. Then @eq:frb-frame-ode says $W' = W C$, with $C(t)$ the matrix $(c_j^l)$. Let $\Phi$ solve $\Phi' = \Phi C$ with $\Phi(0) = I$. Then $\Phi(t)$ is invertible: $(\det\Phi)' = \operatorname{tr} C \det\Phi$ and $\det\Phi(0) = 1$, so $\det\Phi(t)$ is the exponential of the integral of $\operatorname{tr} C$, which is not $0$. And $W(0)\Phi(t)$ solves the same linear equation as $W$ with the same value at $t = 0$. So $W(t) = W(0)\Phi(t)$, and the columns of $W(t)$ span the same space as those of $W(0)$.

Step 2: a distribution on a slice. Let $V = (-\varepsilon, \varepsilon)^{n-1}$, with the coordinates $u$. By Step 1 the span $\mathcal{E}_u$ of $X_2, \dots, X_k$ at $(t, u)$ does not depend on $t$. It lies in the span of $\partial/\partial y^2, \dots, \partial/\partial y^n$, so it is a distribution of rank $k - 1$ on $V$, with the local frame $X_2(0, u), \dots, X_k(0, u)$. It is involutive. Fields $Y$, $Z$ in $\mathcal{E}$ on $V$ extend to $U$ without dependence on $y^1$, and then they lie in $\mathcal{D}$. Their bracket in $U$ is the extension of their bracket in $V$. It lies in $\mathcal{D}$ and has no component along $\partial/\partial y^1$, so it lies in the span of $X_2, \dots, X_k$, which is $\mathcal{E}$.

Step 3: the chart. By the assumption for rank $k - 1$, there is a chart $(z^2, \dots, z^n)$ of $V$ at $0$ that is flat for $\mathcal{E}$. Put $x = (y^1, z^2(u), \dots, z^n(u))$. Its Jacobian matrix with respect to $y$ is block diagonal with the blocks $1$ and $\partial z / \partial u$, so $x$ is a chart at $0$. Its inverse is $(x^1, x') \mapsto (x^1, z^{-1}(x'))$. So $\partial/\partial x^1 = \partial/\partial y^1 = X_1$, and for $j \ge 2$ the field $\partial/\partial x^j$ is the extension of $\partial/\partial z^j$ without dependence on $y^1$. Hence $\partial/\partial x^1, \dots, \partial/\partial x^k$ span $X_1$ together with $\mathcal{E}$, which is $\mathcal{D}$. The chart $x$ is flat.
:::

## Commuting fields are coordinate fields

Coordinate fields commute and are independent. Section 5.7 promised the converse.

::: theorem thm:frb-commuting-frame (Commuting frames) {lean="none: the proof needs the theorem on commuting flows, which this library has not stated yet"}
Let $X_1, \dots, X_k$ be smooth fields near $p \in M$ with $[X_i, X_j] = 0$ for all $i, j$, independent at $p$. There is a chart $(x^i)$ at $p$ with $X_i = \partial/\partial x^i$ for $i \le k$.
:::

::: proof
Near $p$ the fields stay independent, so they span a distribution $\mathcal{D}$ of rank $k$. It is involutive, since all brackets are $0$. By @thm:frb-frobenius there is a flat chart $(y^i)$ at $p$ with $y(p) = 0$. In it each $X_i$ has no components along $\partial/\partial y^a$ for $a > k$, so its flow keeps $y^{k+1}, \dots, y^n$ constant.

Let $\theta^i$ be the flow of $X_i$. For small $t \in \mathbb{R}^k$ and $u \in \mathbb{R}^{n-k}$ put
$$ \psi(t, u) = \theta^1_{t_1} \circ \theta^2_{t_2} \circ \dots \circ \theta^k_{t_k} \big( y^{-1}(0, u) \big) . $$
By @thm:vff-commuting-flows, in the local form of @exr:vff-commuting-local, the flows commute near $p$. So we may move $\theta^i_{t_i}$ to the front, and then $\partial\psi/\partial t_i = X_i \circ \psi$. At the origin $\partial\psi/\partial t_i = (X_i)_p$, and $\partial\psi/\partial u^a = \partial/\partial y^{k+a}|_p$. The first $k$ vectors span $\mathcal{D}_p$, the span of $\partial/\partial y^1, \dots, \partial/\partial y^k$ at $p$. So all $n$ vectors are a basis, and $\psi$ is a diffeomorphism near $0$ by the inverse function theorem. Its inverse $x = \psi^{-1}$ is a chart with $x^i = t_i$ for $i \le k$, and $\partial/\partial x^i = d\psi(\partial/\partial t_i) = X_i$.
:::

The flat chart is not needed for the map $\psi$: any slice through $p$ transverse to $\mathcal{D}_p$ would do. It shows more, though: $\psi$ carries each plane $u = \text{const}$ into one slice of the flat chart. For $k = 1$ the proof is the proof of the flow box theorem.

The theorem also has a version with forms. Near a point, write a distribution of rank $k$ as the common kernel of independent $1$-forms $\theta^{k+1}, \dots, \theta^n$. Then $\mathcal{D}$ is involutive if and only if
$$ d\theta^a = \sum_{b > k} \beta^a_b \wedge \theta^b \qquad \text{for } a > k , $$ {#eq:frb-differential-ideal}
for some $1$-forms $\beta^a_b$. In words, the ideal of forms generated by the $\theta^a$ is closed under $d$. We state this without proof. For one form it is @prop:frb-form-criterion, and @exr:frb-two-forms treats two forms. Cartan built his theory of exterior differential systems on this version [@cartan1945].

::: check chk:frb-frobenius
1. Find a flat chart for $\ker(dz - 2x \, dx)$ on $\mathbb{R}^3$.
2. On $\{x > 0\} \subseteq \mathbb{R}^3$ let $X = \partial/\partial x$ and $Y = x \, \partial/\partial y$. Show that they span an involutive distribution, but that they are not the first two coordinate fields of any chart. Find a commuting frame of the same distribution.
3. On $\mathbb{R}^2 \setminus \{0\}$ show that $X_1 = x \, \partial/\partial x + y \, \partial/\partial y$ and $X_2 = -y \, \partial/\partial x + x \, \partial/\partial y$ commute, and find a chart near $(1, 0)$ with $X_i = \partial/\partial x^i$.
:::
