---
title: The implicit function theorem in general
---

A system of $m$ equations in $n$ unknowns, with $m < n$, usually leaves $n - m$ unknowns free and fixes the other $m$. For a linear system $A\mathbf{u} + B\mathbf{w} = \mathbf{c}$ with $\mathbf{u}$ in $\mathbb{R}^{n-m}$, $\mathbf{w}$ in $\mathbb{R}^m$ and an invertible $m \times m$ matrix $B$, this is exact: for each $\mathbf{u}$ there is one $\mathbf{w}$, namely $\mathbf{w} = B^{-1}(\mathbf{c} - A\mathbf{u})$. The implicit function theorem says that a nonlinear system behaves in the same way near a point, when the block $B$ of its Jacobian matrix is invertible.

## Notation

Let $U \subseteq \mathbb{R}^n$ be open, and let $\mathbf{F} \colon U \to \mathbb{R}^m$ with $1 \le m < n$. We split each point of $\mathbb{R}^n$ as $\mathbf{x} = (\mathbf{u}, \mathbf{w})$, with the first $n - m$ coordinates in $\mathbf{u}$ and the last $m$ coordinates in $\mathbf{w}$. The Jacobian matrix of $\mathbf{F}$ at a point splits in the same way into two blocks,
$$ D\mathbf{F}(\mathbf{x}) = \begin{bmatrix} A(\mathbf{x}) & B(\mathbf{x}) \end{bmatrix} , $$
where $A(\mathbf{x})$ is the $m \times (n - m)$ matrix of the partial derivatives by the coordinates of $\mathbf{u}$, and $B(\mathbf{x})$ is the $m \times m$ matrix of the partial derivatives by the coordinates of $\mathbf{w}$. For $m = 1$ and $n = 2$, $A = F_x$ and $B = F_y$, and the condition $B \ne 0$ is the condition $F_y \ne 0$ of @thm:implicit-function-two-variables.

## The theorem

::: theorem thm:implicit-function (Implicit function theorem)
Let $U \subseteq \mathbb{R}^n$ be open, let $\mathbf{F} \colon U \to \mathbb{R}^m$ be of class $C^1$ with $1 \le m < n$, let $\mathbf{a} = (\mathbf{b}, \mathbf{a}_2)$ be a point of $U$, and let $\mathbf{c} = \mathbf{F}(\mathbf{a})$. Write $D\mathbf{F}(\mathbf{a}) = \begin{bmatrix} A & B \end{bmatrix}$ as above, and suppose that the $m \times m$ matrix $B$ is invertible. Then there are an open set $V$ of $\mathbb{R}^{n-m}$ with $\mathbf{b} \in V$, an open set $W \subseteq U$ with $\mathbf{a} \in W$, and a map $\boldsymbol{\varphi} \colon V \to \mathbb{R}^m$ of class $C^1$ with $\boldsymbol{\varphi}(\mathbf{b}) = \mathbf{a}_2$, such that
$$ \{ \mathbf{x} \in W : \mathbf{F}(\mathbf{x}) = \mathbf{c} \} = \{ (\mathbf{u}, \boldsymbol{\varphi}(\mathbf{u})) : \mathbf{u} \in V \} . $$ {#eq:inv-implicit-graph}
For each $\mathbf{u}$ in $V$ the block $B(\mathbf{u}, \boldsymbol{\varphi}(\mathbf{u}))$ is invertible, and
$$ D\boldsymbol{\varphi}(\mathbf{u}) = -B\big(\mathbf{u}, \boldsymbol{\varphi}(\mathbf{u})\big)^{-1} A\big(\mathbf{u}, \boldsymbol{\varphi}(\mathbf{u})\big) , \qquad \text{in particular} \qquad D\boldsymbol{\varphi}(\mathbf{b}) = -B^{-1} A . $$ {#eq:inv-implicit-jacobian}
If $\mathbf{F}$ is of class $C^k$, then $\boldsymbol{\varphi}$ is of class $C^k$.
:::

::: lean thm:implicit-function
:::

The idea of the proof is to add $n - m$ equations to the system, so that it has as many equations as unknowns, and then to use the inverse function theorem. The added equations say that $\mathbf{u}$ stays as it is.

::: proof
Define $\mathbf{G} \colon U \to \mathbb{R}^n$ by $\mathbf{G}(\mathbf{u}, \mathbf{w}) = \big(\mathbf{u}, \mathbf{F}(\mathbf{u}, \mathbf{w})\big)$. It is of class $C^1$, and its Jacobian matrix has the block form
$$ D\mathbf{G}(\mathbf{x}) = \begin{bmatrix} I & 0 \\ A(\mathbf{x}) & B(\mathbf{x}) \end{bmatrix} , $$
with the $(n - m) \times (n - m)$ identity matrix $I$ in the upper left corner.

*The matrix $D\mathbf{G}(\mathbf{x})$ is invertible exactly when $B(\mathbf{x})$ is.* We have $D\mathbf{G}(\mathbf{x})(\mathbf{p}, \mathbf{q}) = \big(\mathbf{p}, A(\mathbf{x})\mathbf{p} + B(\mathbf{x})\mathbf{q}\big)$. If $B(\mathbf{x})$ is invertible and this is zero, then $\mathbf{p} = \mathbf{0}$, so $B(\mathbf{x})\mathbf{q} = \mathbf{0}$ and $\mathbf{q} = \mathbf{0}$. If $B(\mathbf{x})\mathbf{q} = \mathbf{0}$ with $\mathbf{q} \ne \mathbf{0}$, then $D\mathbf{G}(\mathbf{x})(\mathbf{0}, \mathbf{q}) = \mathbf{0}$. In both cases @thm:invertible-matrix gives the claim.

*The local inverse.* At $\mathbf{a}$ the block $B$ is invertible, so $D\mathbf{G}(\mathbf{a})$ is invertible. By the inverse function theorem (@thm:inverse-function) there are an open set $W \subseteq U$ with $\mathbf{a} \in W$ and an open set $W'$ of $\mathbb{R}^n$ with $\mathbf{G}(\mathbf{a}) = (\mathbf{b}, \mathbf{c}) \in W'$, such that $\mathbf{G}$ sends $W$ one to one onto $W'$. The inverse $\mathbf{H} \colon W' \to W$ is of class $C^1$. The map $\mathbf{G}$ does not change the first $n - m$ coordinates, so neither does $\mathbf{H}$: if $\mathbf{H}(\mathbf{v}, \mathbf{z}) = (\mathbf{u}, \mathbf{w})$, then $(\mathbf{v}, \mathbf{z}) = \mathbf{G}(\mathbf{u}, \mathbf{w}) = (\mathbf{u}, \mathbf{F}(\mathbf{u}, \mathbf{w}))$, so $\mathbf{u} = \mathbf{v}$. So $\mathbf{H}(\mathbf{v}, \mathbf{z}) = (\mathbf{v}, \mathbf{h}(\mathbf{v}, \mathbf{z}))$ for a map $\mathbf{h} \colon W' \to \mathbb{R}^m$ of class $C^1$, the last $m$ components of $\mathbf{H}$.

*The implicit function.* Let $V = \{\mathbf{u} \in \mathbb{R}^{n-m} : (\mathbf{u}, \mathbf{c}) \in W'\}$. It is the preimage of the open set $W'$ under the continuous map $\mathbf{u} \mapsto (\mathbf{u}, \mathbf{c})$, so it is open (@prop:top-preimages), and it contains $\mathbf{b}$. For $\mathbf{u}$ in $V$, put $\boldsymbol{\varphi}(\mathbf{u}) = \mathbf{h}(\mathbf{u}, \mathbf{c})$. It is of class $C^1$ by the chain rule, and $\boldsymbol{\varphi}(\mathbf{b}) = \mathbf{a}_2$, since $\mathbf{H}(\mathbf{b}, \mathbf{c}) = \mathbf{a}$.

*The two sets in @eq:inv-implicit-graph agree.* Let $\mathbf{u} \in V$. Then $(\mathbf{u}, \boldsymbol{\varphi}(\mathbf{u})) = \mathbf{H}(\mathbf{u}, \mathbf{c})$ lies in $W$, and $\mathbf{G}(\mathbf{u}, \boldsymbol{\varphi}(\mathbf{u})) = (\mathbf{u}, \mathbf{c})$, so $\mathbf{F}(\mathbf{u}, \boldsymbol{\varphi}(\mathbf{u})) = \mathbf{c}$. Conversely, let $\mathbf{x} = (\mathbf{u}, \mathbf{w})$ in $W$ satisfy $\mathbf{F}(\mathbf{x}) = \mathbf{c}$. Then $\mathbf{G}(\mathbf{x}) = (\mathbf{u}, \mathbf{c})$ lies in $\mathbf{G}(W) = W'$, so $\mathbf{u} \in V$, and $\mathbf{x} = \mathbf{H}(\mathbf{u}, \mathbf{c}) = (\mathbf{u}, \boldsymbol{\varphi}(\mathbf{u}))$.

*The derivative.* For $\mathbf{u}$ in $V$, the point $\mathbf{x} = (\mathbf{u}, \boldsymbol{\varphi}(\mathbf{u}))$ lies in $W$, where $\mathbf{G}$ has the differentiable inverse $\mathbf{H}$. By @prop:inverse-derivative-rn, $D\mathbf{G}(\mathbf{x})$ is invertible, so $B(\mathbf{x})$ is invertible. Differentiate the identity $\mathbf{F}(\mathbf{u}, \boldsymbol{\varphi}(\mathbf{u})) = \mathbf{c}$ by the chain rule (@thm:chain-rule-rn). The map $\mathbf{u} \mapsto (\mathbf{u}, \boldsymbol{\varphi}(\mathbf{u}))$ has the Jacobian matrix $\begin{bmatrix} I \\ D\boldsymbol{\varphi}(\mathbf{u}) \end{bmatrix}$, so
$$ A(\mathbf{x}) + B(\mathbf{x}) \, D\boldsymbol{\varphi}(\mathbf{u}) = 0 , $$
and @eq:inv-implicit-jacobian follows. If $\mathbf{F}$ is of class $C^k$, so is $\mathbf{G}$, and by @rem:inv-ck so are $\mathbf{H}$ and $\boldsymbol{\varphi}$.
:::

In practice you do not compute $\boldsymbol{\varphi}$. You compute its Jacobian matrix at $\mathbf{b}$ by @eq:inv-implicit-jacobian, or, which is the same, by differentiating the equations and solving a linear system for the derivatives.

The theorem solves for the last $m$ variables. Any $m$ variables will do, if the $m$ columns of $D\mathbf{F}(\mathbf{a})$ that belong to them form an invertible matrix: renumber the variables so that they come last. When $D\mathbf{F}(\mathbf{a})$ has rank $m$, it has $m$ linearly independent columns, and the theorem applies to the corresponding variables. Which $m$ variables you can choose depends on the point.

## Examples

::: example ex:inv-sphere-plane (A circle in space)
The sphere $x^2 + y^2 + z^2 = 6$ and the plane $x + y + z = 4$ meet in a circle, which contains the point $\mathbf{a} = (1, 2, 1)$. Here $n = 3$ and $m = 2$, with
$$ \mathbf{F}(x, y, z) = \begin{bmatrix} x^2 + y^2 + z^2 - 6 \\ x + y + z - 4 \end{bmatrix}, \qquad D\mathbf{F}(\mathbf{a}) = \begin{bmatrix} 2 & 4 & 2 \\ 1 & 1 & 1 \end{bmatrix} . $$
To solve for $(y, z)$ in terms of $x$, take $\mathbf{u} = x$ and $\mathbf{w} = (y, z)$:
$$ A = \begin{bmatrix} 2 \\ 1 \end{bmatrix}, \qquad B = \begin{bmatrix} 4 & 2 \\ 1 & 1 \end{bmatrix}, \qquad \det B = 2 . $$
By the theorem, near $\mathbf{a}$ the circle is the graph of a $C^1$ map $x \mapsto (\varphi_1(x), \varphi_2(x))$, and
$$ \begin{bmatrix} \varphi_1'(1) \\ \varphi_2'(1) \end{bmatrix} = -B^{-1}A = -\frac12 \begin{bmatrix} 1 & -2 \\ -1 & 4 \end{bmatrix} \begin{bmatrix} 2 \\ 1 \end{bmatrix} = \begin{bmatrix} 0 \\ -1 \end{bmatrix} . $$
So $y' = 0$ and $z' = -1$ at $\mathbf{a}$, and the circle has the tangent direction $(1, 0, -1)$ there. For $x = 1.1$ the linear approximation gives $(y, z) \approx (2, 0.9)$, and the exact values are $(1.9908, 0.9092)$.

Can we solve for $(x, z)$ in terms of $y$? The columns of $x$ and $z$ form the matrix $\begin{bmatrix} 2 & 2 \\ 1 & 1 \end{bmatrix}$, which is singular, so the theorem does not apply. In fact $y$ cannot serve as a parameter near $\mathbf{a}$: the value $y = 2$ is the largest value of $y$ on the circle. So for $y$ a little below $2$ there are two points of the circle near $\mathbf{a}$, and for $y > 2$ there are none. The columns of $x$ and $y$ form the matrix $\begin{bmatrix} 2 & 4 \\ 1 & 1 \end{bmatrix}$ with the determinant $-2$, so near $\mathbf{a}$ you can also solve for $(x, y)$ in terms of $z$.
:::

::: example ex:inv-which-variables (Solving for the right variables)
The system
$$ x^2 - y^2 + uv = 1, \qquad 2xy + u - v = 0 $$
holds at $(x, y, u, v) = (1, 0, 0, 0)$. The Jacobian matrix of the left sides, in the order $(x, y, u, v)$, is
$$ \begin{bmatrix} 2x & -2y & v & u \\ 2y & 2x & 1 & -1 \end{bmatrix} = \begin{bmatrix} 2 & 0 & 0 & 0 \\ 0 & 2 & 1 & -1 \end{bmatrix} \quad \text{at } (1, 0, 0, 0) . $$
The columns of $(x, y)$ form the invertible matrix $2I$, so near this point the system defines $x$ and $y$ as $C^1$ functions of $(u, v)$. With $A = \begin{bmatrix} 0 & 0 \\ 1 & -1 \end{bmatrix}$ and $B = 2I$,
$$ D\boldsymbol{\varphi}(0, 0) = -\tfrac12 \begin{bmatrix} 0 & 0 \\ 1 & -1 \end{bmatrix}, \qquad \text{so} \qquad \frac{\partial x}{\partial u} = \frac{\partial x}{\partial v} = 0, \quad \frac{\partial y}{\partial u} = -\frac12, \quad \frac{\partial y}{\partial v} = \frac12 . $$
The columns of $(u, v)$ form the matrix $\begin{bmatrix} 0 & 0 \\ 1 & -1 \end{bmatrix}$, which is singular. So the theorem does not let you solve for $u$ and $v$ in terms of $x$ and $y$ at this point. The columns of $(x, u)$ form $\begin{bmatrix} 2 & 0 \\ 0 & 1 \end{bmatrix}$, so you can solve for $x$ and $u$ in terms of $y$ and $v$.
:::

::: check chk:inv-implicit
1. The equation $xyz + \sin(x + y + z) = 0$ holds at the origin. Show that near the origin it defines $z$ as a $C^1$ function of $(x, y)$, and find $\partial z/\partial x$ and $\partial z/\partial y$ at the origin.
2. A system of $3$ equations in $5$ unknowns has a Jacobian matrix of rank $3$ at a solution $\mathbf{a}$. How many of the unknowns can you choose freely near $\mathbf{a}$, and how many are then functions of them?
:::
