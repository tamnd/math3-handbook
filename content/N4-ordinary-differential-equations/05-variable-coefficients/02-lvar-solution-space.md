---
title: The space of solutions
---

For a constant matrix, Chapter 2 found that the solutions of $\mathbf{x}' = A\mathbf{x}$ are the functions $e^{tA}\mathbf{c}$ and form a space of dimension $n$ (@cor:lsys-solution-space). The proof used the exponential. For a variable matrix the same conclusion follows from existence and uniqueness, without the exponential.

## The dimension

Let $S$ be the set of all solutions of @eq:lvar-homogeneous on $J$. If $\mathbf{x}$ and $\mathbf{y}$ are in $S$ and $c$ is a number, then $(\mathbf{x} + c\mathbf{y})' = A(\mathbf{x} + c\mathbf{y})$, so $S$ is a subspace of the vector space of all functions $J \to \mathbb{R}^n$.

::: theorem thm:lvar-dimension (The solutions form a space of dimension n)
For each $t_0 \in J$ the map $E_{t_0} \colon S \to \mathbb{R}^n$, $\mathbf{x} \mapsto \mathbf{x}(t_0)$, is a linear isomorphism. In particular $\dim S = n$.
:::

::: proof
The map $E_{t_0}$ is linear, since the value of a sum at $t_0$ is the sum of the values. By @thm:lvar-global, for each $\boldsymbol{\xi} \in \mathbb{R}^n$ there is a solution on $J$ with $\mathbf{x}(t_0) = \boldsymbol{\xi}$, so $E_{t_0}$ is onto. If $E_{t_0}\mathbf{x} = \mathbf{0}$, then $\mathbf{x}$ and the zero function are two solutions with the same value at $t_0$, and the uniqueness in @thm:lvar-global gives $\mathbf{x} = \mathbf{0}$. So $E_{t_0}$ is one to one.
:::

An isomorphism maps independent vectors to independent vectors and back. So for solutions $\mathbf{x}_1, \dots, \mathbf{x}_n$ the following are equivalent: they are linearly independent as functions on $J$; their values at one point $t_0$ are independent; their values at every point of $J$ are independent. For functions that are not solutions of one system this fails. The functions $(1, t)$ and $(t, t^2)$ are independent as functions, but at each $t$ the second value is $t$ times the first.

The same holds for an equation of order $n$. The map $y \mapsto (y, y', \dots, y^{(n-1)})$ is a linear isomorphism from the solutions of @eq:lvar-order-n with $g = 0$ onto the solutions of the companion system. So the solutions of a homogeneous linear equation of order $n$ on $J$ form a space of dimension $n$, as for constant coefficients in @thm:lsys-order-n-basis.

## Fundamental matrices

A basis of $S$ is the right way to write down all solutions at once.

::: definition def:lvar-fundamental-matrix (Fundamental system and fundamental matrix)
A basis $\mathbf{x}_1, \dots, \mathbf{x}_n$ of the space $S$ of solutions of @eq:lvar-homogeneous is a **fundamental system**. The matrix function $X(t)$ with the columns $\mathbf{x}_1(t), \dots, \mathbf{x}_n(t)$ is a **fundamental matrix**. For $s \in J$, the fundamental matrix with $X(s) = I$ is the **principal matrix solution** $\Phi(t, s)$.
:::

::: lean def:lvar-fundamental-matrix
:::

A matrix function $X$ solves the matrix equation $X' = A(t) X$ exactly when each of its columns solves @eq:lvar-homogeneous. By @thm:lvar-dimension a solution $X$ of the matrix equation is a fundamental matrix exactly when $X(t_0)$ is invertible for one $t_0$, and then $X(t)$ is invertible for every $t \in J$. The $k$th column of $\Phi(t, s)$ is the solution with the value $\mathbf{e}_k$ at $t = s$, so $\Phi(t, s)$ exists by @thm:lvar-global, and the solution with $\mathbf{x}(s) = \boldsymbol{\xi}$ is
$$ \mathbf{x}(t) = \Phi(t, s) \boldsymbol{\xi} . $$ {#eq:lvar-principal-solution}
So $\Phi(t, s)$ is the linear map that carries the state at the time $s$ to the state at the time $t$. For a constant matrix, $\Phi(t, s) = e^{(t - s)A}$.

::: proposition prop:lvar-principal (Rules for the principal matrix solution)
Let $X$ be a fundamental matrix of @eq:lvar-homogeneous, and let $r, s, t \in J$. Then:

1. $\Phi(t, s) = X(t) X(s)^{-1}$.
2. $\Phi(t, t) = I$, $\Phi(t, s) \Phi(s, r) = \Phi(t, r)$ and $\Phi(s, t) = \Phi(t, s)^{-1}$.
3. The fundamental matrices are the functions $X(t) = \Phi(t, s) C$ with an invertible constant matrix $C$.
:::

::: proof
For part 1, $Y(t) = X(t) X(s)^{-1}$ solves $Y' = X' X(s)^{-1} = A(t) Y$ and $Y(s) = I$. Each column of $Y$ and of $\Phi(\cdot, s)$ is a solution, with the same value at $s$, so $Y = \Phi(\cdot, s)$ by uniqueness. Part 2 follows from part 1: $X(t) X(s)^{-1} X(s) X(r)^{-1} = X(t) X(r)^{-1}$, and the inverse of $X(t) X(s)^{-1}$ is $X(s) X(t)^{-1}$. For part 3, part 1 gives $X(t) = \Phi(t, s) X(s)$, with $C = X(s)$ invertible. Conversely $\Phi(t, s) C$ solves the matrix equation and is invertible at $t = s$.
:::

The rule $\Phi(t, s)\Phi(s, r) = \Phi(t, r)$ says that going from $r$ to $s$ and then from $s$ to $t$ is the same as going from $r$ to $t$. For an autonomous system this was the group law of the flow, $\varphi_t \circ \varphi_s = \varphi_{t + s}$ (@def:exu-flow). For a system that depends on time, the map depends on the start time and the end time, and not only on their difference.

## Airy's equation

For Airy's equation $y'' = ty$ the two Airy functions $\mathrm{Ai}$ and $\mathrm{Bi}$ are the solutions with
$$ \mathrm{Ai}(0) = 0.35503, \quad \mathrm{Ai}'(0) = -0.25882, \quad \mathrm{Bi}(0) = 0.61493, \quad \mathrm{Bi}'(0) = 0.44829 , $$
to five digits. Chapter 6 gives their exact values and their series. The vectors $(\mathrm{Ai}(0), \mathrm{Ai}'(0))$ and $(\mathrm{Bi}(0), \mathrm{Bi}'(0))$ are independent, so $\mathrm{Ai}, \mathrm{Bi}$ is a fundamental system, and each solution is $c_1 \mathrm{Ai} + c_2 \mathrm{Bi}$. @fig:lvar-basis shows them. To find the constants for given initial values we solve a $2 \times 2$ system. For $y(0) = 1$, $y'(0) = 0$, Cramer's rule gives $c_1 = \pi \, \mathrm{Bi}'(0) = 1.40834$ and $c_2 = -\pi \, \mathrm{Ai}'(0) = 0.81311$. The factor $\pi$ comes from the determinant of the system, which @sec:lvar-wronskian computes.

::: figure fig:lvar-basis {fig=n4-lvar-basis width=0.8}
The Airy functions $\mathrm{Ai}$ (solid) and $\mathrm{Bi}$ (dashed) on $[-8, 2]$, a fundamental system of $y'' = ty$. For $t < 0$ the equation is $y'' + |t| y = 0$, a spring that gets stiffer as $t$ decreases, and both functions oscillate with zeros that come closer. For $t > 0$, $\mathrm{Ai}$ decays and $\mathrm{Bi}$ grows. The dotted curve is the solution with $y(0) = 1$ and $y'(0) = 0$, which is $1.408 \, \mathrm{Ai} + 0.813 \, \mathrm{Bi}$.
:::

## Variable matrices do not commute

For $n = 1$ the equation $x' = a(t) x$ has $\Phi(t, s) = \exp \int_s^t a$. The matrix analogue $\exp \int_s^t A$ is in general wrong.

::: example ex:lvar-noncommuting (The exponential of the integral fails)
Let $A(t) = \begin{bmatrix} 1 & t \\ 0 & 0 \end{bmatrix}$ and $s = 0$. The second coordinate of a solution is constant, $x_2 = c_2$, and the first solves $x_1' = x_1 + t c_2$. From $\mathbf{x}(0) = \mathbf{e}_1$ we get $x_1 = e^t$, and from $\mathbf{x}(0) = \mathbf{e}_2$ we get $x_1 = e^t - t - 1$. So
$$ \Phi(t, 0) = \begin{bmatrix} e^t & e^t - t - 1 \\ 0 & 1 \end{bmatrix} . $$
The integral $B = \int_0^t A = \begin{bmatrix} t & t^2/2 \\ 0 & 0 \end{bmatrix}$ satisfies $B^2 = tB$, so $e^B = I + \frac{e^t - 1}{t} B$, and its upper right entry is $\frac{t}{2}(e^t - 1)$. At $t = 1$ the two entries are $e - 2 = 0.718$ and $\frac12(e - 1) = 0.859$. The formula fails because $A(t)A(s) \ne A(s)A(t)$ for $t \ne s$. If all the values $A(t)$ commute with each other, then $\Phi(t, s) = \exp \int_s^t A$ (@exr:lvar-scalar-multiple).
:::

::: check chk:lvar-solution-space
1. Show that $\mathbf{x}_1 = (e^t, 0)$ and $\mathbf{x}_2 = (t e^t, e^t)$ form a fundamental system of $\mathbf{x}' = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix} \mathbf{x}$, and find $\Phi(t, 0)$.
2. Can the functions $(\cos t, \sin t)$ and $(-\sin t, \cos t)$ be solutions of one system $\mathbf{x}' = A(t)\mathbf{x}$? Can $(1, t)$ and $(t, t^2)$?
3. Express $\Phi(t, s)$ through $\Phi(\cdot, 0)$.
:::
