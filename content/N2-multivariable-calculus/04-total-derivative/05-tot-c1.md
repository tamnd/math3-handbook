---
title: Continuous partial derivatives
---

The definition of the total derivative asks for a limit over all directions at once, and it is often hard to check by hand. The partial derivatives are easy to compute, but by @sec:tot-not-enough their existence is not enough. This section shows that their continuity is enough.

::: definition def:class-c1-rn (Class $C^1$)
A map $\mathbf{f} \colon U \to \mathbb{R}^m$ is of class $C^1$ on $U$, or a **continuously differentiable map**, if all the partial derivatives $\partial_j f_i$ exist at each point of $U$ and are continuous on $U$. We write $C^1(U)$ for the set of these maps.
:::

::: lean def:class-c1-rn
:::

::: theorem thm:c1-implies-differentiable (Continuous partial derivatives give a derivative)
Let $\mathbf{f} \colon U \to \mathbb{R}^m$ be of class $C^1$ on $U$. Then $\mathbf{f}$ is differentiable at each point $\mathbf{a}$ of $U$, and $D\mathbf{f}(\mathbf{a})\mathbf{h} = J_{\mathbf{f}}(\mathbf{a})\mathbf{h}$.
:::

::: lean thm:c1-implies-differentiable
:::

The idea of the proof is to go from $\mathbf{a}$ to $\mathbf{a} + \mathbf{h}$ along the axes, one coordinate at a time, as in @fig:tot-c1-proof-path. On each piece of the path only one coordinate moves, so the mean value theorem of N1 applies. The continuity of the partial derivatives then controls the errors.

::: figure fig:tot-c1-proof-path {fig=n2-c1-proof-path width=0.6}
The path of the proof for $n = 2$. It goes from $\mathbf{a}$ to $\mathbf{p}_1 = \mathbf{a} + h_1\mathbf{e}_1$ parallel to the $x$ axis, and then to $\mathbf{p}_2 = \mathbf{a} + \mathbf{h}$ parallel to the $y$ axis. The path stays in the ball $B(\mathbf{a}, r)$. The mean value theorem gives a point $\mathbf{q}_1$ on the first piece and a point $\mathbf{q}_2$ on the second piece.
:::

::: proof
By @prop:tot-coordinates it is enough to treat $m = 1$, so let $f \colon U \to \mathbb{R}$. Choose $r > 0$ with $B(\mathbf{a}, r) \subseteq U$, and let $\lVert \mathbf{h} \rVert < r$. Put $\mathbf{p}_0 = \mathbf{a}$ and $\mathbf{p}_k = \mathbf{a} + h_1\mathbf{e}_1 + \dots + h_k\mathbf{e}_k$ for $k = 1, \dots, n$, so that $\mathbf{p}_n = \mathbf{a} + \mathbf{h}$. Each point of the segment from $\mathbf{p}_{k-1}$ to $\mathbf{p}_k$ differs from $\mathbf{a}$ by a vector whose coordinates are at most those of $\mathbf{h}$ in absolute value. So its distance to $\mathbf{a}$ is at most $\lVert \mathbf{h} \rVert$, and the segment lies in $B(\mathbf{a}, r)$.

Fix $k$ and put $\varphi(t) = f(\mathbf{p}_{k-1} + t\mathbf{e}_k)$ for $t$ between 0 and $h_k$. The difference quotient of $\varphi$ at $t$ is the difference quotient of $f$ along $\mathbf{e}_k$ at the point $\mathbf{p}_{k-1} + t\mathbf{e}_k$. So $\varphi'(t) = \partial_k f(\mathbf{p}_{k-1} + t\mathbf{e}_k)$, and $\varphi$ is differentiable, hence continuous, on this interval. By the mean value theorem (@thm:mean-value), there is a point $\mathbf{q}_k$ on the segment from $\mathbf{p}_{k-1}$ to $\mathbf{p}_k$ with
$$ f(\mathbf{p}_k) - f(\mathbf{p}_{k-1}) = \varphi(h_k) - \varphi(0) = h_k \, \partial_k f(\mathbf{q}_k) . $$
For $h_k = 0$ this holds with $\mathbf{q}_k = \mathbf{p}_{k-1}$. We add these equations for $k = 1, \dots, n$. The sum on the left telescopes, and we get
$$ f(\mathbf{a} + \mathbf{h}) - f(\mathbf{a}) - \sum_{k=1}^n \partial_k f(\mathbf{a}) \, h_k = \sum_{k=1}^n \big( \partial_k f(\mathbf{q}_k) - \partial_k f(\mathbf{a}) \big) h_k . $$
By the Cauchy-Schwarz inequality @eq:rn-cauchy-schwarz, the absolute value of the right side is at most $\lVert \mathbf{h} \rVert \, \rho(\mathbf{h})$, where
$$ \rho(\mathbf{h}) = \Big( \sum_{k=1}^n \big( \partial_k f(\mathbf{q}_k) - \partial_k f(\mathbf{a}) \big)^2 \Big)^{1/2} . $$
Each $\mathbf{q}_k$ satisfies $\lVert \mathbf{q}_k - \mathbf{a} \rVert \le \lVert \mathbf{h} \rVert$. Let $\varepsilon > 0$. Each $\partial_k f$ is continuous at $\mathbf{a}$, so there is a $\delta$ with $0 < \delta \le r$ such that $|\partial_k f(\mathbf{x}) - \partial_k f(\mathbf{a})| < \varepsilon/\sqrt{n}$ for all $k$ and all $\mathbf{x}$ with $\lVert \mathbf{x} - \mathbf{a} \rVert < \delta$. For $0 < \lVert \mathbf{h} \rVert < \delta$ we then get $\rho(\mathbf{h}) < \varepsilon$. This proves @eq:tot-derivative for the linear map $\mathbf{h} \mapsto \sum_k \partial_k f(\mathbf{a}) h_k$, whose matrix is $J_f(\mathbf{a})$.
:::

The proof uses less than the theorem assumes. It needs the partial derivatives in a ball around $\mathbf{a}$, and their continuity at the point $\mathbf{a}$ only. @exr:tot-weaker-c1 weakens the assumption further.

::: example ex:tot-c1-examples (Maps of class $C^1$)
Polynomials in $x_1, \dots, x_n$ are of class $C^1$ on $\mathbb{R}^n$: their partial derivatives are again polynomials, which are continuous by @prop:top-continuity-rules. Sums, products and quotients of $C^1$ functions are of class $C^1$ where they are defined. So are the functions $e^{g}$, $\sin g$ and $\cos g$ for a $C^1$ function $g$, by the rules of N1 for one variable. For example, the polar map $\mathbf{P}$ of @ex:tot-polar-jacobian is of class $C^1$ on $\mathbb{R}^2$, and so it is differentiable at each point. The same holds for $g(x, y, z) = x e^{yz}$ of @ex:tot-partial-examples.

The function $f$ of @ex:tot-bad-function is of class $C^1$ on the open set $\mathbb{R}^2 \setminus \{\mathbf{0}\}$. Its partial derivative
$$ f_x(x, y) = \frac{y(y^2 - x^2)}{(x^2 + y^2)^2} \qquad \big((x, y) \ne (0, 0)\big) $$
is not continuous at the origin. It equals $1/y$ on the line $x = 0$, while $f_x(0, 0) = 0$.
:::

The implications between our notions form a chain:
$$ \begin{aligned} C^1 \text{ on a neighbourhood of } \mathbf{a} &\;\Longrightarrow\; \text{differentiable at } \mathbf{a} \\ &\;\Longrightarrow\; \text{all directional derivatives at } \mathbf{a} \\ &\;\Longrightarrow\; \text{all partial derivatives at } \mathbf{a} . \end{aligned} $$
The examples of @sec:tot-not-enough show that the last two arrows do not reverse.

::: pitfall pit:tot-c1-not-necessary (A differentiable map need not be of class $C^1$)
The first arrow does not reverse either. Let $f(\mathbf{x}) = \lVert \mathbf{x} \rVert^2 \sin(1/\lVert \mathbf{x} \rVert)$ for $\mathbf{x} \ne \mathbf{0}$ in $\mathbb{R}^2$, and $f(\mathbf{0}) = 0$. Then $|f(\mathbf{h})| \le \lVert \mathbf{h} \rVert^2$, so $f$ is differentiable at $\mathbf{0}$ with $Df(\mathbf{0}) = 0$. But $f_x$ has no limit at the origin, as @exr:tot-differentiable-not-c1 shows. This is the example $x^2 \sin(1/x)$ of N1 in two variables.
:::

::: check chk:tot-c1
Explain why $f(x, y) = \sin(x^2 y) + e^{x - y}$ is differentiable at each point of $\mathbb{R}^2$, and find $Df(0, 0)$.
:::
