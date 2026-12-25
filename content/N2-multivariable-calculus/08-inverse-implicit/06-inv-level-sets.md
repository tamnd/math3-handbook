---
title: Level sets and tangent spaces
---

A level set $\{\mathbf{x} : \mathbf{F}(\mathbf{x}) = \mathbf{c}\}$ can be a smooth surface, like a sphere, or it can have corners and crossings, like a cone at its apex or a figure eight at its centre. The implicit function theorem tells the good points from the bad ones: at a point where the Jacobian matrix has full rank, the level set is a graph, and its tangent directions form a subspace. Chapter 9 uses these facts to find extrema on level sets.

## Regular values

::: definition def:regular-value (Regular point and regular value)
Let $U \subseteq \mathbb{R}^n$ be open, and let $\mathbf{F} \colon U \to \mathbb{R}^m$ be of class $C^1$ with $m \le n$. A point $\mathbf{x}$ of $U$ is a **regular point** of $\mathbf{F}$ when the matrix $D\mathbf{F}(\mathbf{x})$ has rank $m$. A vector $\mathbf{c}$ of $\mathbb{R}^m$ is a **regular value** of $\mathbf{F}$ when every point $\mathbf{x}$ of $U$ with $\mathbf{F}(\mathbf{x}) = \mathbf{c}$ is a regular point. When $\mathbf{F}(\mathbf{a}) = \mathbf{c}$ and $\mathbf{a}$ is a regular point, we say that $\mathbf{c}$ is a regular value near $\mathbf{a}$.
:::

::: lean def:regular-value
:::

The rank $m$ is the largest possible rank of an $m \times n$ matrix. It means that the $m$ rows of $D\mathbf{F}(\mathbf{x})$, the gradients of the components $F_1, \dots, F_m$, are linearly independent. For one function, $m = 1$, a point is regular when $\nabla F(\mathbf{x}) \ne \mathbf{0}$, so the points that are not regular are the critical points of Chapter 7 (@def:critical-point). A value that $\mathbf{F}$ does not take is a regular value, since there is nothing to check.

The words "regular value near $\mathbf{a}$" are justified by continuity. If $D\mathbf{F}(\mathbf{a})$ has rank $m$, then some $m$ of its columns form a matrix with a nonzero determinant. This determinant is a polynomial in the entries of $D\mathbf{F}(\mathbf{x})$ (@thm:det-formula), so it is a continuous function of $\mathbf{x}$, and it stays nonzero on a ball around $\mathbf{a}$. So all the points near $\mathbf{a}$ are regular points too.

::: corollary cor:inv-level-set-graph (Level sets near regular points) {lean="none: the statement chooses m of the n coordinates and puts them last, and this library states the implicit function theorem only for a given split of the coordinates"}
Let $U \subseteq \mathbb{R}^n$ be open, let $\mathbf{F} \colon U \to \mathbb{R}^m$ be of class $C^1$ with $m < n$, and let $\mathbf{a}$ be a regular point of $\mathbf{F}$ with $\mathbf{F}(\mathbf{a}) = \mathbf{c}$. Let $S = \{\mathbf{x} \in U : \mathbf{F}(\mathbf{x}) = \mathbf{c}\}$. Then there are $m$ of the coordinates and an open set $W$ with $\mathbf{a} \in W$ such that the points of $S$ in $W$ form the graph of a $C^1$ map. This map gives these $m$ coordinates as functions of the other $n - m$.
:::

::: proof
The matrix $D\mathbf{F}(\mathbf{a})$ has $m$ linearly independent columns. The square matrix of these columns is invertible. Renumber the coordinates so that these columns come last, and apply @thm:implicit-function.
:::

So near a regular point, the level set looks like a piece of $\mathbb{R}^{n-m}$, bent in space: a curve when $n - m = 1$, a surface when $n - m = 2$.

## The tangent space

What are the directions in which you can leave a point $\mathbf{a}$ of a level set $S$ and stay in $S$? A curve in $S$ through $\mathbf{a}$ has a velocity at $\mathbf{a}$, and we collect these velocities.

::: definition def:tangent-space-level-set (Tangent space of a level set)
Let $S$ be a set of $\mathbb{R}^n$, and let $\mathbf{a} \in S$. A vector $\mathbf{v}$ of $\mathbb{R}^n$ is a tangent vector of $S$ at $\mathbf{a}$ when there are a $\delta > 0$ and a curve $\boldsymbol{\gamma} \colon (-\delta, \delta) \to \mathbb{R}^n$ of class $C^1$ with values in $S$, $\boldsymbol{\gamma}(0) = \mathbf{a}$ and $\boldsymbol{\gamma}'(0) = \mathbf{v}$. The set of the tangent vectors of $S$ at $\mathbf{a}$ is the **tangent space** of $S$ at $\mathbf{a}$, written $T_{\mathbf{a}}S$.
:::

::: lean def:tangent-space-level-set
:::

The zero vector is always a tangent vector: take the constant curve. For a level set at a regular point, the tangent space is a subspace, and the Jacobian matrix describes it.

::: proposition prop:tangent-space-kernel (The tangent space is a kernel)
Let $U \subseteq \mathbb{R}^n$ be open, let $\mathbf{F} \colon U \to \mathbb{R}^m$ be of class $C^1$ with $m < n$, let $S = \{\mathbf{x} \in U : \mathbf{F}(\mathbf{x}) = \mathbf{c}\}$, and let $\mathbf{a}$ be a point of $S$ that is a regular point of $\mathbf{F}$. Then
$$ T_{\mathbf{a}}S = \ker D\mathbf{F}(\mathbf{a}) = \{ \mathbf{v} \in \mathbb{R}^n : D\mathbf{F}(\mathbf{a})\mathbf{v} = \mathbf{0} \} . $$ {#eq:inv-tangent-kernel}
In particular $T_{\mathbf{a}}S$ is a subspace of $\mathbb{R}^n$ of dimension $n - m$.
:::

::: proof
Let $\mathbf{v}$ be a tangent vector, with the curve $\boldsymbol{\gamma}$. Then $\mathbf{F}(\boldsymbol{\gamma}(t)) = \mathbf{c}$ for $|t| < \delta$. Differentiate at $t = 0$ by the chain rule (@thm:chain-rule-rn): $D\mathbf{F}(\mathbf{a})\boldsymbol{\gamma}'(0) = \mathbf{0}$. So $\mathbf{v}$ lies in the kernel.

Conversely, let $D\mathbf{F}(\mathbf{a})\mathbf{v} = \mathbf{0}$. Renumber the coordinates as in @cor:inv-level-set-graph, so that $D\mathbf{F}(\mathbf{a}) = \begin{bmatrix} A & B \end{bmatrix}$ with $B$ invertible, $\mathbf{a} = (\mathbf{b}, \mathbf{a}_2)$, and write $\mathbf{v} = (\mathbf{p}, \mathbf{q})$ in the same way. Then $A\mathbf{p} + B\mathbf{q} = \mathbf{0}$, so $\mathbf{q} = -B^{-1}A\mathbf{p}$. Take $V$, $W$ and $\boldsymbol{\varphi}$ from @thm:implicit-function. Since $V$ is open, there is a $\delta > 0$ with $\mathbf{b} + t\mathbf{p} \in V$ for $|t| < \delta$. Put
$$ \boldsymbol{\gamma}(t) = \big(\mathbf{b} + t\mathbf{p}, \ \boldsymbol{\varphi}(\mathbf{b} + t\mathbf{p})\big) . $$
This curve lies in $S$ by @eq:inv-implicit-graph, it is of class $C^1$, $\boldsymbol{\gamma}(0) = \mathbf{a}$, and by the chain rule and @eq:inv-implicit-jacobian
$$ \boldsymbol{\gamma}'(0) = \big(\mathbf{p}, \ D\boldsymbol{\varphi}(\mathbf{b})\mathbf{p}\big) = (\mathbf{p}, \ -B^{-1}A\mathbf{p}) = (\mathbf{p}, \mathbf{q}) = \mathbf{v} . $$
So $\mathbf{v}$ is a tangent vector. Renumbering the coordinates does not change the argument, since it permutes the coordinates of $\mathbf{v}$ and the columns of $D\mathbf{F}(\mathbf{a})$ in the same way.

The kernel of an $m \times n$ matrix of rank $m$ has the dimension $n - m$, by the rank-nullity theorem (@thm:rank-nullity-maps).
:::

::: lean prop:tangent-space-kernel
:::

The kernel consists of the vectors that are orthogonal to all the rows of $D\mathbf{F}(\mathbf{a})$, that is, to the gradients $\nabla F_1(\mathbf{a}), \dots, \nabla F_m(\mathbf{a})$. For one equation, $T_{\mathbf{a}}S$ is the plane orthogonal to $\nabla F(\mathbf{a})$, as in Chapter 5 (@prop:chain-gradient-level-set). The set $\mathbf{a} + T_{\mathbf{a}}S$ is the tangent plane, or the tangent line when $n - m = 1$. When $S$ is the graph of a function of two variables, this is the tangent plane of Chapter 4 (@def:tangent-plane).

## Examples

::: example ex:inv-ellipsoid (An ellipsoid)
Let $F(x, y, z) = x^2 + 2y^2 + 3z^2$. Its gradient $(2x, 4y, 6z)$ is zero only at the origin, where $F = 0$. So every value $c \ne 0$ is a regular value, and for $c > 0$ the level set is an ellipsoid. Take $c = 6$ and $\mathbf{a} = (1, 1, 1)$. Then $\nabla F(\mathbf{a}) = (2, 4, 6)$, and
$$ T_{\mathbf{a}}S = \{ \mathbf{v} : 2v_1 + 4v_2 + 6v_3 = 0 \} = \{ \mathbf{v} : v_1 + 2v_2 + 3v_3 = 0 \} . $$
The tangent plane $\mathbf{a} + T_{\mathbf{a}}S$ is $x + 2y + 3z = 6$, as in @fig:inv-level-surface. Since $F_z(\mathbf{a}) = 6 \ne 0$, near $\mathbf{a}$ the ellipsoid is the graph $z = \varphi(x, y)$, here $\varphi(x, y) = \sqrt{(6 - x^2 - 2y^2)/3}$, and
$$ \frac{\partial \varphi}{\partial x}(1, 1) = -\frac{F_x}{F_z} = -\frac13, \qquad \frac{\partial \varphi}{\partial y}(1, 1) = -\frac{F_y}{F_z} = -\frac23 . $$
The tangent plane of the graph, $z = 1 - \tfrac13(x - 1) - \tfrac23(y - 1)$, is the same plane.
:::

::: figure fig:inv-level-surface {fig=n2-level-surface width=0.6}
The ellipsoid $x^2 + 2y^2 + 3z^2 = 6$, a level set of a regular value. At $\mathbf{a} = (1, 1, 1)$ the gradient $(2, 4, 6)$ is normal to the surface, and the tangent plane $x + 2y + 3z = 6$ touches it.
:::

::: example ex:inv-lemniscate (A figure eight)
Let $F(x, y) = (x^2 + y^2)^2 - 2(x^2 - y^2)$. Its gradient is
$$ \nabla F(x, y) = \big( 4x(x^2 + y^2 - 1), \ 4y(x^2 + y^2 + 1) \big) . $$
The second component is zero only for $y = 0$, and then the first is zero for $x = 0$ and $x = \pm 1$. So the critical points are $(0, 0)$, with $F = 0$, and $(\pm 1, 0)$, with $F = -1$. Every value $c$ other than $0$ and $-1$ is regular. @fig:inv-figure-eight shows the level sets. For $c = -0.6$ the level set is two ovals, and for $c = 0.6$ it is one closed curve. Both are smooth curves, with a tangent line at each point.

The level set $F = 0$ is the lemniscate of Bernoulli, a figure eight. Near the origin $F(x, y) = -2(x^2 - y^2) + (x^2 + y^2)^2$, and the curve looks like the two lines $y = \pm x$. It is not a graph over either axis near $(0, 0)$. The velocities of curves through the origin in it include $(1, 1)$ and $(1, -1)$, but not their sum $(2, 0)$. Indeed, for a $C^1$ curve $\boldsymbol{\gamma}$ in the lemniscate with $\boldsymbol{\gamma}(0) = \mathbf{0}$ and $\boldsymbol{\gamma}'(0) = \mathbf{v}$, divide $F(\boldsymbol{\gamma}(t)) = 0$ by $t^2$ and let $t \to 0$. This gives $v_1^2 = v_2^2$. So the tangent vectors at the origin do not form a subspace. The level set $F = -1$ consists of the two points $(\pm 1, 0)$, which is not a curve at all.
:::

::: figure fig:inv-figure-eight {fig=n2-figure-eight width=0.75}
Level curves of $F(x, y) = (x^2 + y^2)^2 - 2(x^2 - y^2)$. The level $0$ is the lemniscate, which crosses itself at the critical point $(0, 0)$. The regular levels $-0.6$ (two ovals around the minimum points $(\pm 1, 0)$) and $0.6$ (one curve) are smooth curves.
:::

::: example ex:inv-cone (A cone)
The level set $x^2 + y^2 - z^2 = 0$ is a double cone. The gradient $(2x, 2y, -2z)$ is zero at the apex $\mathbf{0}$, so $0$ is not a regular value. Each line $t\mathbf{v}$ with $v_1^2 + v_2^2 = v_3^2$ lies in the cone, so each such $\mathbf{v}$ is a tangent vector at the apex. Other vectors are not: a $C^1$ curve in the cone with $\boldsymbol{\gamma}(0) = \mathbf{0}$ satisfies $\gamma_1(t)^2 + \gamma_2(t)^2 = \gamma_3(t)^2$, and dividing by $t^2$ and letting $t \to 0$ gives $v_1^2 + v_2^2 = v_3^2$. So the tangent vectors at the apex form the cone itself, which is not a subspace. At every other point of the cone the gradient is not zero, and the cone is a smooth surface there.
:::

::: check chk:inv-level-sets
1. Find the critical values of $F(x, y) = x^3 - 3x - y^2$. For which $c$ is the level set $F = c$ a smooth curve at each of its points?
2. Let $\mathbf{F}(x, y, z) = (x^2 + y^2 - z^2, \ z)$. Show that $(0, \sqrt2)$ is a regular value of $\mathbf{F}$, and find the tangent space of the level set $\mathbf{F} = (0, \sqrt2)$ at $(1, 1, \sqrt2)$.
:::
