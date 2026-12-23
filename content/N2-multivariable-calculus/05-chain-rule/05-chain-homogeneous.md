---
title: Homogeneous functions and Euler's identity
---

Take $f(x, y) = x^3 - 3xy^2$ and double both variables. Each term has degree 3, so $f(2x, 2y) = 8 f(x, y)$, and for each $t > 0$ we get $f(tx, ty) = t^3 f(x, y)$. Now compute $x \, \partial f / \partial x + y \, \partial f / \partial y$:
$$ x(3x^2 - 3y^2) + y(-6xy) = 3x^3 - 9xy^2 = 3 f(x, y) . $$
The factor 3 is the degree again. This section shows that the two facts are one fact, seen through the chain rule.

A set $C \subseteq \mathbb{R}^n$ is a cone if $t\mathbf{x} \in C$ for all $\mathbf{x} \in C$ and all $t > 0$. Examples of open cones are $\mathbb{R}^n$, $\mathbb{R}^n \setminus \{\mathbf{0}\}$, and the open quadrant $\{x > 0, \ y > 0\}$.

::: definition def:homogeneous-function (Homogeneous function)
Let $C \subseteq \mathbb{R}^n$ be a cone and $k$ a real number. A function $f \colon C \to \mathbb{R}$ is **homogeneous** of degree $k$ if
$$ f(t\mathbf{x}) = t^k f(\mathbf{x}) \quad \text{for all } \mathbf{x} \in C \text{ and } t > 0 . $$
:::

::: lean def:homogeneous-function
:::

On each ray $\{t\mathbf{x} : t > 0\}$ a homogeneous function of degree $k$ is a multiple of $t^k$. So its values on the unit sphere fix it everywhere: $f(\mathbf{x}) = \lVert \mathbf{x} \rVert^k f(\mathbf{x} / \lVert \mathbf{x} \rVert)$ for $\mathbf{x} \ne \mathbf{0}$.

::: example ex:chain-homogeneous-examples (Homogeneous functions)
1. A polynomial whose terms all have degree $k$, such as $x^2 y + y^3$ or $x^3 - 3xy^2$, is homogeneous of degree $k$ on $\mathbb{R}^n$. Such a polynomial is a form of degree $k$; A1's quadratic forms are the case $k = 2$ (@def:quadratic-form).
2. The norm $\lVert \mathbf{x} \rVert$ is homogeneous of degree 1, and $1 / \lVert \mathbf{x} \rVert$, the potential of a point mass, is homogeneous of degree $-1$ on $\mathbb{R}^3 \setminus \{\mathbf{0}\}$.
3. The function $x/y$ on the half plane $y > 0$ is homogeneous of degree 0. It is constant on each ray from the origin.
4. In economics, the output of a firm with capital $K > 0$ and labour $L > 0$ is often modelled by $F(K, L) = K^{\alpha} L^{1 - \alpha}$ with $0 < \alpha < 1$, a Cobb-Douglas function. It is homogeneous of degree 1: twice the capital and twice the labour give twice the output.
:::

::: proposition prop:euler-homogeneous (Euler's identity)
Let $C \subseteq \mathbb{R}^n$ be an open cone and $f \colon C \to \mathbb{R}$ differentiable. Then $f$ is homogeneous of degree $k$ if and only if
$$ \mathbf{x} \cdot \nabla f(\mathbf{x}) = \sum_{i=1}^{n} x_i \frac{\partial f}{\partial x_i}(\mathbf{x}) = k f(\mathbf{x}) \quad \text{for all } \mathbf{x} \in C . $$ {#eq:chain-euler}
:::

::: proof
Fix $\mathbf{x} \in C$. The curve $t \mapsto t\mathbf{x}$ for $t > 0$ has the velocity $\mathbf{x}$, so by @eq:chain-along-curve
$$ \frac{d}{dt} f(t\mathbf{x}) = \nabla f(t\mathbf{x}) \cdot \mathbf{x} . $$
Suppose first that $f$ is homogeneous of degree $k$. Then $f(t\mathbf{x}) = t^k f(\mathbf{x})$, whose derivative by $t$ is $k t^{k-1} f(\mathbf{x})$. At $t = 1$ the two derivatives give @eq:chain-euler.

Conversely, suppose @eq:chain-euler. Let $\psi(t) = t^{-k} f(t\mathbf{x})$ for $t > 0$. By the product rule and @eq:chain-euler at the point $t\mathbf{x}$,
$$ \psi'(t) = -k t^{-k-1} f(t\mathbf{x}) + t^{-k} \, \nabla f(t\mathbf{x}) \cdot \mathbf{x} = t^{-k-1} \big( (t\mathbf{x}) \cdot \nabla f(t\mathbf{x}) - k f(t\mathbf{x}) \big) = 0 . $$
By @prop:zero-derivative-constant, $\psi$ is constant on $(0, \infty)$, so $\psi(t) = \psi(1) = f(\mathbf{x})$, that is, $f(t\mathbf{x}) = t^k f(\mathbf{x})$.
:::

::: lean prop:euler-homogeneous
:::

::: example ex:chain-cobb-douglas (Euler's identity in economics)
For $F(K, L) = K^{\alpha} L^{1 - \alpha}$ of degree 1, @eq:chain-euler reads
$$ K \frac{\partial F}{\partial K} + L \frac{\partial F}{\partial L} = F(K, L) . $$
The partial derivatives are the marginal products: the extra output from one more unit of capital or of labour. If each unit of capital earns its marginal product, and each unit of labour too, then the payments add up to the whole output. With $\alpha = 0.3$, capital receives $K \cdot 0.3 F / K = 0.3 F$ and labour receives $0.7 F$.
:::

The partial derivatives of a homogeneous function are homogeneous too, of one degree less. Differentiate $f(t\mathbf{x}) = t^k f(\mathbf{x})$ by $x_i$ with $t$ fixed. The chain rule gives a factor $t$ on the left, so $t \, \frac{\partial f}{\partial x_i}(t\mathbf{x}) = t^k \frac{\partial f}{\partial x_i}(\mathbf{x})$, and
$$ \frac{\partial f}{\partial x_i}(t\mathbf{x}) = t^{k-1} \frac{\partial f}{\partial x_i}(\mathbf{x}) . $$
For $f = \lVert \mathbf{x} \rVert$ of degree 1, the gradient $\mathbf{x} / \lVert \mathbf{x} \rVert$ has degree 0: it is the same unit vector along each ray.

::: check chk:chain-homogeneous
1. Of which degree is $f(x, y) = \sqrt{x^4 + y^4}$ homogeneous? Check @eq:chain-euler for it at $(1, 1)$.
2. A function of degree 0 on $\mathbb{R}^2 \setminus \{\mathbf{0}\}$ is constant on each ray. Why does @eq:chain-euler say that its gradient is orthogonal to $\mathbf{x}$?
:::
