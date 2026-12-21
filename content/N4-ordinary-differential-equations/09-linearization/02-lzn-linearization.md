---
title: The linearization
---

Near an equilibrium $\mathbf{p}$ the field $\mathbf{f}$ is small, and its best linear approximation is given by the Jacobian matrix. In the coordinate $\mathbf{y} = \mathbf{x} - \mathbf{p}$ the system becomes a linear system plus a small error. This section defines the linear system and shows that it describes the flow near $\mathbf{p}$ for each fixed time.

## The Jacobian matrix at an equilibrium

Let $\mathbf{p}$ be an equilibrium of @eq:lzn-system and let $A = D\mathbf{f}(\mathbf{p})$ be the Jacobian matrix of $\mathbf{f}$ at $\mathbf{p}$ (@def:jacobian-matrix). By @thm:jacobian-represents-derivative and $\mathbf{f}(\mathbf{p}) = \mathbf{0}$,
$$ \mathbf{f}(\mathbf{p} + \mathbf{y}) = A \mathbf{y} + \mathbf{r}(\mathbf{y}) , \qquad \frac{|\mathbf{r}(\mathbf{y})|}{|\mathbf{y}|} \to 0 \quad \text{as } \mathbf{y} \to \mathbf{0} . $$ {#eq:lzn-remainder}
So $\mathbf{x} = \mathbf{p} + \mathbf{y}$ solves @eq:lzn-system exactly when $\mathbf{y}' = A\mathbf{y} + \mathbf{r}(\mathbf{y})$, and for small $\mathbf{y}$ the term $\mathbf{r}(\mathbf{y})$ is small compared with $A\mathbf{y}$.

::: definition def:lzn-linearization (Linearization)
Let $\mathbf{p}$ be an equilibrium of $\mathbf{x}' = \mathbf{f}(\mathbf{x})$, with $\mathbf{f}$ of class $C^1$. The linear system
$$ \mathbf{y}' = A \mathbf{y} , \qquad A = D\mathbf{f}(\mathbf{p}) , $$ {#eq:lzn-linear}
is the **linearization** of the system at $\mathbf{p}$.
:::

::: lean def:lzn-linearization
:::

In the plane the type of the linearization follows from the trace and the determinant of $A$ by @thm:lsys-classification. The rest of the chapter asks when this type is also the type of the nonlinear system near $\mathbf{p}$.

::: example ex:lzn-pendulum-linear (The pendulum, linearized)
For the pendulum @eq:lzn-pendulum,
$$ D\mathbf{f}(x_1, x_2) = \begin{pmatrix} 0 & 1 \\ -\cos x_1 & -c \end{pmatrix} . $$
At $(0, 0)$ the matrix has the trace $T = -c$ and the determinant $D = 1$. For $0 < c < 2$ we have $D > T^2/4$ and $T < 0$, so the linearization is a stable focus. For $c = \frac12$ the eigenvalues are $-\frac14 \pm i\frac{\sqrt{15}}{4}$. At $(\pi, 0)$ the matrix is $\begin{pmatrix} 0 & 1 \\ 1 & -c \end{pmatrix}$ with $D = -1 < 0$, a saddle for every $c$, with the eigenvalues $\frac12 \big( -c \pm \sqrt{c^2 + 4} \big)$. These are the middle and right panels of @fig:lzn-opening.
:::

::: example ex:lzn-competition-linear (The competing species, linearized)
For @eq:lzn-competition,
$$ D\mathbf{f}(x, y) = \begin{pmatrix} 3 - 2x - 2y & -2x \\ -y & 2 - x - 2y \end{pmatrix} . $$
At $(0, 0)$ it is $\operatorname{diag}(3, 2)$, an unstable node. At $(3, 0)$ it is $\begin{pmatrix} -3 & -6 \\ 0 & -1 \end{pmatrix}$, with the eigenvalues $-3$ and $-1$, a stable node. At $(0, 2)$ it is $\begin{pmatrix} -1 & 0 \\ -2 & -2 \end{pmatrix}$, with the eigenvalues $-1$ and $-2$, again a stable node. At $(1, 1)$ it is $\begin{pmatrix} -1 & -2 \\ -1 & -1 \end{pmatrix}$, with $D = -1$, a saddle with the eigenvalues $-1 \pm \sqrt2$. These types match @fig:lzn-competition.
:::

For the SIR model the Jacobian matrix of $(S, I) \mapsto (-\beta S I, \beta S I - \gamma I)$ at an equilibrium $(S_0, 0)$ is
$$ \begin{pmatrix} 0 & -\beta S_0 \\ 0 & \beta S_0 - \gamma \end{pmatrix} , $$
with the eigenvalues $0$ and $\beta S_0 - \gamma$. The eigenvalue $0$ belongs to the direction of the line of equilibria. The other eigenvalue is positive exactly above the threshold, $S_0 > \rho$. A linearization with the eigenvalue $0$ is not one of the four types of @thm:lsys-classification, and it will not be covered by the theorems of this chapter.

## The derivative of the flow

The flow $\varphi_t$ of @eq:lzn-system is of class $C^1$, and its derivative $D\varphi_t(\boldsymbol{\xi})$ solves the variational equation along the solution through $\boldsymbol{\xi}$ (@thm:dep-differentiable). At an equilibrium this solution is constant, and the variational equation has constant coefficients.

::: proposition prop:lzn-flow-derivative (The derivative of the flow at an equilibrium)
Let $\mathbf{p}$ be an equilibrium of @eq:lzn-system and $A = D\mathbf{f}(\mathbf{p})$. For each $t \in \mathbb{R}$ the time-$t$ map $\varphi_t$ is defined and of class $C^1$ on a neighbourhood of $\mathbf{p}$, and
$$ D\varphi_t(\mathbf{p}) = e^{tA} . $$
So $\varphi_t(\mathbf{p} + \mathbf{y}) = \mathbf{p} + e^{tA} \mathbf{y} + o(|\mathbf{y}|)$ as $\mathbf{y} \to \mathbf{0}$, for each fixed $t$.
:::

::: proof
The solution through $\mathbf{p}$ is constant and exists for all $t$, so $(t, \mathbf{p})$ lies in the domain $\Omega$ of the flow. This domain is open by @prop:dep-flow-continuous, and the flow is of class $C^1$ on it by @thm:dep-differentiable. So $\varphi_t$ is defined and of class $C^1$ on a neighbourhood of $\mathbf{p}$. By the same theorem $X(t) = D\varphi_t(\mathbf{p})$ solves the variational equation @eq:dep-variational along $t \mapsto \varphi_t(\mathbf{p}) = \mathbf{p}$, that is $X' = D\mathbf{f}(\mathbf{p}) X = A X$ with $X(0) = I$. The solution of this linear system is $X(t) = e^{tA}$ by @thm:lsys-exp-solution. The last statement is the definition of the derivative.
:::

So, to first order, the flow near $\mathbf{p}$ is the flow of the linearization. @fig:lzn-zoom shows what this means at the saddle $(\pi, 0)$ of the damped pendulum. In a large window the curves of points that tend to the saddle, or come from it, bend away from the eigenvector lines. In smaller and smaller windows the nonlinear portrait looks more and more like the linear saddle of @fig:lzn-opening.

::: figure fig:lzn-zoom {fig=n4-lzn-zoom width=1.0}
The damped pendulum @eq:lzn-pendulum with $c = \frac12$ near the saddle $(\pi, 0)$, in the coordinates $(x_1 - \pi, x_2)$, in windows of half-width $3$, $0.6$ and $0.1$. The accent curves are the orbits that tend to the saddle (solid) and that leave it (dashed). The muted dashed lines are the eigenvector lines of the linearization. In the smallest window the two pictures cannot be told apart.
:::

The proposition is a statement for one $t$ at a time. The error $o(|\mathbf{y}|)$ depends on $t$, and for a saddle it grows with $t$, since $e^{tA}$ itself grows. So the proposition does not by itself say where a solution goes as $t \to \infty$. For that we need estimates that hold for all $t \ge 0$ at once. The next section gives them when all eigenvalues of $A$ have negative real part.

::: check chk:lzn-linearization
1. Find the linearization of $x' = \sin x + y$, $y' = x y - y$ at the origin.
2. For the pendulum with $c = 3$, which type does the linearization at $(0, 0)$ have?
3. For $x' = -x$, $y' = y + x^2$, compute $D\varphi_t(\mathbf{0})$ with @prop:lzn-flow-derivative.
:::
