---
title: The classical form of the chain rule
---

Books of physics and engineering write the chain rule with names of quantities in place of names of maps. Let $z = f(x, y)$, where $x = x(s, t)$ and $y = y(s, t)$ depend on two other variables. Then $z$ depends on $s$ and $t$ too, and @eq:chain-entries reads
$$ \frac{\partial z}{\partial s} = \frac{\partial z}{\partial x} \frac{\partial x}{\partial s} + \frac{\partial z}{\partial y} \frac{\partial y}{\partial s}, \qquad \frac{\partial z}{\partial t} = \frac{\partial z}{\partial x} \frac{\partial x}{\partial t} + \frac{\partial z}{\partial y} \frac{\partial y}{\partial t} . $$ {#eq:chain-classical}
Here $\partial z / \partial x$ means $\frac{\partial f}{\partial x}$ at the point $(x(s, t), y(s, t))$, and $\partial z / \partial s$ means the partial derivative of the function $(s, t) \mapsto f(x(s, t), y(s, t))$. The tree of @fig:chain-tree gives a rule to remember @eq:chain-classical: to find $\partial z / \partial s$, follow each path from $z$ down to $s$, multiply the derivatives along the path, and add the products over the paths.

::: figure fig:chain-tree {fig=n2-chain-tree width=0.55}
The tree of the variables for $z = f(x, y)$ with $x = x(s, t)$ and $y = y(s, t)$. Each edge carries the partial derivative of the upper variable by the lower one. The two paths from $z$ to $s$, drawn in colour, give the two terms of $\partial z / \partial s$ in @eq:chain-classical.
:::

::: example ex:chain-classical-example (The tree with numbers)
Let $z = x^2 y$ with $x = s + t$ and $y = st$, at $(s, t) = (1, 2)$, where $x = 3$ and $y = 2$. Then $\partial z / \partial x = 2xy = 12$, $\partial z / \partial y = x^2 = 9$, $\partial x / \partial s = 1$ and $\partial y / \partial s = t = 2$. The two paths give
$$ \frac{\partial z}{\partial s} = 12 \cdot 1 + 9 \cdot 2 = 30 . $$
As a test, $z = (s + t)^2 st$, so $\partial z / \partial s = 2(s + t) st + (s + t)^2 t = 12 + 18 = 30$.
:::

The classical notation is short, but it can mislead. Let $w = f(x, t)$ with $x = x(t)$, so that $w$ depends on $t$ in two ways: directly, and through $x$. The tree has two paths from $w$ to $t$, and
$$ \frac{dw}{dt} = \frac{\partial f}{\partial x} \frac{dx}{dt} + \frac{\partial f}{\partial t} . $$
The two symbols $dw/dt$ and $\partial f / \partial t$ mean different things. For $f(x, t) = xt$ and $x = t$, the function $t \mapsto w$ is $t^2$, with $dw/dt = 2t$, while $\partial f / \partial t = x = t$. When a formula is unclear, write the maps with their arguments, as in @eq:chain-entries.

## Derivatives along curves

The most common use of the chain rule is @eq:chain-along-curve: the rate of change of $f$ along a curve $\boldsymbol{\gamma}$ is the dot product of the gradient with the velocity.

::: example ex:chain-ellipse-circle (A function on the unit circle)
Let $f(x, y) = x^2 + 2y^2$ and $\boldsymbol{\gamma}(t) = (\cos t, \sin t)$. Then $\varphi(t) = f(\boldsymbol{\gamma}(t)) = \cos^2 t + 2 \sin^2 t = 1 + \sin^2 t$, and $\varphi'(t) = 2 \sin t \cos t$. At $t = \pi/4$ this is 1. With the chain rule, the point is $\boldsymbol{\gamma}(\pi/4) = (\tfrac{\sqrt 2}{2}, \tfrac{\sqrt 2}{2})$, the gradient there is $\nabla f = (2x, 4y) = (\sqrt 2, 2\sqrt 2)$, and the velocity is $\boldsymbol{\gamma}'(\pi/4) = (-\tfrac{\sqrt 2}{2}, \tfrac{\sqrt 2}{2})$. Their dot product is $-1 + 2 = 1$. @fig:chain-curve, at the start of the chapter, shows both views.
:::

If the curve stays in a level set of $f$, then $f \circ \boldsymbol{\gamma}$ is constant and its derivative is 0. This proves the claim of Chapter 4 that the gradient is orthogonal to level sets.

::: proposition prop:chain-gradient-level-set (The gradient is orthogonal to level sets)
Let $f \colon U \to \mathbb{R}$ be differentiable, and let $\boldsymbol{\gamma} \colon I \to U$ be a differentiable curve with $f(\boldsymbol{\gamma}(t)) = c$ for all $t \in I$. Then $\nabla f(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t) = 0$ for all $t \in I$.
:::

::: proof
The function $t \mapsto f(\boldsymbol{\gamma}(t))$ is constant, so its derivative is 0. By @eq:chain-along-curve this derivative is $\nabla f(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t)$.
:::

::: lean prop:chain-gradient-level-set
:::

In @fig:chain-curve (a) the gradients of $f$ point across the ellipses, and the velocity of a curve along an ellipse would be orthogonal to them. Chapter 8 shows that near a point where $\nabla f \ne \mathbf{0}$, a level set in the plane is a curve, so such curves exist.

## Implicit differentiation

School calculus finds the slope of the circle $x^2 + y^2 = 1$ by differentiating the equation: $2x + 2y y' = 0$, so $y' = -x/y$. The chain rule explains this rule. Let $F \colon U \to \mathbb{R}$ be differentiable on an open set $U \subseteq \mathbb{R}^2$, and let $y = \phi(x)$ be a differentiable function on an interval with $F(x, \phi(x)) = 0$. The curve $\boldsymbol{\gamma}(x) = (x, \phi(x))$ has the velocity $(1, \phi'(x))$, and the derivative of $F(\boldsymbol{\gamma}(x)) = 0$ is
$$ \frac{\partial F}{\partial x} + \frac{\partial F}{\partial y} \, \phi'(x) = 0, \qquad \text{so} \qquad \phi'(x) = -\frac{\partial F / \partial x}{\partial F / \partial y} $$ {#eq:chain-implicit}
at each point where $\partial F / \partial y \ne 0$, with the partial derivatives at $(x, \phi(x))$. For $F = x^2 + y^2 - 1$ this is $-2x/(2y) = -x/y$. The rule assumes that $\phi$ exists and is differentiable. The implicit function theorem of Chapter 8 proves this near each point where $\partial F / \partial y \ne 0$.

::: check chk:chain-classical
1. Let $z = xy$ with $x = s^2$ and $y = s + t$. Find $\partial z / \partial s$ with the tree, and test it at $(s, t) = (1, 1)$.
2. Find the slope of the curve $x^3 + y^3 = 9$ at the point $(1, 2)$ with @eq:chain-implicit.
:::
