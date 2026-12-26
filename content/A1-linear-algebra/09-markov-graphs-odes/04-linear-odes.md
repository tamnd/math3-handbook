---
title: Systems of differential equations
---

A Markov chain moves in steps. Many processes move continuously: the amounts of two chemicals that turn into each other, the positions and speeds of masses on springs, the numbers of predators and prey near a balance. Their laws give the rates of change of the quantities, and for small changes the rates are linear in the quantities. This gives a system of differential equations $\mathbf{x}' = A\mathbf{x}$. This section solves it with the eigenvectors of $A$, as @sec:recurrences solved $\mathbf{u}_{k+1} = A\mathbf{u}_k$.

This section and the next use some calculus. If you have not met derivatives yet, you can read the statements and the pictures, and come back to the proofs later. We use these facts about the derivative $f'$ of a function $f$ of the real variable $t$:

- the derivative is linear: $(af + bg)' = af' + bg'$ for numbers $a, b$;
- the product rule $(fg)' = f'g + fg'$;
- $(e^{at})' = ae^{at}$, $(\cos bt)' = -b\sin bt$ and $(\sin bt)' = b\cos bt$;
- a function with $f' = 0$ at each point of an interval is constant on the interval.

## One equation

The equation $x' = ax$ says that $x$ grows at a rate proportional to its size, like money at a fixed rate of interest, or a population with no limits. The function $x(t) = ce^{at}$ solves it for each number $c$, by the third fact. There are no other solutions.

::: proposition prop:dyn-scalar (The equation $x' = ax$)
Let $a$ and $x_0$ be real numbers. The only function $x$ on $\mathbb{R}$ with $x' = ax$ and $x(0) = x_0$ is $x(t) = x_0e^{at}$.
:::

::: proof
The function $x_0e^{at}$ is a solution. Let $x$ be any solution, and put $y(t) = e^{-at}x(t)$. By the product rule, $y' = -ae^{-at}x + e^{-at}x' = -ae^{-at}x + e^{-at}ax = 0$. So $y$ is constant, and $y(t) = y(0) = x_0$. Then $x(t) = e^{at}y(t) = x_0e^{at}$.
:::

::: lean prop:dyn-scalar
:::

For $a > 0$ the solution grows, for $a < 0$ it decays to 0, and for $a = 0$ it is constant. The sign of $a$ decides the long run. For a system, the eigenvalues of $A$ play the part of $a$.

## Systems

A vector function $\mathbf{x}(t) = (x_1(t), \dots, x_n(t))$ has the derivative $\mathbf{x}'(t) = (x_1'(t), \dots, x_n'(t))$, entry by entry. For a constant matrix $A$, entry $i$ of $A\mathbf{x}$ is $\sum_j a_{ij}x_j$, and its derivative is $\sum_j a_{ij}x_j'$, so $(A\mathbf{x})' = A\mathbf{x}'$. A [linear system of differential equations]{.idx} with constant coefficients is
$$ \mathbf{x}' = A\mathbf{x}, \qquad \mathbf{x}(0) = \mathbf{x}_0 , $$ {#eq:dyn-system}
with an $n \times n$ real matrix $A$ and a start $\mathbf{x}_0$. A solution is a vector function that satisfies both equations for all $t$.

If $\mathbf{x}$ and $\mathbf{y}$ solve $\mathbf{x}' = A\mathbf{x}$, then so does $a\mathbf{x} + b\mathbf{y}$, since $(a\mathbf{x} + b\mathbf{y})' = aA\mathbf{x} + bA\mathbf{y} = A(a\mathbf{x} + b\mathbf{y})$. So the solutions are a subspace of the vector space of vector functions. The simplest solutions come from eigenvectors.

::: proposition prop:dyn-eigen-solution (Solutions from eigenvectors)
If $A\mathbf{v} = \lambda\mathbf{v}$, then $\mathbf{x}(t) = e^{\lambda t}\mathbf{v}$ solves $\mathbf{x}' = A\mathbf{x}$ with $\mathbf{x}(0) = \mathbf{v}$.
:::

::: proof
Each entry of $\mathbf{x}$ is $v_ie^{\lambda t}$, with the derivative $\lambda v_ie^{\lambda t}$. So $\mathbf{x}'(t) = \lambda e^{\lambda t}\mathbf{v} = e^{\lambda t}A\mathbf{v} = A\mathbf{x}(t)$.
:::

::: lean prop:dyn-eigen-solution
:::

The solution $e^{\lambda t}\mathbf{v}$ stays on the line of $\mathbf{v}$, and moves out for $\lambda > 0$ or in for $\lambda < 0$. This is the straight solution of @fig:dynamics-opening. With a basis of eigenvectors we can combine such solutions to meet each start.

::: proposition prop:dyn-diagonalizable (Solving $\mathbf{x}' = A\mathbf{x}$ by eigenvectors)
Let $A$ have a basis of eigenvectors $\mathbf{v}_1, \dots, \mathbf{v}_n$ with the eigenvalues $\lambda_1, \dots, \lambda_n$, and write $\mathbf{x}_0 = c_1\mathbf{v}_1 + \dots + c_n\mathbf{v}_n$. Then the only solution of @eq:dyn-system is
$$ \mathbf{x}(t) = c_1e^{\lambda_1 t}\mathbf{v}_1 + c_2e^{\lambda_2 t}\mathbf{v}_2 + \dots + c_ne^{\lambda_n t}\mathbf{v}_n . $$ {#eq:dyn-solution}
:::

::: proof
By @prop:dyn-eigen-solution and the linearity, @eq:dyn-solution is a solution, and at $t = 0$ it is $\sum c_i\mathbf{v}_i = \mathbf{x}_0$. For the uniqueness, let $P = [\mathbf{v}_1 \cdots \mathbf{v}_n]$ and $D = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$, so that $A = PDP^{-1}$. Let $\mathbf{x}$ be any solution and put $\mathbf{y} = P^{-1}\mathbf{x}$. Then $\mathbf{y}' = P^{-1}\mathbf{x}' = P^{-1}PDP^{-1}\mathbf{x} = D\mathbf{y}$. This system says $y_i' = \lambda_iy_i$ for each $i$ on its own, and $y_i(0) = c_i$, since $\mathbf{y}(0) = P^{-1}\mathbf{x}_0 = (c_1, \dots, c_n)$. By @prop:dyn-scalar, $y_i(t) = c_ie^{\lambda_i t}$. So $\mathbf{x} = P\mathbf{y}$ is @eq:dyn-solution.
:::

::: lean prop:dyn-diagonalizable
:::

The change of variables $\mathbf{y} = P^{-1}\mathbf{x}$ is the idea of @sec:diagonalization once more: in the eigenbasis, the system falls into $n$ separate equations, one for each coordinate. Compare @eq:dyn-solution with @eq:eig-recurrence: the powers $\lambda^k$ of a step become the exponentials $e^{\lambda t}$ of a flow.

::: example ex:dyn-saddle (A saddle)
Let $A = \begin{bmatrix} 1 & 1 \\ 4 & 1 \end{bmatrix}$, the matrix of @fig:dynamics-opening. Its trace is 2 and its determinant is $-3$, so its eigenvalues are 3 and $-1$, with the eigenvectors $(1, 2)$ and $(1, -2)$. For $\mathbf{x}_0 = (1, 0) = \tfrac12(1, 2) + \tfrac12(1, -2)$,
$$ \mathbf{x}(t) = \frac{e^{3t}}{2}\begin{bmatrix} 1 \\ 2 \end{bmatrix} + \frac{e^{-t}}{2}\begin{bmatrix} 1 \\ -2 \end{bmatrix} = \begin{bmatrix} (e^{3t} + e^{-t})/2 \\ e^{3t} - e^{-t} \end{bmatrix} . $$
Check: $x_1' = (3e^{3t} - e^{-t})/2$, and $x_1 + x_2 = (3e^{3t} - e^{-t})/2$. For large $t$ the first term wins, and $\mathbf{x}(t)$ runs out along the line of $(1, 2)$. For large negative $t$ the second term wins, and the solution comes in along the line of $(1, -2)$.
:::

A differential equation of second order becomes a system. The equation $y'' + 3y' + 2y = 0$ of a damped spring is the system $\mathbf{x}' = A\mathbf{x}$ for $\mathbf{x} = (y, y')$ and $A = \begin{bmatrix} 0 & 1 \\ -2 & -3 \end{bmatrix}$, since $(y)' = y'$ and $(y')' = -2y - 3y'$. The eigenvalues are the roots of $\lambda^2 + 3\lambda + 2$, which are $-1$ and $-2$, and so $y(t) = c_1e^{-t} + c_2e^{-2t}$.

## Complex eigenvalues

A real matrix with complex eigenvalues has no real eigenvectors, and @eq:dyn-solution would use complex numbers. For a $2 \times 2$ matrix we can stay real. By @prop:eig-real-form, a real $2 \times 2$ matrix with the eigenvalues $a \pm bi$, $b \ne 0$, is $A = PCP^{-1}$ with
$$ C = \begin{bmatrix} a & -b \\ b & a \end{bmatrix} . $$
Put $\mathbf{y} = P^{-1}\mathbf{x}$ as before, so that $\mathbf{y}' = C\mathbf{y}$.

::: proposition prop:dyn-rotation (The rotation-scaling system)
Let $C = \begin{bmatrix} a & -b \\ b & a \end{bmatrix}$. The function
$$ \mathbf{y}(t) = e^{at}\begin{bmatrix} \cos bt & -\sin bt \\ \sin bt & \cos bt \end{bmatrix}\mathbf{y}_0 $$
solves $\mathbf{y}' = C\mathbf{y}$ with $\mathbf{y}(0) = \mathbf{y}_0$.
:::

::: proof
Write $R(t)$ for the rotation matrix, and $J = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$, so that $C = aI + bJ$. The derivative of $R(t)$, entry by entry, is $b\begin{bmatrix} -\sin bt & -\cos bt \\ \cos bt & -\sin bt \end{bmatrix} = bJR(t)$. By the product rule, $\mathbf{y}' = ae^{at}R(t)\mathbf{y}_0 + e^{at}bJR(t)\mathbf{y}_0 = (aI + bJ)\mathbf{y}$.
:::

::: lean prop:dyn-rotation
:::

The solution turns with the angular speed $b$ and its length changes by the factor $e^{at}$. @sec:matrix-exponential shows that it is the only solution. In the coordinates $\mathbf{x} = P\mathbf{y}$, the circles of $\mathbf{y}$ become ellipses, and the curves of $\mathbf{x}$ are ellipses or spirals.

## Phase portraits

A [phase portrait]{.idx} of a $2 \times 2$ system draws many solutions $\mathbf{x}(t)$ as curves in the plane, with arrows in the direction of increasing $t$. The curves never cross, because each point is the start of exactly one solution. The eigenvalues decide the kind of portrait, and @fig:phase-gallery shows the four main kinds.

1. A [saddle]{.idx} has real eigenvalues $\lambda_1 < 0 < \lambda_2$. The solutions come in along the eigenline of $\lambda_1$ and leave along the eigenline of $\lambda_2$, as in @ex:dyn-saddle. Only the solutions on the first eigenline reach $\mathbf{0}$.
2. A [node]{.idx} has real eigenvalues of one sign. If both are negative, each solution goes to $\mathbf{0}$, and near $\mathbf{0}$ it runs along the eigenline of the eigenvalue of smaller size, the slower one. If both are positive, the solutions run away from $\mathbf{0}$.
3. A [spiral]{.idx} has the eigenvalues $a \pm bi$ with $a \ne 0$ and $b \ne 0$. The solutions turn around $\mathbf{0}$ and move in if $a < 0$, out if $a > 0$.
4. A [center]{.idx} has the eigenvalues $\pm bi$ with $b \ne 0$. The solutions are closed ellipses, and each one returns to its start after the time $2\pi/b$.

::: figure fig:phase-gallery {fig=a1-phase-gallery width=1}
The four kinds of phase portrait, with eigenlines in the accent colour. (a) A saddle, $\begin{bmatrix} 1 & 1 \\ 4 & 1 \end{bmatrix}$ with the eigenvalues 3 and $-1$. (b) A node, $\begin{bmatrix} -2 & 1 \\ 1 & -2 \end{bmatrix}$ with $-1$ and $-3$; the solutions arrive along the slow eigenline of $-1$. (c) A spiral, $\begin{bmatrix} -1 & -4 \\ 1 & -1 \end{bmatrix}$ with $-1 \pm 2i$. (d) A center, $\begin{bmatrix} 0 & 1 \\ -4 & 0 \end{bmatrix}$ with $\pm 2i$.
:::

To sketch a portrait by hand, find the eigenvalues from the trace and the determinant. For real eigenvalues, draw the eigenlines with arrows out for a positive eigenvalue and in for a negative one. Then fill the plane with curves that follow the faster eigenline far out and the slower one near $\mathbf{0}$. For complex eigenvalues, find the direction of the turn from one arrow: at $\mathbf{x} = (1, 0)$ the velocity is the first column of $A$. For the spiral of @fig:phase-gallery it is $(-1, 1)$, which points up, so the turn is counterclockwise.

::: example ex:dyn-not-linear (Not a linear system)
The equation $x' = x^2$ is not linear: twice a solution is not a solution. Its solution from $x(0) = 1$ is $x(t) = 1/(1 - t)$, which becomes infinite at $t = 1$. No solution of a linear system does that: by @eq:dyn-solution, each one is defined for all $t$. The system $\mathbf{x}' = A\mathbf{x} + \mathbf{b}$ with a constant $\mathbf{b} \ne \mathbf{0}$ is not linear either, but it becomes linear in $\mathbf{x} - \mathbf{x}^*$, where $A\mathbf{x}^* = -\mathbf{b}$, if $A$ is invertible.
:::

::: pitfall pit:dyn-signs (Sign, not size)
For $\mathbf{x}' = A\mathbf{x}$ the sign of an eigenvalue decides growth or decay, not its size: $e^{-0.1t}$ decays and $e^{0.1t}$ grows. For $\mathbf{u}_{k+1} = A\mathbf{u}_k$ it is the size: $0.9^k$ decays and $(-1.1)^k$ grows. Do not mix the two rules.
:::

::: check chk:dyn-odes
1. Solve $\mathbf{x}' = \begin{bmatrix} 2 & 0 \\ 0 & -1 \end{bmatrix}\mathbf{x}$ with $\mathbf{x}(0) = (3, 4)$.
2. The matrix $A$ has the eigenvalues $-2$ and $-5$. What kind of portrait does $\mathbf{x}' = A\mathbf{x}$ have, and along which eigenline do the solutions arrive at $\mathbf{0}$?
3. Write $y'' + y = 0$ as a system $\mathbf{x}' = A\mathbf{x}$. What kind of portrait is it?
:::
