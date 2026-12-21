---
title: The variational equation
---

Continuity says that a small change of the initial value gives a small change of the solution. The next question is how large the change is, to first order. If the solution $\mathbf{x}(t; \boldsymbol{\xi})$ is differentiable in $\boldsymbol{\xi}$, then $\mathbf{x}(t; \boldsymbol{\xi} + \mathbf{h}) \approx \mathbf{x}(t; \boldsymbol{\xi}) + X(t) \mathbf{h}$ with the Jacobian matrix $X(t) = D_{\boldsymbol{\xi}} \mathbf{x}(t; \boldsymbol{\xi})$. This section finds an equation for $X(t)$. The next section proves that the derivative exists.

## A formal computation

Let $\mathbf{f}$ be continuous on $U$, and let its Jacobian matrix $D_{\mathbf{x}} \mathbf{f}$ in the variable $\mathbf{x}$ exist and be continuous on $U$. Suppose for a moment that the solution $\mathbf{x}(t; \boldsymbol{\xi})$ with $\mathbf{x}(t_0; \boldsymbol{\xi}) = \boldsymbol{\xi}$ is of class $C^2$ in $(t, \boldsymbol{\xi})$. Differentiate the equation
$$ \frac{\partial}{\partial t} \mathbf{x}(t; \boldsymbol{\xi}) = \mathbf{f}\big(t, \mathbf{x}(t; \boldsymbol{\xi})\big) $$
with respect to $\boldsymbol{\xi}$. By the chain rule (@thm:chain-rule-rn) the right side gives $D_{\mathbf{x}} \mathbf{f}(t, \mathbf{x}(t; \boldsymbol{\xi})) \, D_{\boldsymbol{\xi}} \mathbf{x}(t; \boldsymbol{\xi})$. On the left side the two derivatives commute, as for each function of class $C^2$. The initial condition $\mathbf{x}(t_0; \boldsymbol{\xi}) = \boldsymbol{\xi}$ gives $D_{\boldsymbol{\xi}} \mathbf{x}(t_0; \boldsymbol{\xi}) = I$. So $X(t) = D_{\boldsymbol{\xi}} \mathbf{x}(t; \boldsymbol{\xi})$ solves a linear system with a given matrix and a given initial value.

::: definition def:dep-variational (The variational equation)
Let $D_{\mathbf{x}} \mathbf{f}$ be continuous on $U$, and let $\mathbf{x}$ be a solution of $\mathbf{x}' = \mathbf{f}(t, \mathbf{x})$ on an open interval $J$ with $t_0 \in J$. The linear system
$$ X' = A(t) X , \qquad A(t) = D_{\mathbf{x}} \mathbf{f}\big(t, \mathbf{x}(t)\big) , \qquad X(t_0) = I , $$ {#eq:dep-variational}
for an $n \times n$ matrix $X(t)$, is the **variational equation** along $\mathbf{x}$.
:::

::: lean def:dep-variational
:::

The matrix $A(t)$ is continuous on $J$, since $D_{\mathbf{x}} \mathbf{f}$ and $\mathbf{x}$ are. The system @eq:dep-variational is a linear system for the $n^2$ entries of $X$, and it satisfies the growth condition @eq:exu-linear-growth with $a = 0$ and $b = \lVert A(t) \rVert$. So by @prop:exu-linear-growth it has exactly one solution on all of $J$. Its $j$-th column $\mathbf{v}(t) = X(t) \mathbf{e}_j$ solves the system $\mathbf{v}' = A(t) \mathbf{v}$ with $\mathbf{v}(t_0) = \mathbf{e}_j$, and $X(t) \mathbf{h}$ solves it with the initial value $\mathbf{h}$.

The system $\mathbf{v}' = A(t) \mathbf{v}$ is the linear part of the equation along the solution. If $\mathbf{y} = \mathbf{x} + \mathbf{v}$ is a second solution, then
$$ \mathbf{v}' = \mathbf{f}(t, \mathbf{x} + \mathbf{v}) - \mathbf{f}(t, \mathbf{x}) = A(t) \mathbf{v} + \mathbf{r}(t) , $$
where $\mathbf{r}$ is small compared with $\mathbf{v}$ by the definition of the derivative. Dropping $\mathbf{r}$ gives the variational equation. The name comes from the calculus of variations, where a small change of a curve is called a variation.

At an equilibrium $\mathbf{f}(\mathbf{x}^*) = \mathbf{0}$ of an autonomous system, the solution is constant and so is $A = D\mathbf{f}(\mathbf{x}^*)$. The variational equation is then the linear system $X' = AX$ of Chapter 2, with the solution $X(t) = e^{(t - t_0) A}$. Chapter 9 compares the solutions near $\mathbf{x}^*$ with those of this linear system. Along a solution that moves, $A(t)$ depends on $t$, and we need the theory of Chapter 5 to say more in general. In the examples below we can solve it.

## Examples

::: example ex:dep-variational-linear (A linear system)
For $\mathbf{x}' = B \mathbf{x}$ with a constant matrix $B$, $A(t) = B$ along every solution, and $X(t) = e^{(t - t_0) B}$. Here the solution is $\mathbf{x}(t; \boldsymbol{\xi}) = e^{(t - t_0) B} \boldsymbol{\xi}$, a linear map of $\boldsymbol{\xi}$, and its derivative is the same matrix. The approximation $\mathbf{x}(t; \boldsymbol{\xi} + \mathbf{h}) \approx \mathbf{x}(t; \boldsymbol{\xi}) + X(t) \mathbf{h}$ is exact for a linear system.
:::

::: example ex:dep-variational-logistic (The logistic equation)
The equation $x' = x(1 - x)$ has the flow
$$ \varphi_t(\xi) = \frac{\xi e^t}{1 - \xi + \xi e^t} , $$
with the derivative
$$ \frac{\partial \varphi_t}{\partial \xi}(\xi) = \frac{e^t (1 - \xi + \xi e^t) - \xi e^t (e^t - 1)}{(1 - \xi + \xi e^t)^2} = \frac{e^t}{(1 - \xi + \xi e^t)^2} . $$
The variational equation is $X' = (1 - 2x(t)) X$, $X(0) = 1$, with the solution $X(t) = \exp \int_0^t (1 - 2x(s)) \, ds$. For $\xi = \tfrac12$ the solution is $x(t) = e^t/(1 + e^t)$, and $\int_0^t (1 - 2x) = t - 2 \log(1 + e^t) + 2 \log 2$. So $X(t) = 4 e^t / (1 + e^t)^2$, which is the formula above at $\xi = \tfrac12$.

For large $t$, $X(t) \approx 4 e^{-t}$. Two solutions that start near $\tfrac12$ come together at the rate $e^{-t}$, since both tend to the equilibrium $1$, where $f'(1) = -1$. At the equilibrium $0$ the variational equation is $X' = X$, and $X(t) = e^t$: nearby solutions move away.
:::

::: example ex:dep-variational-velocity (The velocity solves the variational equation)
Let $\mathbf{f}$ be of class $C^1$ on $W$ and autonomous, and let $\mathbf{x}(t) = \varphi_t(\boldsymbol{\xi})$. By the chain rule
$$ \frac{d}{dt} \mathbf{f}(\mathbf{x}(t)) = D\mathbf{f}(\mathbf{x}(t)) \, \mathbf{x}'(t) = A(t) \, \mathbf{f}(\mathbf{x}(t)) . $$
So $\mathbf{v}(t) = \mathbf{f}(\mathbf{x}(t))$ solves the linear system with the initial value $\mathbf{f}(\boldsymbol{\xi})$, and $X(t) \mathbf{f}(\boldsymbol{\xi}) = \mathbf{f}(\varphi_t(\boldsymbol{\xi}))$. There is a reason. A move of the start along the orbit, from $\boldsymbol{\xi}$ to $\varphi_s(\boldsymbol{\xi})$, moves the solution along the orbit by the same time: $\varphi_t(\varphi_s(\boldsymbol{\xi})) = \varphi_{t + s}(\boldsymbol{\xi})$. The derivative in $s$ at $s = 0$ is the velocity on both sides.

If the orbit is periodic with the period $T$, then $\varphi_T(\boldsymbol{\xi}) = \boldsymbol{\xi}$, and $X(T) \mathbf{f}(\boldsymbol{\xi}) = \mathbf{f}(\boldsymbol{\xi})$. So $X(T)$ has the eigenvalue $1$ when $\mathbf{f}(\boldsymbol{\xi}) \ne \mathbf{0}$. The other eigenvalues of $X(T)$ decide whether nearby orbits approach the periodic orbit, and Chapter 11 uses them.
:::

::: example ex:dep-variational-pendulum (The pendulum)
For the pendulum @eq:exu-pendulum the variational equation is
$$ X' = \begin{bmatrix} 0 & 1 \\ -\cos x_1(t) & 0 \end{bmatrix} X . $$
Along the equilibrium $(0, 0)$ it is $X' = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix} X$, with the rotation $X(t) = \begin{bmatrix} \cos t & \sin t \\ -\sin t & \cos t \end{bmatrix}$. Along the equilibrium $(\pi, 0)$ it is $X' = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix} X$, with $X(t) = \begin{bmatrix} \cosh t & \sinh t \\ \sinh t & \cosh t \end{bmatrix}$, which grows like $e^t$. Near the lower equilibrium small errors stay small, and near the upper one they grow.

Along the solution with $\mathbf{x}(0) = (1, 0)$ there is no formula, but a computer solves the variational equation together with the pendulum, as a system of $2 + 4 = 6$ equations. The classical Runge-Kutta method with $3000$ steps gives at $t = 1.5$
$$ \varphi_{1.5}(1, 0) \approx (0.167, -0.944) , \qquad X(1.5) \approx \begin{bmatrix} 0.362 & 1.122 \\ -0.828 & 0.197 \end{bmatrix} . $$
The determinant of $X(1.5)$ is $1$ to all digits shown. @sec:dep-liouville explains why.
:::

@fig:dep-variational shows what the matrix $X(1.5)$ means. A square of initial values about $(1, 0)$ is carried by the flow to a curved region. The map $\mathbf{p} \mapsto \varphi_{1.5}(1, 0) + X(1.5)(\mathbf{p} - (1, 0))$ carries it to a parallelogram that almost covers the curved region. The two images differ by at most about $0.11$ on the edge, for a square of side $0.6$. For a square of half the size the difference falls by about a factor $4$, since the error of a linear approximation is of second order.

::: figure fig:dep-variational {fig=n4-dep-variational width=0.6}
The pendulum flow at the time $1.5$. The grey square $Q$ of side $0.6$ about $(1, 0)$ is carried to the blue region $\varphi_{1.5}(Q)$, along the orbit of the centre (thin curve). The dashed parallelogram is the image of $Q$ under the linear approximation from the variational equation. The two images differ by at most about $0.11$, and both have the area $0.36$ of the square.
:::

## How to compute it

The variational equation needs the solution $\mathbf{x}(t)$ in its matrix $A(t)$. A program therefore solves the two together, as one system for $(\mathbf{x}, X)$ with $n + n^2$ unknowns:
$$ \mathbf{x}' = \mathbf{f}(t, \mathbf{x}) , \qquad X' = D_{\mathbf{x}} \mathbf{f}(t, \mathbf{x}) X , \qquad \mathbf{x}(t_0) = \boldsymbol{\xi} , \quad X(t_0) = I . $$
The program for @fig:dep-variational does this and checks the result against the difference quotients $\big( \varphi_t(\boldsymbol{\xi} + \varepsilon \mathbf{e}_j) - \varphi_t(\boldsymbol{\xi} - \varepsilon \mathbf{e}_j) \big) / (2\varepsilon)$ with $\varepsilon = 10^{-6}$. The two agree to $10^{-5}$. The variational equation gives the whole matrix from one run, without the error of a difference quotient.

For a single direction $\mathbf{h}$, it is enough to solve $\mathbf{v}' = A(t) \mathbf{v}$ with $\mathbf{v}(t_0) = \mathbf{h}$, a system with $2n$ unknowns in all. This gives the derivative of the solution in the direction $\mathbf{h}$.

::: check chk:dep-variational
1. Write down the variational equation of $x' = x^2$ along the solution $x(t) = 1/(1 - t)$, and solve it.
2. Let $\mathbf{f}(\mathbf{x}^*) = \mathbf{0}$. What is the solution of the variational equation along the constant solution $\mathbf{x}^*$?
3. Why is the variational equation linear, even when the system is not?
:::
