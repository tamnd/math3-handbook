---
title: Taylor's formula of order two
---

The derivative gives the best affine approximation $f(\mathbf{a}) + \nabla f(\mathbf{a}) \cdot \mathbf{h}$ of $f(\mathbf{a} + \mathbf{h})$. The next step adds a quadratic term. The method is the one of @sec:chain-mvt: restrict $f$ to the segment from $\mathbf{a}$ to $\mathbf{a} + \mathbf{h}$, and use Taylor's theorem of N1 for the function of one variable that you get. @fig:hder-taylor-segment shows the idea for one function.

::: figure fig:hder-taylor-segment {fig=n2-taylor-segment width=0.95}
Taylor's formula along a segment, for $f(x, y) = e^x \cos y$, $\mathbf{a} = (0, 0)$ and $\mathbf{h} = (1, 0.8)$. (a) Level curves of $f$ and the segment from $\mathbf{a}$ to $\mathbf{a} + \mathbf{h}$. (b) The function $\varphi(t) = f(\mathbf{a} + t\mathbf{h})$ on $[0, 1]$ and its Taylor polynomial $\varphi(0) + \varphi'(0) t + \tfrac12 \varphi''(0) t^2 = 1 + t + 0.18 \, t^2$.
:::

Let $f$ be of class $C^2$ on an open set $U$, and let the segment $[\mathbf{a}, \mathbf{a} + \mathbf{h}]$ lie in $U$. Since $U$ is open, the function
$$ \varphi(t) = f(\mathbf{a} + t\mathbf{h}) $$
is defined on an open interval that contains $[0, 1]$. By the chain rule along a curve (@eq:chain-along-curve), with the velocity $\mathbf{h}$,
$$ \varphi'(t) = \nabla f(\mathbf{a} + t\mathbf{h}) \cdot \mathbf{h} = \sum_{i=1}^{n} h_i \, \partial_i f(\mathbf{a} + t\mathbf{h}) . $$
Each term is again a function of class $C^1$ along the segment, and the same rule gives
$$ \varphi''(t) = \sum_{i=1}^{n} h_i \sum_{j=1}^{n} h_j \, \partial_j \partial_i f(\mathbf{a} + t\mathbf{h}) = \mathbf{h}^{\mathsf T} H_f(\mathbf{a} + t\mathbf{h}) \, \mathbf{h} . $$ {#eq:hder-second-along-segment}
So the second derivative along a line is the quadratic form of the Hessian matrix, evaluated at the direction of the line. @fig:hder-taylor-segment shows $\varphi$ for one function and one segment.

::: theorem thm:taylor-second-order-rn (Taylor's formula of order two) {lean="none: Mathlib has Taylor's formula with an integral remainder, but not the form with a point c on the segment for a function of several variables"}
Let $U \subseteq \mathbb{R}^n$ be open, let $f \colon U \to \mathbb{R}$ be of class $C^2$, and let $\mathbf{a}, \mathbf{a} + \mathbf{h} \in U$ with $[\mathbf{a}, \mathbf{a} + \mathbf{h}] \subseteq U$.

1. There is a point $\mathbf{c}$ on the segment $[\mathbf{a}, \mathbf{a} + \mathbf{h}]$ with
$$ f(\mathbf{a} + \mathbf{h}) = f(\mathbf{a}) + \nabla f(\mathbf{a}) \cdot \mathbf{h} + \tfrac12 \, \mathbf{h}^{\mathsf T} H_f(\mathbf{c}) \, \mathbf{h} . $$ {#eq:hder-taylor-lagrange}
2. As $\mathbf{h} \to \mathbf{0}$,
$$ f(\mathbf{a} + \mathbf{h}) = f(\mathbf{a}) + \nabla f(\mathbf{a}) \cdot \mathbf{h} + \tfrac12 \, \mathbf{h}^{\mathsf T} H_f(\mathbf{a}) \, \mathbf{h} + o(\lVert \mathbf{h} \rVert^2) . $$ {#eq:hder-taylor-peano}
:::

::: proof
1. The function $\varphi$ is twice differentiable on an open interval that contains $[0, 1]$. By Taylor's theorem with the Lagrange remainder (@thm:taylor-lagrange) with $n = 1$, there is a $\tau \in (0, 1)$ with
$$ \varphi(1) = \varphi(0) + \varphi'(0) + \tfrac12 \varphi''(\tau) . $$
Here $\varphi(1) = f(\mathbf{a} + \mathbf{h})$, $\varphi(0) = f(\mathbf{a})$ and $\varphi'(0) = \nabla f(\mathbf{a}) \cdot \mathbf{h}$, and @eq:hder-second-along-segment gives $\varphi''(\tau) = \mathbf{h}^{\mathsf T} H_f(\mathbf{c}) \mathbf{h}$ with $\mathbf{c} = \mathbf{a} + \tau\mathbf{h}$.
2. Choose $r > 0$ with the ball $B(\mathbf{a}, r) \subseteq U$. For $\lVert \mathbf{h} \rVert < r$ the segment lies in the ball, which is convex, so part 1 applies. The difference between the two sides of @eq:hder-taylor-peano, without the term $o(\lVert \mathbf{h} \rVert^2)$, is
$$ R(\mathbf{h}) = \tfrac12 \, \mathbf{h}^{\mathsf T} \big( H_f(\mathbf{c}) - H_f(\mathbf{a}) \big) \mathbf{h} , $$
with $\mathbf{c}$ on the segment. By the Cauchy-Schwarz inequality and the operator norm (@eq:rn-operator-inequality),
$$ |R(\mathbf{h})| \le \tfrac12 \, \lVert H_f(\mathbf{c}) - H_f(\mathbf{a}) \rVert \, \lVert \mathbf{h} \rVert^2 . $$
The operator norm is at most the Frobenius norm (@eq:rn-frobenius-bound), the square root of the sum of the squares of the entries. Each entry of $H_f$ is continuous at $\mathbf{a}$, and $\lVert \mathbf{c} - \mathbf{a} \rVert \le \lVert \mathbf{h} \rVert$. So $\lVert H_f(\mathbf{c}) - H_f(\mathbf{a}) \rVert \to 0$ as $\mathbf{h} \to \mathbf{0}$, and $|R(\mathbf{h})| / \lVert \mathbf{h} \rVert^2 \to 0$.
:::

The polynomial of degree 2 in $\mathbf{h}$,
$$ T_2(\mathbf{h}) = f(\mathbf{a}) + \nabla f(\mathbf{a}) \cdot \mathbf{h} + \tfrac12 \, \mathbf{h}^{\mathsf T} H_f(\mathbf{a}) \, \mathbf{h} , $$
is the Taylor polynomial of order two of $f$ at $\mathbf{a}$. In two variables, with $\mathbf{h} = (h, k)$ and the symmetry $f_{xy} = f_{yx}$,
$$ T_2(h, k) = f + f_x h + f_y k + \tfrac12 \big( f_{xx} h^2 + 2 f_{xy} hk + f_{yy} k^2 \big) , $$ {#eq:hder-taylor-two-variables}
with all the derivatives at $\mathbf{a}$.

::: example ex:hder-taylor-exp-cos (A quadratic approximation)
Let $f(x, y) = e^x \cos y$ and $\mathbf{a} = (0, 0)$. Then $f = f_x = f_{xx} = 1$, $f_y = f_{xy} = 0$ and $f_{yy} = -1$ at the origin, so
$$ e^x \cos y \approx T_2(x, y) = 1 + x + \tfrac12 (x^2 - y^2) . $$
At $(0.1, 0.2)$ the function has the value $1.083141$ and the polynomial gives $1.085$. The error $0.0019$ is small next to $\lVert \mathbf{h} \rVert^2 = 0.05$, as part 2 of the theorem says. The affine approximation $1 + x = 1.1$ has the error $0.017$. @fig:hder-quadratic-approx shows the graph of $f$ and the graph of $T_2$ near the origin.
:::

::: figure fig:hder-quadratic-approx {fig=n2-quadratic-approx width=0.7}
The graph of $f(x, y) = e^x \cos y$ (solid) and the graph of its Taylor polynomial of order two at the origin, $1 + x + \tfrac12 (x^2 - y^2)$ (dashed), over the square $|x|, |y| \le 1$. The two surfaces touch to second order at the origin and move apart at the corners.
:::

The quadratic term decides the shape of the graph near a point where $\nabla f(\mathbf{a}) = \mathbf{0}$. There $f(\mathbf{a} + \mathbf{h}) - f(\mathbf{a})$ is $\tfrac12 \mathbf{h}^{\mathsf T} H_f(\mathbf{a}) \mathbf{h}$ up to an error of smaller order. If the quadratic form is positive for all $\mathbf{h} \ne \mathbf{0}$, the graph looks like a bowl; if it is negative, like a cap; if it takes both signs, like a saddle. @fig:hder-hessian-shapes shows the three shapes. Chapter 7 turns this picture into the second derivative test.

::: check chk:hder-taylor
1. Find the Taylor polynomial of order two of $f(x, y) = \sin(x + 2y)$ at the origin.
2. For $f(x, y) = x^2 y$, write $\varphi(t) = f(\mathbf{a} + t\mathbf{h})$ with $\mathbf{a} = (1, 1)$ and $\mathbf{h} = (1, 2)$, and check @eq:hder-second-along-segment at $t = 0$.
:::
