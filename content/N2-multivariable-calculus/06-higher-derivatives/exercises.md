---
title: Exercises
---

::: exercise exr:hder-hessian-practice {level=1}
Find the Hessian matrix of each function at the given point.

1. $f(x, y) = x^2 y + y^3$ at $(1, 1)$.
2. $f(x, y) = \sin(xy)$ at $(0, 0)$.
3. $f(x, y, z) = xy + yz + zx$ at any point.
:::

::: exercise exr:hder-mixed-practice {level=1}
1. Let $f(x, y) = x e^{xy}$. Compute $f_{xy}$ and $f_{yx}$ and check that they agree.
2. Let $f(x, y) = x^3 y^4$. Compute $f_{xxy}$, $f_{xyx}$ and $f_{yxx}$. Which result of the chapter says that they agree?
:::

::: exercise exr:hder-taylor-practice {level=1}
Find the Taylor polynomial of order two of each function at the given point.

1. $f(x, y) = \cos x \cos y$ at $(0, 0)$.
2. $f(x, y) = \ln(1 + x + 2y)$ at $(0, 0)$.
3. $f(x, y) = x / y$ at $(1, 1)$. Write the result in $h = x - 1$ and $k = y - 1$, and check it from the product $(1 + h)(1 - k + k^2)$.
:::

::: exercise exr:hder-multi-index-practice {level=1}
1. Let $\alpha = (2, 0, 1)$ and $\mathbf{h} = (1, 2, 3)$. Find $|\alpha|$, $\alpha!$ and $\mathbf{h}^\alpha$, and compute $\partial^\alpha f$ for $f(x, y, z) = x^3 y z^2$.
2. How many multi-indices of order 3 are there in three variables? List them.
3. Expand $(h_1 + h_2 + h_3)^2$ with @eq:hder-multinomial.
:::

::: exercise exr:hder-laplacian-practice {level=1}
Compute the Laplacian of each function, and say which functions are harmonic.

1. $x^2 + y^2 + z^2$ on $\mathbb{R}^3$.
2. $x^4 - 6x^2 y^2 + y^4$ on $\mathbb{R}^2$.
3. $e^{ax} \sin(by)$ on $\mathbb{R}^2$, for real numbers $a$ and $b$.
:::

::: exercise exr:hder-second-counterexample {level=2}
Let $f(x, y) = \dfrac{x^3 y}{x^2 + y^2}$ for $(x, y) \ne (0, 0)$ and $f(0, 0) = 0$.

1. Compute $f_x$ and $f_y$ away from the origin and at the origin.
2. Show that $|f_x(x, y)| \le 3|y|$ and $|f_y(x, y)| \le |x|$, and deduce that $f$ is of class $C^1$ on $\mathbb{R}^2$.
3. Show that $f_{xy}(0, 0) = 0$ and $f_{yx}(0, 0) = 1$.
:::

::: exercise exr:hder-harmonic-examples {level=2}
1. Let $g$ be twice differentiable on $(0, \infty)$ and $u(\mathbf{x}) = g(\lVert \mathbf{x} \rVert)$ on $\mathbb{R}^n \setminus \{\mathbf{0}\}$. Show that $\Delta u = g''(r) + \dfrac{n - 1}{r} \, g'(r)$ with $r = \lVert \mathbf{x} \rVert$.
2. Deduce that $\ln(x^2 + y^2)$ is harmonic on $\mathbb{R}^2 \setminus \{\mathbf{0}\}$ and that $\lVert \mathbf{x} \rVert^{2 - n}$ is harmonic on $\mathbb{R}^n \setminus \{\mathbf{0}\}$ for $n \ge 3$.
3. Show that $\Delta(uv) = u \, \Delta v + 2 \nabla u \cdot \nabla v + v \, \Delta u$ for functions of class $C^2$. When is the product of two harmonic functions harmonic? Test your answer on $xy$ and on $x \cdot x$.
:::

::: exercise exr:hder-hessian-gradient {level=2}
1. Let $A$ be an $n \times n$ matrix, not necessarily symmetric, let $\mathbf{b} \in \mathbb{R}^n$, and let $f(\mathbf{x}) = \tfrac12 \mathbf{x}^{\mathsf T} A \mathbf{x} + \mathbf{b} \cdot \mathbf{x}$. Show that $\nabla f(\mathbf{x}) = \tfrac12 (A + A^{\mathsf T}) \mathbf{x} + \mathbf{b}$ and $H_f = \tfrac12 (A + A^{\mathsf T})$.
2. Let $f(\mathbf{x}) = \lVert \mathbf{x} \rVert$ on $\mathbb{R}^n \setminus \{\mathbf{0}\}$, and $\mathbf{u} = \mathbf{x} / \lVert \mathbf{x} \rVert$. Show that $H_f(\mathbf{x}) = \dfrac{1}{\lVert \mathbf{x} \rVert} (I - \mathbf{u} \mathbf{u}^{\mathsf T})$. Find $H_f(\mathbf{x}) \mathbf{u}$ and $H_f(\mathbf{x}) \mathbf{v}$ for $\mathbf{v} \perp \mathbf{u}$, and explain the two answers with the shape of the cone $z = \sqrt{x^2 + y^2}$.
:::

::: exercise exr:hder-taylor-error {level=2}
Let $f(x, y) = e^x \cos y$ and $T_2(x, y) = 1 + x + \tfrac12 (x^2 - y^2)$, the Taylor polynomial of @ex:hder-taylor-exp-cos.

1. Use @thm:taylor-higher-order-rn with $k = 2$ to show that $|f(x, y) - T_2(x, y)| \le \dfrac{e^{0.1}}{6} (|x| + |y|)^3$ on the square $|x|, |y| \le 0.1$.
2. Deduce the bound $0.00148$ on the square, and compare it with the value of $|f - T_2|$ at the corner $(0.1, 0.1)$.
:::

::: exercise exr:hder-stencil-error {level=2}
Let $u(x, y) = x^4 + y^4$ and $\mathbf{a} = \mathbf{0}$.

1. Compute the five point quotient of @prop:hder-five-point for each $h > 0$, and its error.
2. Show that the error equals the bound $M h^2 / 6$. So the constant $1/6$ of the proposition cannot be made smaller.
:::

::: exercise exr:hder-taylor-unique {level=3}
1. Let $P$ be a polynomial in $n$ variables of degree at most $k$ with $P(\mathbf{h}) = o(\lVert \mathbf{h} \rVert^k)$ as $\mathbf{h} \to \mathbf{0}$. Show that $P = 0$. (Write $P(t\mathbf{v})$ as a polynomial in $t$ for a fixed $\mathbf{v}$.)
2. Deduce: if $f$ is of class $C^k$ near $\mathbf{a}$ and $P$ is a polynomial of degree at most $k$ with $f(\mathbf{a} + \mathbf{h}) = P(\mathbf{h}) + o(\lVert \mathbf{h} \rVert^k)$, then $P$ is the Taylor polynomial of order $k$ of $f$ at $\mathbf{a}$.
3. Find the Taylor polynomial of order 3 of $e^x \sin y$ at the origin from the product of the two series of N1.
4. Let $f$ be of class $C^{k+1}$ on $\mathbb{R}^n$ with $\partial^\alpha f = 0$ for all $|\alpha| = k + 1$. Show that $f$ is a polynomial of degree at most $k$.
:::

::: exercise exr:hder-mean-value-property {level=3}
Let $u$ be harmonic and of class $C^3$ on an open set $U \subseteq \mathbb{R}^2$ that contains the closed disc of centre $\mathbf{a}$ and radius $R$. For $0 < r \le R$ let
$$ m(r) = \frac{1}{2\pi} \int_0^{2\pi} u(\mathbf{a} + r(\cos\theta, \sin\theta)) \, d\theta , $$
the average of $u$ on the circle of radius $r$.

1. Use @lem:tech-differentiate-under to show that $m$ is twice differentiable, and write $m'$ and $m''$ as integrals.
2. Use @eq:hder-polar-laplacian to show that $m''(r) + m'(r)/r = 0$, so that $r \, m'(r)$ is constant.
3. Show that $m'$ is bounded near 0, and deduce that $m(r) = u(\mathbf{a})$ for all $r$. A harmonic function equals its average on each circle.
:::

::: exercise exr:hder-mixed-zero {level=3}
1. Let $f$ be of class $C^2$ on $\mathbb{R}^2$ with $f_{xy} = 0$. Show that $f(x, y) = g(x) + h(y)$ for two functions $g$ and $h$ of one variable.
2. Let $c > 0$ and let $u(x, t)$ be of class $C^2$ on $\mathbb{R}^2$ with $u_{tt} = c^2 u_{xx}$, the wave equation. Let $w(\xi, \eta) = u\big(\tfrac12 (\xi + \eta), \tfrac{1}{2c} (\xi - \eta)\big)$. Show that $w_{\xi\eta} = 0$, and deduce that $u(x, t) = F(x + ct) + G(x - ct)$ for two functions $F$ and $G$ of one variable.
:::

::: exercise exr:hder-laplacian-rotation {level=3}
Let $u$ be of class $C^2$ on $\mathbb{R}^n$, let $Q$ be an orthogonal matrix, let $\mathbf{b} \in \mathbb{R}^n$, and let $v(\mathbf{x}) = u(Q\mathbf{x} + \mathbf{b})$.

1. Show that $H_v(\mathbf{x}) = Q^{\mathsf T} H_u(Q\mathbf{x} + \mathbf{b}) \, Q$.
2. Deduce that $\Delta v(\mathbf{x}) = \Delta u(Q\mathbf{x} + \mathbf{b})$. So the Laplacian does not see rotations and translations, and a rotated harmonic function is harmonic.
3. Show that the operator $u \mapsto u_{xx} + 2u_{yy}$ on $\mathbb{R}^2$ does not have this property.
:::

::: exercise exr:hder-maximum-principle {level=4 source=gauss1840}
Let $U \subseteq \mathbb{R}^n$ be open and bounded, let $\overline U$ be its closure and $\partial U$ its boundary. Let $u$ be continuous on $\overline U$, of class $C^2$ on $U$, and harmonic on $U$.

1. For $\varepsilon > 0$ let $v = u + \varepsilon \lVert \mathbf{x} \rVert^2$. Show that $v$ takes its maximum on $\overline U$ at a point of $\partial U$.
2. Let $\rho$ bound $\lVert \mathbf{x} \rVert$ on $\overline U$. Show that $\max_{\overline U} u \le \max_{\partial U} u + \varepsilon \rho^2$ for each $\varepsilon > 0$, and deduce the maximum principle $\max_{\overline U} u = \max_{\partial U} u$.
3. Show that $\min_{\overline U} u = \min_{\partial U} u$ too.
4. Two such functions have the same values on $\partial U$. Show that they are equal on $\overline U$. So the values on the boundary fix a harmonic function.
:::

## Talk about it

- The Hessian matrix is the Jacobian matrix of the gradient. What does each row of it tell you about the gradient field?
- Schwarz's theorem asks for continuity of the mixed partial derivatives. Peano's example has partial derivatives of the first order that are continuous. Why is this not enough?
- Taylor's formula in $\mathbb{R}^n$ comes from Taylor's formula in one variable along a segment. Which results of this chapter come from N1 in the same way, and which need more than one direction at a time?
- The five point formula turns the Laplacian into the difference between a value and the average of its neighbours. How does this picture explain that a harmonic function has no strict maximum inside its domain?
