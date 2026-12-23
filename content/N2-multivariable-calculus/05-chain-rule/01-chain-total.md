---
title: The chain rule for total derivatives
---

Chapter 4 defined the derivative of a map of several variables as a linear map. Let $U \subseteq \mathbb{R}^n$ be open, let $\mathbf{f} \colon U \to \mathbb{R}^m$, and let $\mathbf{a} \in U$. The map $\mathbf{f}$ is differentiable at $\mathbf{a}$ if there is a linear map $T \colon \mathbb{R}^n \to \mathbb{R}^m$ with
$$ \mathbf{f}(\mathbf{a} + \mathbf{h}) = \mathbf{f}(\mathbf{a}) + T\mathbf{h} + \mathbf{r}(\mathbf{h}), \qquad \frac{\lVert \mathbf{r}(\mathbf{h}) \rVert}{\lVert \mathbf{h} \rVert} \to 0 \quad (\mathbf{h} \to \mathbf{0}) $$ {#eq:chain-total-derivative}
(@def:total-derivative). The map $T$ is unique (@thm:total-derivative-unique). We write it $D\mathbf{f}(\mathbf{a})$ and call $\mathbf{r}$ the remainder. The matrix of $D\mathbf{f}(\mathbf{a})$ in the standard bases is the Jacobian matrix $J_{\mathbf{f}}(\mathbf{a})$, whose entry in row $i$ and column $j$ is the partial derivative $\partial f_i / \partial x_j (\mathbf{a})$ (@def:jacobian-matrix, @thm:jacobian-represents-derivative). For a function $f \colon U \to \mathbb{R}$ the Jacobian matrix is a row, and its transpose is the gradient $\nabla f(\mathbf{a})$ (@def:gradient).

In one variable the chain rule says that $(g \circ f)'(a) = g'(f(a)) \, f'(a)$ (@thm:chain-rule). A small change $h$ of the input of $f$ gives a change of about $f'(a) h$ in its output, and $g$ multiplies this change by about $g'(f(a))$. In several variables the numbers become linear maps, and the product of numbers becomes the composition of linear maps. We compute an example before we state the theorem.

::: example ex:chain-first-example (A composition by hand and by the rule)
Let $\mathbf{f}(x, y) = (x + y^2, \ xy)$ and $g(u, v) = uv$, and let $h = g \circ \mathbf{f}$, so that $h(x, y) = (x + y^2) xy = x^2 y + x y^3$. At $\mathbf{a} = (1, 2)$ the partial derivatives of $h$ are
$$ \frac{\partial h}{\partial x} = 2xy + y^3 = 12, \qquad \frac{\partial h}{\partial y} = x^2 + 3xy^2 = 13 . $$
Now take the two maps one at a time. The point $\mathbf{a}$ goes to $\mathbf{b} = \mathbf{f}(1, 2) = (5, 2)$. The Jacobian matrices are
$$ J_{\mathbf{f}}(1, 2) = \begin{bmatrix} 1 & 2y \\ y & x \end{bmatrix} = \begin{bmatrix} 1 & 4 \\ 2 & 1 \end{bmatrix}, \qquad J_g(5, 2) = \begin{bmatrix} v & u \end{bmatrix} = \begin{bmatrix} 2 & 5 \end{bmatrix} . $$
Their product is $\begin{bmatrix} 2 & 5 \end{bmatrix} \begin{bmatrix} 1 & 4 \\ 2 & 1 \end{bmatrix} = \begin{bmatrix} 12 & 13 \end{bmatrix}$, the row of the partial derivatives of $h$. As a test with numbers, $h(1, 2) = 10$ and $h(1.01, 2) = 10.1202$. The change $0.1202$ is close to $12 \times 0.01$.
:::

The diagram of @fig:chain-diagram shows the pattern. Each map carries its derivative on its arrow, and the derivative of the composition is the composition of the two derivatives, in the same order as the maps.

::: figure fig:chain-diagram {fig=n2-chain-diagram width=0.8}
The chain rule as a diagram. The map $\mathbf{f}$ takes $\mathbf{a} \in \mathbb{R}^n$ to $\mathbf{b} = \mathbf{f}(\mathbf{a}) \in \mathbb{R}^m$, and $\mathbf{g}$ takes $\mathbf{b}$ to $\mathbf{g}(\mathbf{b}) \in \mathbb{R}^p$. Each arrow carries the derivative at its start point. The lower arrow is the composition, and its derivative is $D\mathbf{g}(\mathbf{b}) \circ D\mathbf{f}(\mathbf{a})$, with the matrix $J_{\mathbf{g}}(\mathbf{b}) J_{\mathbf{f}}(\mathbf{a})$ of size $p \times n$.
:::

::: theorem thm:chain-rule-rn (Chain rule in $\mathbb{R}^n$)
Let $U \subseteq \mathbb{R}^n$ and $V \subseteq \mathbb{R}^m$ be open, and let $\mathbf{f} \colon U \to \mathbb{R}^m$ and $\mathbf{g} \colon V \to \mathbb{R}^p$ with $\mathbf{f}(U) \subseteq V$. If $\mathbf{f}$ is differentiable at $\mathbf{a}$ and $\mathbf{g}$ is differentiable at $\mathbf{b} = \mathbf{f}(\mathbf{a})$, then $\mathbf{g} \circ \mathbf{f}$ is differentiable at $\mathbf{a}$, and
$$ D(\mathbf{g} \circ \mathbf{f})(\mathbf{a}) = D\mathbf{g}(\mathbf{b}) \circ D\mathbf{f}(\mathbf{a}) . $$
:::

::: proof
Let $A = D\mathbf{f}(\mathbf{a})$ and $B = D\mathbf{g}(\mathbf{b})$, and write the two remainders as in @eq:chain-total-derivative:
$$ \mathbf{f}(\mathbf{a} + \mathbf{h}) = \mathbf{b} + A\mathbf{h} + \mathbf{r}(\mathbf{h}), \qquad \mathbf{g}(\mathbf{b} + \mathbf{k}) = \mathbf{g}(\mathbf{b}) + B\mathbf{k} + \mathbf{s}(\mathbf{k}) , $$
with $\lVert \mathbf{r}(\mathbf{h}) \rVert / \lVert \mathbf{h} \rVert \to 0$ and $\lVert \mathbf{s}(\mathbf{k}) \rVert / \lVert \mathbf{k} \rVert \to 0$. The second formula gives $\mathbf{s}(\mathbf{0}) = \mathbf{0}$. For small $\mathbf{h}$, let $\mathbf{k}(\mathbf{h}) = \mathbf{f}(\mathbf{a} + \mathbf{h}) - \mathbf{b} = A\mathbf{h} + \mathbf{r}(\mathbf{h})$. Then
$$ \mathbf{g}(\mathbf{f}(\mathbf{a} + \mathbf{h})) = \mathbf{g}(\mathbf{b} + \mathbf{k}(\mathbf{h})) = \mathbf{g}(\mathbf{b}) + BA\mathbf{h} + B\mathbf{r}(\mathbf{h}) + \mathbf{s}(\mathbf{k}(\mathbf{h})) . $$
The map $BA$ is linear. So it remains to show that the last two terms, divided by $\lVert \mathbf{h} \rVert$, tend to 0.

For the first term, @eq:rn-operator-inequality gives $\lVert B\mathbf{r}(\mathbf{h}) \rVert \le \lVert B \rVert \, \lVert \mathbf{r}(\mathbf{h}) \rVert$, and $\lVert \mathbf{r}(\mathbf{h}) \rVert / \lVert \mathbf{h} \rVert \to 0$.

For the second term, choose $\delta_0 > 0$ with $\lVert \mathbf{r}(\mathbf{h}) \rVert \le \lVert \mathbf{h} \rVert$ for $\lVert \mathbf{h} \rVert < \delta_0$. For these $\mathbf{h}$,
$$ \lVert \mathbf{k}(\mathbf{h}) \rVert \le \lVert A \rVert \, \lVert \mathbf{h} \rVert + \lVert \mathbf{h} \rVert = (\lVert A \rVert + 1) \lVert \mathbf{h} \rVert . $$ {#eq:chain-k-bound}
Let $\varepsilon > 0$. There is an $\eta > 0$ with $\lVert \mathbf{s}(\mathbf{k}) \rVert \le \varepsilon \lVert \mathbf{k} \rVert$ for $\lVert \mathbf{k} \rVert < \eta$; for $\mathbf{k} = \mathbf{0}$ this holds since $\mathbf{s}(\mathbf{0}) = \mathbf{0}$. Let $\delta = \min(\delta_0, \eta / (\lVert A \rVert + 1))$. For $0 < \lVert \mathbf{h} \rVert < \delta$, @eq:chain-k-bound gives $\lVert \mathbf{k}(\mathbf{h}) \rVert < \eta$, and so
$$ \frac{\lVert \mathbf{s}(\mathbf{k}(\mathbf{h})) \rVert}{\lVert \mathbf{h} \rVert} \le \frac{\varepsilon \lVert \mathbf{k}(\mathbf{h}) \rVert}{\lVert \mathbf{h} \rVert} \le \varepsilon (\lVert A \rVert + 1) . $$
Since $\varepsilon$ is arbitrary, this quotient tends to 0. Thus $\mathbf{g} \circ \mathbf{f}$ is differentiable at $\mathbf{a}$ with derivative $BA$.
:::

::: lean thm:chain-rule-rn
:::

The vector $\mathbf{k}(\mathbf{h})$ can be $\mathbf{0}$ for some $\mathbf{h} \ne \mathbf{0}$, for example when $\mathbf{f}$ is constant along a line. A proof that divides by $\lVert \mathbf{k}(\mathbf{h}) \rVert$ fails at such $\mathbf{h}$. The proof above never divides by $\lVert \mathbf{k} \rVert$: it multiplies by it, in the bound $\lVert \mathbf{s}(\mathbf{k}) \rVert \le \varepsilon \lVert \mathbf{k} \rVert$, which holds at $\mathbf{k} = \mathbf{0}$ too. The proof in N1 meets the same difficulty in one variable.

The theorem asks for the total derivative of $\mathbf{g}$, not only for its partial derivatives. The next example shows that the formula fails without it.

::: example ex:chain-partials-not-enough (Partial derivatives are not enough)
Let $g(x, y) = x^2 y / (x^2 + y^2)$ for $(x, y) \ne (0, 0)$ and $g(0, 0) = 0$. Chapter 2 showed that $g$ is continuous, since $|g(x, y)| \le |y|$. On the two axes $g = 0$, so both partial derivatives at the origin are 0. Let $\boldsymbol{\gamma}(t) = (t, t)$. Then $g(\boldsymbol{\gamma}(t)) = t^3 / (2t^2) = t/2$ for $t \ne 0$, and $(g \circ \boldsymbol{\gamma})'(0) = 1/2$. A formula with the partial derivatives would give $\frac{\partial g}{\partial x}(0, 0) \cdot 1 + \frac{\partial g}{\partial y}(0, 0) \cdot 1 = 0$. So $g$ is not differentiable at the origin: if it were, @thm:chain-rule-rn would give $(g \circ \boldsymbol{\gamma})'(0) = Dg(\mathbf{0})\boldsymbol{\gamma}'(0) = 0$.
:::

The chain rule also gives the rules for sums and products from the derivatives of two simple maps. The map $s(u, v) = u + v$ is linear, so $Ds(u, v)(h, k) = h + k$. The product $p(u, v) = uv$ has $p(u + h, v + k) = uv + (vh + uk) + hk$, and $|hk| \le \lVert (h, k) \rVert^2$, so $Dp(u, v)(h, k) = vh + uk$.

::: proposition prop:chain-sum-product (Sums and products)
Let $f, g \colon U \to \mathbb{R}$ be differentiable at $\mathbf{a}$. Then $f + g$ and $fg$ are differentiable at $\mathbf{a}$, with
$$ \nabla(f + g)(\mathbf{a}) = \nabla f(\mathbf{a}) + \nabla g(\mathbf{a}), \qquad \nabla(fg)(\mathbf{a}) = g(\mathbf{a}) \nabla f(\mathbf{a}) + f(\mathbf{a}) \nabla g(\mathbf{a}) . $$
:::

::: proof
The map $\mathbf{F} = (f, g) \colon U \to \mathbb{R}^2$ is differentiable at $\mathbf{a}$, since its components are, and its Jacobian matrix has the rows $\nabla f(\mathbf{a})^{\mathsf T}$ and $\nabla g(\mathbf{a})^{\mathsf T}$. Now $f + g = s \circ \mathbf{F}$ and $fg = p \circ \mathbf{F}$, and @thm:chain-rule-rn gives the two formulas: the row of $s$ is $(1, 1)$ and the row of $p$ at $(f(\mathbf{a}), g(\mathbf{a}))$ is $(g(\mathbf{a}), f(\mathbf{a}))$.
:::

::: lean prop:chain-sum-product
:::

::: check chk:chain-rule
1. Let $\boldsymbol{\gamma}(t) = (t, t^2)$ and $g(x, y) = xy$. Compute $(g \circ \boldsymbol{\gamma})'(1)$ from $g(\boldsymbol{\gamma}(t)) = t^3$, and then with @thm:chain-rule-rn.
2. In the proof of @thm:chain-rule-rn, why does the bound $\lVert \mathbf{s}(\mathbf{k}) \rVert \le \varepsilon \lVert \mathbf{k} \rVert$ hold at $\mathbf{k} = \mathbf{0}$?
:::
