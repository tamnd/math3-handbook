---
title: The gradient and the tangent plane
---

For a function $f \colon U \to \mathbb{R}$ with values in $\mathbb{R}$, the Jacobian matrix is a row of $n$ numbers. It is often better to read this row as a vector of $\mathbb{R}^n$, because then the derivative becomes a dot product, and the geometry of the dot product from A1 applies.

## The gradient

::: definition def:gradient (Gradient)
Let $f \colon U \to \mathbb{R}$ have all its partial derivatives at $\mathbf{a} \in U$. The **gradient** of $f$ at $\mathbf{a}$ is the vector
$$ \nabla f(\mathbf{a}) = \big( \partial_1 f(\mathbf{a}), \dots, \partial_n f(\mathbf{a}) \big) \in \mathbb{R}^n . $$ {#eq:tot-gradient}
:::

::: lean def:gradient
:::

The symbol $\nabla$ is read "nabla" or "del". When $f$ is differentiable at $\mathbf{a}$, @thm:jacobian-represents-derivative gives $Df(\mathbf{a})\mathbf{h} = \nabla f(\mathbf{a}) \cdot \mathbf{h}$, and @eq:tot-remainder becomes
$$ f(\mathbf{a} + \mathbf{h}) = f(\mathbf{a}) + \nabla f(\mathbf{a}) \cdot \mathbf{h} + \lVert \mathbf{h} \rVert \, \varepsilon(\mathbf{h}) , \qquad \varepsilon(\mathbf{h}) \to 0 . $$

::: proposition prop:directional-from-gradient (Directional derivatives from the gradient)
Let $f \colon U \to \mathbb{R}$ be differentiable at $\mathbf{a}$. Then for each $\mathbf{u} \in \mathbb{R}^n$
$$ D_{\mathbf{u}} f(\mathbf{a}) = \nabla f(\mathbf{a}) \cdot \mathbf{u} = \sum_{i=1}^n \partial_i f(\mathbf{a}) \, u_i . $$ {#eq:tot-directional-gradient}
:::

::: proof
By @prop:tot-directional-linear and @thm:jacobian-represents-derivative, $D_{\mathbf{u}} f(\mathbf{a}) = Df(\mathbf{a})\mathbf{u} = J_f(\mathbf{a})\mathbf{u}$. The product of the row $J_f(\mathbf{a})$ with the column $\mathbf{u}$ is the sum on the right.
:::

::: lean prop:directional-from-gradient
:::

For $f(x, y) = xy^2$ of @ex:tot-directional-example, the gradient is $(y^2, 2xy)$, which is $(4, 4)$ at $(1, 2)$. The function is a polynomial, so it is differentiable by @thm:c1-implies-differentiable. Then @eq:tot-directional-gradient gives $D_{\mathbf{u}} f(1, 2) = 4 \cdot \tfrac{3}{5} + 4 \cdot \tfrac{4}{5} = \tfrac{28}{5}$, the number we found from the definition. The proposition needs the differentiability of $f$. For the function $g$ of @ex:tot-all-directions the gradient at the origin is $(0, 0)$, while $D_{(1, 1)} g(0, 0) = 1$.

## The direction of steepest ascent

::: theorem thm:gradient-steepest (The gradient points uphill)
Let $f \colon U \to \mathbb{R}$ be differentiable at $\mathbf{a}$ with $\nabla f(\mathbf{a}) \ne \mathbf{0}$, and put $\mathbf{w} = \nabla f(\mathbf{a}) / \lVert \nabla f(\mathbf{a}) \rVert$. For each unit vector $\mathbf{u}$,
$$ -\lVert \nabla f(\mathbf{a}) \rVert \le D_{\mathbf{u}} f(\mathbf{a}) \le \lVert \nabla f(\mathbf{a}) \rVert . $$
The upper bound holds with equality only for $\mathbf{u} = \mathbf{w}$, and the lower bound only for $\mathbf{u} = -\mathbf{w}$. Also $D_{\mathbf{u}} f(\mathbf{a}) = 0$ if and only if $\mathbf{u}$ is orthogonal to $\nabla f(\mathbf{a})$.
:::

::: proof
By @prop:directional-from-gradient, $D_{\mathbf{u}} f(\mathbf{a}) = \nabla f(\mathbf{a}) \cdot \mathbf{u} = \lVert \nabla f(\mathbf{a}) \rVert \, (\mathbf{w} \cdot \mathbf{u})$. For unit vectors $\mathbf{u}$ and $\mathbf{w}$,
$$ \lVert \mathbf{u} - \mathbf{w} \rVert^2 = 2 - 2\,\mathbf{u} \cdot \mathbf{w} , \qquad \lVert \mathbf{u} + \mathbf{w} \rVert^2 = 2 + 2\,\mathbf{u} \cdot \mathbf{w} . $$
Both left sides are at least 0, so $-1 \le \mathbf{u} \cdot \mathbf{w} \le 1$. Equality on the right holds only when $\mathbf{u} - \mathbf{w} = \mathbf{0}$, and on the left only when $\mathbf{u} + \mathbf{w} = \mathbf{0}$. The last statement holds because $\lVert \nabla f(\mathbf{a}) \rVert \ne 0$.
:::

::: lean thm:gradient-steepest
:::

So the gradient points in the direction in which $f$ grows fastest, and its length is this fastest rate. The function decreases fastest in the opposite direction, and it does not change to first order across the gradient. A walker on a hill who wants to climb fast follows the gradient. A walker who wants to keep the height walks at right angles to it. @fig:tot-steepest-ascent shows the rates $D_{\mathbf{u}} f(\mathbf{a})$ for many directions.

::: figure fig:tot-steepest-ascent {fig=n2-steepest-ascent width=0.6}
The function $f(x, y) = x^2 + 2y^2$ at $\mathbf{a} = (1, 0.5)$, with $\nabla f(\mathbf{a}) = (2, 2)$, and its level curve through $\mathbf{a}$. From $\mathbf{a}$ an arrow of length $D_{\mathbf{u}} f(\mathbf{a})$ goes in the direction $\mathbf{u}$, for 15 unit vectors $\mathbf{u}$ with $D_{\mathbf{u}} f(\mathbf{a}) > 0$. The longest arrow is the gradient. The tips lie on the dashed circle with the diameter from $\mathbf{a}$ to $\mathbf{a} + \nabla f(\mathbf{a})$, because $\nabla f(\mathbf{a}) \cdot \mathbf{u}$ is the length of the projection of the gradient on $\mathbf{u}$.
:::

## Gradients and level sets

A level set $\{f = c\}$ of a function of two variables is a curve, as on a map of heights. Let $\boldsymbol{\gamma}$ be a curve in the level set with $\boldsymbol{\gamma}(0) = \mathbf{a}$. Then $f(\boldsymbol{\gamma}(t)) = c$ for each $t$, so the rate of change of $f$ along $\boldsymbol{\gamma}$ is zero. The chain rule of Chapter 5 turns this into
$$ \nabla f(\mathbf{a}) \cdot \boldsymbol{\gamma}'(0) = 0 , $$
and @exr:tot-gradient-level proves it now. So the gradient is orthogonal to the level set: it is orthogonal to the tangent vector of each curve in the level set. @fig:tot-gradient-field shows this for a whole family of level curves.

::: figure fig:tot-gradient-field {fig=n2-gradient-field width=0.75}
The level curves $x^2 + 2y^2 = c$ for $c = 0.25, 0.5, 1, 1.5, 2$, and the gradient $\nabla f = (2x, 4y)$ drawn at the points of a grid, scaled by 0.12. Each arrow crosses the level curves at a right angle and points toward larger values. The arrows are long where the level curves are close together.
:::

## The tangent plane

In N1 the tangent line of the graph of $f$ at $a$ is the graph of the linear approximation $x \mapsto f(a) + f'(a)(x - a)$. For a function of two variables the graph is a surface in $\mathbb{R}^3$, and its linear approximation has a plane as its graph.

::: definition def:tangent-plane (Tangent plane)
Let $f \colon U \to \mathbb{R}$, with $U \subseteq \mathbb{R}^2$, be differentiable at $(a, b)$. The **tangent plane** of the graph $z = f(x, y)$ at the point $(a, b, f(a, b))$ is the plane
$$ z = f(a, b) + f_x(a, b)(x - a) + f_y(a, b)(y - b) . $$ {#eq:tot-tangent-plane}
:::

::: lean def:tangent-plane
:::

The plane contains the point $(a, b, f(a, b))$ of the graph and has the normal vector $(f_x(a, b), \, f_y(a, b), \, -1)$. It contains the tangent lines of the two cut curves of @fig:tot-partial-slices, since its slopes in the directions $x$ and $y$ are $f_x$ and $f_y$. More generally its slope in each direction $\mathbf{u}$ is $D_{\mathbf{u}} f(a, b)$, by @prop:directional-from-gradient. By @def:total-derivative, the vertical distance from the graph to the plane is small compared with the distance $\lVert (x - a, y - b) \rVert$. By @thm:total-derivative-unique, no other plane through the point has this property. @fig:tot-tangent-plane shows a tangent plane.

For $f \colon U \to \mathbb{R}$ with $U \subseteq \mathbb{R}^n$, the graph of $\mathbf{x} \mapsto f(\mathbf{a}) + \nabla f(\mathbf{a}) \cdot (\mathbf{x} - \mathbf{a})$ is a hyperplane in $\mathbb{R}^{n+1}$ in the sense of @def:hyperplane. It is the tangent hyperplane of the graph of $f$.

::: example ex:tot-tangent-plane-sphere (The tangent plane of a sphere)
Let $f(x, y) = \sqrt{9 - x^2 - y^2}$ on the open disc $x^2 + y^2 < 9$. Its graph is the upper half of the sphere of radius 3 around the origin. At $(1, 2)$ we get $f = 2$, $f_x = -x/f = -1/2$ and $f_y = -y/f = -1$. The tangent plane is
$$ z = 2 - \tfrac{1}{2}(x - 1) - (y - 2) , \qquad \text{or} \qquad x + 2y + 2z = 9 . $$
Its normal vector $(1, 2, 2)$ points along the radius to the point $(1, 2, 2)$. So the tangent plane of the sphere is orthogonal to the radius, as in elementary geometry.
:::

::: check chk:tot-gradient
Let $f(x, y) = x^2 + 2y^2$. At the point $(1, 0.5)$, find the direction of steepest ascent and the largest rate of change. Then find the tangent plane of the graph of $f$ at the point above $(1, 0.5)$.
:::
