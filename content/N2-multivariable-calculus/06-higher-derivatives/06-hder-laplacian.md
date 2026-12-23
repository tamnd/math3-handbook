---
title: The Laplacian and harmonic functions
---

One combination of second partial derivatives appears all over physics: the sum of the second derivatives in the directions of the axes.

::: definition def:laplacian (The Laplacian)
Let $U \subseteq \mathbb{R}^n$ be open and let $f \colon U \to \mathbb{R}$ be of class $C^2$. The **Laplacian** of $f$ is the function
$$ \Delta f = \frac{\partial^2 f}{\partial x_1^2} + \dots + \frac{\partial^2 f}{\partial x_n^2} = \operatorname{tr} H_f . $$
:::

::: lean def:laplacian
:::

::: definition def:harmonic (Harmonic functions)
A function $u$ of class $C^2$ on an open set $U \subseteq \mathbb{R}^n$ is **harmonic** on $U$ when $\Delta u = 0$ on $U$.
:::

::: lean def:harmonic
:::

The equation $\Delta u = 0$ is Laplace's equation. It describes the temperature in a body that has reached equilibrium, the potential of the electric field in a region without charges, and the potential of gravity outside the masses that produce it.

::: example ex:hder-harmonic-examples (Harmonic functions)
1. Each affine function $a + \mathbf{b} \cdot \mathbf{x}$ is harmonic, since all its second derivatives are 0.
2. The functions $x^2 - y^2$ and $xy$ are harmonic on $\mathbb{R}^2$: for the first, $2 + (-2) = 0$. The function $x^2 + y^2$ is not, since its Laplacian is 4.
3. The function $e^x \cos y$ is harmonic on $\mathbb{R}^2$, since $u_{xx} = e^x \cos y$ and $u_{yy} = -e^x \cos y$.
4. In $\mathbb{R}^3 \setminus \{\mathbf{0}\}$ let $u = 1/r$ with $r = \lVert \mathbf{x} \rVert$. From $\partial_i r = x_i / r$ we get $\partial_i u = -x_i / r^3$ and $\partial_i \partial_i u = -1/r^3 + 3x_i^2 / r^5$. The sum over $i = 1, 2, 3$ is $-3/r^3 + 3r^2/r^5 = 0$. This is the potential of a point charge, or of a point mass.
:::

In the plane the Laplacian has a form in polar coordinates. @exr:chain-polar-laplacian derives it with the chain rule: if $v(r, \theta) = u(r\cos\theta, r\sin\theta)$, then
$$ \Delta u = v_{rr} + \frac{1}{r} v_r + \frac{1}{r^2} v_{\theta\theta} . $$ {#eq:hder-polar-laplacian}
For $v = r^m \cos m\theta$ with an integer $m \ge 1$ the right side is $\big( m(m - 1) + m - m^2 \big) r^{m-2} \cos m\theta = 0$. So $r^m \cos m\theta$ and, in the same way, $r^m \sin m\theta$ are harmonic. For $m = 2$ they are $x^2 - y^2$ and $2xy$.

## The average of the neighbours

What does $\Delta u = 0$ say about the values of $u$? Take a point $\mathbf{a}$ of the plane and a small step $h > 0$, and compare $u(\mathbf{a})$ with the average of its four neighbours $\mathbf{a} \pm h\mathbf{e}_1$ and $\mathbf{a} \pm h\mathbf{e}_2$ on a grid, as in @fig:hder-laplacian-stencil.

::: figure fig:hder-laplacian-stencil {fig=n2-laplacian-stencil width=0.5}
The five point stencil on a grid of step $h$. The value at the centre gets the weight $-4$ and each of the four neighbours the weight $1$; the weighted sum divided by $h^2$ approximates the Laplacian at the centre. For a harmonic function the value at the centre is close to the average of the four neighbours.
:::

::: proposition prop:hder-five-point (The five point formula) {lean="none: the proof needs Taylor's formula of order three along each axis, and it is long"}
Let $u$ be of class $C^4$ on an open set $U \subseteq \mathbb{R}^2$ that contains the square of centre $\mathbf{a}$ and half side $h$. Let $M$ bound $|u_{xxxx}|$ and $|u_{yyyy}|$ on this square. Then
$$ \Big| \frac{u(\mathbf{a} + h\mathbf{e}_1) + u(\mathbf{a} - h\mathbf{e}_1) + u(\mathbf{a} + h\mathbf{e}_2) + u(\mathbf{a} - h\mathbf{e}_2) - 4u(\mathbf{a})}{h^2} - \Delta u(\mathbf{a}) \Big| \le \frac{M h^2}{6} . $$
:::

::: proof
Let $g(t) = u(\mathbf{a} + t\mathbf{e}_1)$. By @thm:taylor-lagrange with $n = 3$ there are $\xi_1 \in (0, h)$ and $\xi_2 \in (-h, 0)$ with
$$ g(\pm h) = g(0) \pm g'(0) h + \tfrac12 g''(0) h^2 \pm \tfrac16 g'''(0) h^3 + \tfrac1{24} g''''(\xi_{1,2}) h^4 . $$
In the sum $g(h) + g(-h)$ the odd terms cancel, so
$$ g(h) + g(-h) - 2g(0) = h^2 g''(0) + \tfrac{1}{24} \big( g''''(\xi_1) + g''''(\xi_2) \big) h^4 . $$
Here $g''(0) = u_{xx}(\mathbf{a})$ and $|g''''| \le M$, so after division by $h^2$ the error is at most $M h^2 / 12$. The same holds in the direction $\mathbf{e}_2$ with $u_{yy}$. Add the two estimates.
:::

So for a harmonic function the value at the centre differs from the average of the four neighbours by at most $M h^4 / 24$. Harmonic functions are the functions that are, at each point and at each small scale, close to the average of their neighbours. This is the reason for their use as equilibrium states: a temperature that differed from the average around it would flow.

::: example ex:hder-stencil-numbers (The formula in numbers)
Let $u = e^x \cos y$, which is harmonic, and $\mathbf{a} = \mathbf{0}$. For $h = 0.1$ the quotient of @prop:hder-five-point is $0.0016667$, and for $h = 0.05$ it is $0.00041667$. Halving $h$ divides the error by 4, as the bound $M h^2 / 6$ predicts. In fact $e^h + e^{-h} - 2 = h^2 + h^4/12 + \dots$ and $2\cos h - 2 = -h^2 + h^4/12 - \dots$, so the quotient is $h^2/6$ up to terms of order $h^4$.
:::

## No maximum inside

A function that is the average of its neighbours cannot be larger than all of them. In the following form the argument is exact.

::: proposition prop:hder-no-interior-max (No interior maximum)
Let $U \subseteq \mathbb{R}^n$ be open and let $u$ be of class $C^2$ on $U$ with $\Delta u > 0$ on $U$. Then $u$ has no local maximum in $U$.
:::

::: proof
Suppose that $u$ has a local maximum at $\mathbf{a} \in U$. For each $i$, the function $g(t) = u(\mathbf{a} + t\mathbf{e}_i)$ of one variable has a local maximum at $t = 0$, so $g'(0) = 0$ (@thm:fermat-extremum). If $g''(0) > 0$, then $g$ has a strict local minimum at $0$ by @thm:second-derivative-test, so $g(t) > g(0)$ for all small $t \ne 0$, which contradicts the maximum. So $g''(0) = \partial_i \partial_i u(\mathbf{a}) \le 0$ for each $i$, and the sum gives $\Delta u(\mathbf{a}) \le 0$, against the hypothesis.
:::

::: lean prop:hder-no-interior-max
:::

A harmonic function has $\Delta u = 0$, not $\Delta u > 0$, so the proposition does not apply to it directly. But $u + \varepsilon \lVert \mathbf{x} \rVert^2$ has the Laplacian $2n\varepsilon > 0$, and with this trick @exr:hder-maximum-principle proves that a harmonic function on a bounded open set takes its maximum on the boundary. @fig:hder-harmonic shows an example.

::: figure fig:hder-harmonic {fig=n2-harmonic width=0.6}
The graph of the harmonic function $u = e^x \cos y$ over the disc of radius $1.5$. The boundary curve of the graph is drawn in colour. The largest value on the closed disc is $e^{1.5} \approx 4.48$, at the boundary point $(1.5, 0)$, and the smallest value is on the boundary too; no point inside is higher or lower than all of its neighbours.
:::

::: check chk:hder-laplacian
1. Which of $x^3 - 3xy^2$, $x^3 + y^3$ and $e^y \sin x$ are harmonic on $\mathbb{R}^2$?
2. Use @eq:hder-polar-laplacian to find all harmonic functions on $\mathbb{R}^2 \setminus \{\mathbf{0}\}$ that depend only on $r$.
:::
