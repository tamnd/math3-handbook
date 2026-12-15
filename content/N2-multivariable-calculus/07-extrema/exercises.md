---
title: Exercises
---

::: exercise exr:ext-critical-practice {level=1}
Find the critical points of each function, and classify each of them as a local minimum, a local maximum or a saddle point.

1. $f(x, y) = x^2 + xy + y^2 - 3y$.
2. $f(x, y) = x^3 + y^3 - 3xy$.
3. $f(x, y) = x^3 - 12x + y^2 + 4y$.
:::

::: exercise exr:ext-definiteness-practice {level=1}
Decide whether each symmetric matrix is positive definite, negative definite, indefinite or semidefinite.

1. $\begin{bmatrix} 3 & 1 \\ 1 & 2 \end{bmatrix}$
2. $\begin{bmatrix} -1 & 2 \\ 2 & -5 \end{bmatrix}$
3. $\begin{bmatrix} 1 & 3 \\ 3 & 4 \end{bmatrix}$
4. $\begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$
:::

::: exercise exr:ext-compact-practice {level=1}
1. Find the largest and the smallest value of $f(x, y) = x^2 + y^2 - 2x$ on the closed disc $x^2 + y^2 \le 4$, and the points where $f$ takes them.
2. Do the same for $f(x, y) = x + 2y$ on the closed unit disc.
:::

::: exercise exr:ext-convex-practice {level=1}
Which of these functions on $\mathbb{R}^2$ are convex, and which are strictly convex?

1. $x^2 + xy + y^2$.
2. $e^{x + y}$.
3. $x^2 - y^2$.
4. $\sqrt{x^2 + y^2}$.
:::

::: exercise exr:ext-descent-practice {level=1}
Let $f(x, y) = x^2 + 3y^2$.

1. Make two steps of gradient descent with the fixed step $t = 0.1$ from $(1, 1)$.
2. For which fixed steps $t > 0$ does the method converge to $(0, 0)$ from every start?
3. Which fixed step is best in the sense of @eq:ext-descent-rate, and what is the factor then?
:::

::: exercise exr:ext-triangle {level=2}
Let $T$ be the closed triangle with the corners $(0, 0)$, $(6, 0)$ and $(0, 6)$, and let $f(x, y) = xy(4 - x - y)$. Find the largest and the smallest value of $f$ on $T$, and the points where $f$ takes them.
:::

::: exercise exr:ext-two-by-two-from-general {level=2}
This exercise derives @prop:two-by-two-test from @thm:second-derivative-test-rn with eigenvalues, in place of the completed square of @prop:ext-two-by-two-forms.

1. Let $H = \begin{bmatrix} a & b \\ b & c \end{bmatrix}$ have the eigenvalues $\lambda_1$ and $\lambda_2$. Show that $\lambda_1 \lambda_2 = ac - b^2$ and $\lambda_1 + \lambda_2 = a + c$.
2. Let $D = ac - b^2 > 0$. Show that $a$ and $c$ have the same sign, and that both eigenvalues have this sign.
3. Deduce parts 1 to 3 of @prop:two-by-two-test.
:::

::: exercise exr:ext-degenerate {level=2}
Each function has a critical point at the origin with $D = 0$. Decide in each case whether the origin is a strict local minimum, a local minimum that is not strict, or a saddle point.

1. $x^2 y^2$.
2. $x^4 + y^4 - 4x^2$.
3. $(x + y)^2 + y^4$.
4. $x^3 + y^3$.
:::

::: exercise exr:ext-descent-quadratic {level=2}
Let $A$ be a symmetric positive definite $n \times n$ matrix, let $\mathbf{b} \in \mathbb{R}^n$, and let $f(\mathbf{x}) = \tfrac12 \mathbf{x}^{\mathsf T} A \mathbf{x} - \mathbf{b}^{\mathsf T}\mathbf{x}$, with the minimum point $\mathbf{x}^* = A^{-1}\mathbf{b}$.

1. Show that gradient descent with a fixed step $t$ satisfies $\mathbf{x}_{k+1} - \mathbf{x}^* = (I - tA)(\mathbf{x}_k - \mathbf{x}^*)$.
2. Deduce that the method converges from every start exactly when $0 < t < 2/\lambda_{\max}$.
3. Let $A = \operatorname{diag}(2, 8)$. Find the range of the steps that converge, the best step, and its factor. How many steps reduce the error by $10^{-6}$?
:::

::: exercise exr:ext-hessian-necessary {level=2}
Let $U \subseteq \mathbb{R}^n$ be open, let $f \colon U \to \mathbb{R}$ be of class $C^2$, and let $f$ have a local minimum at $\mathbf{a}$.

1. Show that $\nabla f(\mathbf{a}) = \mathbf{0}$ and that $H_f(\mathbf{a})$ is positive semidefinite. Use $\varphi(t) = f(\mathbf{a} + t\mathbf{h})$.
2. Show with $x^2 + y^3$ that the converse fails: a critical point with a positive semidefinite Hessian matrix need not be a local minimum.
:::

::: exercise exr:ext-distance-lines {level=2}
Let $L_1$ be the line of the points $t(1, 1, 0)$ and $L_2$ the line of the points $(1, 0, 0) + s(0, 1, 1)$ in $\mathbb{R}^3$, with $s, t \in \mathbb{R}$.

1. Find the least distance between a point of $L_1$ and a point of $L_2$, by minimizing the squared distance as a function of $(s, t)$.
2. Show that the segment between the two nearest points is orthogonal to both lines.
3. Explain why the critical point is a global minimum, without the second derivative test.
:::

::: exercise exr:ext-second-test-full {level=3}
This exercise proves parts 1 and 3 of @thm:second-derivative-test-rn again, with the Lagrange form of the remainder (@eq:hder-taylor-lagrange) in place of the Peano form. Let $f$, $\mathbf{a}$ and $H = H_f(\mathbf{a})$ be as in the theorem. For a matrix $B$ write $\lVert B \rVert_F = \big(\sum_{i,j} b_{ij}^2\big)^{1/2}$.

1. Show that $|\mathbf{h}^{\mathsf T} B \mathbf{h}| \le \lVert B \rVert_F \lVert \mathbf{h} \rVert^2$ for each $n \times n$ matrix $B$. Use @prop:operator-norm-bound and the Cauchy-Schwarz inequality.
2. Let $H$ be positive definite, with $m$ as in @lem:ext-definite-bound. Show that there is a $\delta > 0$ with $\mathbf{h}^{\mathsf T} H_f(\mathbf{c}) \mathbf{h} \ge \tfrac{m}{2} \lVert \mathbf{h} \rVert^2$ for all $\mathbf{h}$ and all $\mathbf{c} \in B(\mathbf{a}, \delta)$.
3. Deduce $f(\mathbf{a} + \mathbf{h}) - f(\mathbf{a}) \ge \tfrac{m}{4} \lVert \mathbf{h} \rVert^2$ for $\lVert \mathbf{h} \rVert < \delta$.
4. Let $H$ be indefinite, with $\mathbf{u}^{\mathsf T} H \mathbf{u} > 0$. Show in the same way, without the test of N1, that $f(\mathbf{a} + t\mathbf{u}) > f(\mathbf{a})$ for all small $t \ne 0$.
5. What does part 2 say about the Hessian matrix on the whole ball $B(\mathbf{a}, \delta)$? Conclude that $f$ is strictly convex on this ball.
:::

::: exercise exr:ext-least-squares-line {level=3}
Let the four points $(t_i, y_i)$ be $(0, 1)$, $(1, 2)$, $(2, 2)$ and $(3, 4)$.

1. Let $E(c, d) = \sum_{i=1}^{4} (c + dt_i - y_i)^2$. Write the equations $\partial E/\partial c = 0$ and $\partial E/\partial d = 0$, and show that they are the normal equations $A^{\mathsf T}A\mathbf{x} = A^{\mathsf T}\mathbf{y}$ of A1 for the matrix $A$ with the rows $(1, t_i)$.
2. Solve them, and find the least value of $E$.
3. Show with @prop:two-by-two-test that the critical point is a strict local minimum, and explain why it is the global minimum.
4. Check the result against the formulas of A1 for the regression line (@prop:regression-line).
:::

::: exercise exr:ext-one-critical-point {level=3}
Let $f(x, y) = x^2 + y^2(1 + x)^3$ on $\mathbb{R}^2$.

1. Show that the origin is the only critical point of $f$, and that it is a strict local minimum.
2. Show that the origin is not a global minimum.
3. Let $g \colon \mathbb{R} \to \mathbb{R}$ be differentiable, with exactly one critical point $c$, where $g$ has a strict local minimum. Show that $g(x) > g(c)$ for all $x \ne c$. So the situation of parts 1 and 2 cannot happen in one variable.
:::

::: exercise exr:ext-strongly-convex {level=3}
Let $f \colon \mathbb{R}^n \to \mathbb{R}$ be of class $C^2$, and let $m > 0$ with $\mathbf{h}^{\mathsf T} H_f(\mathbf{x}) \mathbf{h} \ge m \lVert \mathbf{h} \rVert^2$ for all $\mathbf{x}$ and $\mathbf{h}$.

1. Show that $f(\mathbf{y}) \ge f(\mathbf{x}) + \nabla f(\mathbf{x}) \cdot (\mathbf{y} - \mathbf{x}) + \tfrac{m}{2} \lVert \mathbf{y} - \mathbf{x} \rVert^2$ for all $\mathbf{x}$ and $\mathbf{y}$.
2. Show that $f$ is coercive, and that it has exactly one minimum point $\mathbf{x}^*$.
3. Show that $\lVert \mathbf{x} - \mathbf{x}^* \rVert \le \lVert \nabla f(\mathbf{x}) \rVert / m$ for each $\mathbf{x}$. So a small gradient means that $\mathbf{x}$ is near the minimum point.
4. The function $x^4 + y^4$ is strictly convex. Show that it has no such $m$, and that the bound of part 3 fails for it near the origin.
:::

::: exercise exr:ext-mountain-pass {level=4 source=courant1950}
Let $f \colon \mathbb{R}^n \to \mathbb{R}$ be of class $C^1$ and coercive, with strict local minima at two points $\mathbf{p} \ne \mathbf{q}$. Think of $f$ as the height of the ground. To walk from one valley to the other you must cross a ridge, and the lowest place to cross it is a mountain pass. This exercise shows that $f$ has a third critical point, at the height of the pass. Let $\Gamma$ be the set of the continuous paths $\boldsymbol{\gamma} \colon [0, 1] \to \mathbb{R}^n$ with $\boldsymbol{\gamma}(0) = \mathbf{p}$ and $\boldsymbol{\gamma}(1) = \mathbf{q}$, and put
$$ c = \inf_{\boldsymbol{\gamma} \in \Gamma} \ \max_{0 \le s \le 1} f\big(\boldsymbol{\gamma}(s)\big) . $$

1. Choose $r > 0$ with $r < \lVert \mathbf{q} - \mathbf{p} \rVert$ and $f(\mathbf{x}) > f(\mathbf{p})$ for $0 < \lVert \mathbf{x} - \mathbf{p} \rVert \le r$. Show that each path in $\Gamma$ meets the sphere $\lVert \mathbf{x} - \mathbf{p} \rVert = r$. Deduce that $c > \max\big(f(\mathbf{p}), f(\mathbf{q})\big)$.
2. Show that the set $K = \{\mathbf{x} : f(\mathbf{x}) \le c + 1\}$ is compact, and that each path with $\max f \circ \boldsymbol{\gamma} \le c + 1$ lies in $K$.
3. Suppose that $f$ has no critical point with the value $c$. Show that there are $\varepsilon > 0$ and $\alpha > 0$ with $\lVert \nabla f(\mathbf{x}) \rVert \ge \alpha$ whenever $|f(\mathbf{x}) - c| \le \varepsilon$. Use @thm:bolzano-weierstrass-rn.
4. Under the same assumption, deform a path with $\max f \circ \boldsymbol{\gamma} < c + \eta$ by the map $\mathbf{x} \mapsto \mathbf{x} - \tau \rho(\mathbf{x}) \nabla f(\mathbf{x})$. Here $\rho$ is continuous with values in $[0, 1]$, equal to 1 where $f \ge c - \varepsilon/2$ and to 0 where $f \le c - \varepsilon$, and $\tau, \eta > 0$ are small. Show that the new path lies in $\Gamma$ and has $\max f < c$. This contradicts the definition of $c$, so $f$ has a critical point with the value $c$, and it differs from $\mathbf{p}$ and $\mathbf{q}$.
5. Find the three critical points of $f(x, y) = (x^2 - 1)^2 + y^2$, the value $c$, and the kind of the third point.
:::

## Talk about it

- Fermat's rule in $\mathbb{R}^n$ comes from Fermat's rule in one variable along each axis. The second derivative test needs all directions at once. Where exactly does the proof use more than one direction?
- Peano's example has a strict minimum on each line through the origin, but no minimum. What does it teach you about checking a claim in several variables one line at a time?
- On a compact set you can find the extrema by comparing values, without the second derivative test. When is it still useful to classify the critical points?
- Gradient descent uses only the gradient. Why is it slow in a narrow valley, and what extra information would help it go straight to the bottom?
