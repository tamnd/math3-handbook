---
title: Linear functionals
---

A linear map to the field of scalars is the simplest linear map of all. It sends each vector to one number. This section defines these maps, collects the main examples, and shows how to see them in the plane.

## Functionals and the dual space

Let $V$ be a vector space over a field $F$. The field $F$ is a vector space over itself, of dimension 1.

::: definition def:dual-functional (Linear functional)
A **linear functional** on $V$ is a linear map $\varphi \colon V \to F$.
:::

::: lean def:dual-functional
:::

::: definition def:dual-space (Dual space)
The **dual space** of $V$ is the space $V^{*} = \operatorname{Hom}(V, F)$ of the linear functionals on $V$.
:::

::: lean def:dual-space
:::

By @def:fld-hom-space, $V^{*}$ is a vector space: $(\varphi + \psi)(v) = \varphi(v) + \psi(v)$ and $(c\varphi)(v) = c\,\varphi(v)$. Its zero is the functional that sends each vector to 0. A functional is also called a covector or a linear form.

::: example ex:dual-rows (Functionals on F^n are rows)
On $F^n$, fix scalars $a_1, \dots, a_n$ and set
$$ \varphi(x) = a_1 x_1 + a_2 x_2 + \dots + a_n x_n . $$ {#eq:dual-row}
This is linear, so it is a functional. Each functional on $F^n$ has this form. Let $e_1, \dots, e_n$ be the [[standard-basis|standard basis]] and put $a_j = \varphi(e_j)$. Then $\varphi(x) = \varphi(\sum_j x_j e_j) = \sum_j a_j x_j$. So a functional on $F^n$ is a row $(a_1, \dots, a_n)$, and $\varphi(x)$ is the product of the row with the column $x$. In particular, the coordinate functions $x \mapsto x_j$ are functionals.
:::

The match of functionals with rows gives a second look at a linear system. The equation $a_1 x_1 + \dots + a_n x_n = b$ says $\varphi(x) = b$ for one functional $\varphi$. A system of $m$ equations is $m$ functionals with prescribed values.

::: example ex:dual-evaluation (Evaluation at a point)
Let $V = F[x]$ be the space of polynomials, and fix $t$ in $F$. The map $\operatorname{ev}_t(p) = p(t)$ is a functional, since $(p + q)(t) = p(t) + q(t)$ and $(cp)(t) = c\,p(t)$. The map $p \mapsto p'(t)$ that reads the derivative at $t$ is a functional too.
:::

::: example ex:dual-integral (The integral)
Let $V = C[0, 1]$ be the real vector space of continuous functions on $[0, 1]$. The integral
$$ I(f) = \int_0^1 f(x) \, dx $$
is a functional, since the integral is linear. So is $f \mapsto \int_0^1 g(x) f(x) \, dx$ for each fixed continuous $g$. Here $V$ is infinite-dimensional, and its functionals are not rows.
:::

::: example ex:dual-trace (The trace)
On the space $F^{n \times n}$ of square matrices, the [[trace]] $\operatorname{tr} X = x_{11} + x_{22} + \dots + x_{nn}$ is a functional. So is $X \mapsto x_{ij}$ for each fixed pair $i, j$, and $X \mapsto \operatorname{tr}(AX)$ for each fixed matrix $A$.
:::

Note that a map such as $p \mapsto p(0)^2$ or $X \mapsto \det X$ is not a functional when $n \geq 2$: it is not linear. A functional must respect sums and multiples.

## Level lines

A nonzero functional on $\mathbb{R}^2$ has the form $\varphi(x, y) = ax + by$ with $(a, b) \neq (0, 0)$. For each number $k$ the set $\varphi = k$ is a line, and these lines are parallel. The line $\varphi = 0$ is the kernel, and the line $\varphi = k$ is a coset of the kernel in the sense of Chapter 2. @fig:dual-opening draws them for the integers $k$. The lines are evenly spaced, because $\varphi(v + w) = \varphi(v) + \varphi(w)$: moving by a fixed vector raises $\varphi$ by a fixed amount.

So a functional on the plane is a stack of parallel lines, a vector is an arrow, and $\varphi(v)$ counts the lines that $v$ crosses, with a sign. The closer the lines, the larger the functional. Doubling $\varphi$ halves the spacing of its lines.

Sums of functionals also have a picture. In @fig:dual-functional-sum the vertical lines are the level lines of $\varphi(x, y) = x$ and the horizontal lines those of $\psi(x, y) = y$. The point where the line $\varphi = i$ meets the line $\psi = j$ gives $\varphi + \psi$ the value $i + j$. So the level line $\varphi + \psi = k$ passes through all the crossings with $i + j = k$, and it is a diagonal of the grid.

::: figure fig:dual-functional-sum {fig=a2-dual-functional-sum width=0.6}
The sum of the functionals $\varphi(x, y) = x$ and $\psi(x, y) = y$. The level lines of $\varphi + \psi$ are the diagonals through the crossings of the grid. The marked line $\varphi + \psi = 1$ passes through $(0, 1)$, $(1, 0)$ and $(2, -1)$.
:::

## The kernel of a functional

A nonzero functional $\varphi$ takes some nonzero value $\varphi(v) = c$. Then $\varphi(a c^{-1} v) = a$ for each scalar $a$, so $\varphi$ is onto $F$. By the first isomorphism theorem (@thm:quo-first-isomorphism), $V / \ker \varphi \cong F$. So the kernel of a nonzero functional has [[codimension]] 1. In $\mathbb{R}^3$ it is a plane through the origin, and in $\mathbb{R}^n$ it is a subspace of dimension $n - 1$. @sec:dual-interpolation turns this into a description of all subspaces of codimension 1.

::: pitfall pit:dual-not-vectors (A functional is not a vector of the space)
On $\mathbb{R}^n$ the functional $\varphi(x) = a \cdot x$ and the vector $a$ have the same entries, so it is tempting to say that they are the same. They are not. A vector is an arrow, and a functional is a stack of level sets. The match $a \mapsto (x \mapsto a \cdot x)$ uses the dot product, and a change of basis that does not keep the dot product breaks it. On a space with no inner product, such as $F[x]$ or $\mathbb{F}_5^3$, there is no preferred match at all. Chapter 8 shows that an inner product gives one, and only then.
:::

::: check chk:dual-functionals
1. Which of these maps on $\mathbb{R}^3$ are functionals: $x_1 - 2x_3$, $x_1 x_2$, $x_2 + 1$, $0$?
2. On $\mathbb{R}^2$, the functional $\varphi$ has $\varphi(1, 0) = 3$ and $\varphi(0, 1) = -1$. Find $\varphi(2, 5)$ and the kernel of $\varphi$.
3. Write the functional $p \mapsto p(1) + p'(0)$ on the polynomials of degree at most 2 as a row in the basis $1, x, x^2$.
:::
