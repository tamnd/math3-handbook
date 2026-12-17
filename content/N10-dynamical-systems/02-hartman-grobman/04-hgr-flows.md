---
title: Flows near a hyperbolic equilibrium
---

The Hartman-Grobman theorem for flows was stated without proof as @thm:lzn-hartman-grobman. The theorem for maps proves it, through the time-one map. The idea is that a conjugacy for the time-one map is unique, and a flow carries one conjugacy to another, so the flow must fix it.

::: theorem thm:hgr-flows (Hartman-Grobman theorem for flows)
Let $\mathbf{p}$ be a hyperbolic equilibrium of $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ with $\mathbf{f}$ of class $C^1$, let $B = D\mathbf{f}(\mathbf{p})$, and let $\varphi_t$ be the flow. There are open neighbourhoods $U$ of $\mathbf{p}$ and $V$ of $\mathbf{0}$ and a homeomorphism $h \colon U \to V$ with $h(\mathbf{p}) = \mathbf{0}$ and $h(\varphi_t(\mathbf{x})) = e^{tB} h(\mathbf{x})$ whenever $\varphi_s(\mathbf{x}) \in U$ for all $s$ between $0$ and $t$.
:::

::: proof
Move $\mathbf{p}$ to $\mathbf{0}$ and write $\mathbf{f}(\mathbf{x}) = B\mathbf{x} + F(\mathbf{x})$. Let $\tilde F$ be the cut-off of @prop:hgr-cutoff with a Lipschitz constant $\delta$ that we fix below, and let $\varphi_t$ now be the flow of $\mathbf{x}' = B\mathbf{x} + \tilde F(\mathbf{x})$. It is defined for all $t$, since the right side has linear growth.

*The time-one map is a small perturbation of $e^B$.* Variation of constants writes the solution as
$$ \varphi_t(\mathbf{x}) = e^{tB} \mathbf{x} + \int_0^t e^{(t - \sigma) B} \tilde F(\varphi_\sigma(\mathbf{x})) \, d\sigma . $$ {#eq:hgr-voc}
So $\varphi_1 = e^B + R$, where $R$ is the integral at $t = 1$. Let $\beta = \lVert B \rVert$. The bound on $\tilde F$ gives $\lVert R \rVert_\infty \le e^{\beta} \lVert \tilde F \rVert_\infty$. Grönwall's inequality (@thm:dep-gronwall) shows that $\varphi_\sigma$ has the Lipschitz constant $e^{\sigma(\beta + \delta)}$, so $R$ has the Lipschitz constant $\delta e^{2\beta + \delta}$. This is as small as we like when $\delta$ is small.

*$e^B$ is hyperbolic.* By @prop:hgr-time-one its eigenvalues $e^{\mu}$ have $|e^\mu| = e^{\operatorname{Re} \mu} \ne 1$.

*The conjugacy.* Choose $\delta$ so small that @lem:hgr-unique applies to $e^B$ and the pair $(R, 0)$. It gives exactly one $h = I + u$ with $u$ bounded and continuous and $h \circ \varphi_1 = e^B \circ h$. The proof of @thm:hgr-hartman-grobman shows that $h$ is a homeomorphism with $h(\mathbf{0}) = \mathbf{0}$.

*The flow fixes the conjugacy.* For a fixed real $s$ let $h_s = e^{-sB} \circ h \circ \varphi_s$. The maps of a flow commute with each other, and $e^{-sB}$ commutes with $e^B$, so
$$ h_s \circ \varphi_1 = e^{-sB} \circ h \circ \varphi_1 \circ \varphi_s = e^{-sB} e^{B} \circ h \circ \varphi_s = e^B \circ h_s . $$
And $h_s - I$ is bounded and continuous, since by @eq:hgr-voc
$$ h_s(\mathbf{x}) - \mathbf{x} = e^{-sB} \big( \varphi_s(\mathbf{x}) - e^{sB} \mathbf{x} \big) + e^{-sB} u(\varphi_s(\mathbf{x})) $$
is a sum of two bounded continuous terms. By uniqueness $h_s = h$, that is $h \circ \varphi_s = e^{sB} \circ h$ for every $s$.

*Back to $\mathbf{f}$.* Let $U$ be the ball on which $\tilde F = F$, and $V = h(U)$. A solution of the original system that stays in $U$ between the times $0$ and $t$ is a solution of the cut-off system, so the identity holds for it.
:::

Each step of the proof uses a result from earlier. Variation of constants and Grönwall's inequality bound the time-one map, @lem:hgr-unique gives the conjugacy, and uniqueness turns a conjugacy of one map into one of the whole flow. Another route averages: $\int_0^1 e^{-sB} \circ k \circ \varphi_s \, ds$ is a conjugacy of the flow for any conjugacy $k$ of the time-one map. Uniqueness makes this unnecessary.

## A worked example

For the system $x' = -x$, $y' = y + x^2$ of @fig:hgr-time-one the conjugacy can be written down. The solution with $\varphi_0 = (x_0, y_0)$ is
$$ x(t) = x_0 e^{-t}, \qquad y(t) = \Big( y_0 + \frac{x_0^2}{3} \Big) e^{t} - \frac{x_0^2}{3} e^{-2t} . $$
The quantity $y + x^2/3$ evaluated along the solution equals $(y_0 + x_0^2/3) e^t$. So the map $h(x, y) = (x, y + x^2/3)$ satisfies $h(\varphi_t(x, y)) = e^{tB} h(x, y)$ with $B = \operatorname{diag}(-1, 1)$, on the whole plane. It is a diffeomorphism, smoother than the theorem promises. It sends the curve $y = -x^2/3$, on which the solutions tend to the origin, to the $x$-axis, which is the stable subspace of $B$.

The time-one map of this system is $\varphi_1(x, y) = (x/e, \, e y + \frac{e - e^{-2}}{3} x^2)$. The same $h$ conjugates it to $\operatorname{diag}(1/e, e)$, as the proof says it must.

::: check chk:hgr-flows
1. Why is $h_s(\mathbf{0}) = \mathbf{0}$ consistent with $h(\mathbf{0}) = \mathbf{0}$?
2. Find a conjugacy $h(x, y) = (x, y + c x^2)$ between the flow of $x' = -x$, $y' = 2y + x^2$ and its linear part.
3. Does the proof of @thm:hgr-flows use that $\varphi_1$ is a time-one map in any other place than the commuting step?
:::
