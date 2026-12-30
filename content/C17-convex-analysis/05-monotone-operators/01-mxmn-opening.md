---
title: The step that spirals out
---

We compute the two sequences at the head of the chapter, and we find the property of the rotation that makes the implicit step work.

## Two steps for the rotation

Let $A x = (-x_2, x_1)$ on $\mathbb{R}^2$. Then $\lVert A x \rVert = \lVert x \rVert$ and $\langle x, A x \rangle = 0$ for each $x$. Fix $\lambda > 0$. The explicit step is $x \mapsto x - \lambda A x$, and
$$ \lVert x - \lambda A x \rVert^2 = \lVert x \rVert^2 - 2 \lambda \langle x, A x \rangle + \lambda^2 \lVert A x \rVert^2 = (1 + \lambda^2) \lVert x \rVert^2 . $$
So each explicit step multiplies the norm by $(1 + \lambda^2)^{1/2}$, and the sequence leaves the zero $0$ of $A$ for every $\lambda > 0$.

The implicit step maps $x$ to the solution $y$ of $y + \lambda A y = x$. The same computation gives $\lVert x \rVert^2 = (1 + \lambda^2) \lVert y \rVert^2$. So each implicit step divides the norm by $(1 + \lambda^2)^{1/2}$, and the sequence tends to $0$ for every $\lambda > 0$. In matrices,
$$ I + \lambda A = \begin{pmatrix} 1 & -\lambda \\ \lambda & 1 \end{pmatrix} , \qquad (I + \lambda A)^{-1} = \frac{1}{1 + \lambda^2} \begin{pmatrix} 1 & \lambda \\ -\lambda & 1 \end{pmatrix} . $$ {#eq:mxmn-rotation-resolvent}
The inverse is $(1 + \lambda^2)^{-1/2}$ times a rotation by the angle $-\arctan \lambda$. The functions `ExplicitSteps` and `ImplicitEuler` of the package give the norms $3.0518$ and $0.3277$ after ten steps with $\lambda = 0.5$, as in @fig:mxmn-spiral.

## What makes the implicit step work

Let $T$ be any map of a real Hilbert space $H$ into itself, with
$$ \langle T x - T x', x - x' \rangle \ge 0 \qquad \text{for all } x, x' \in H . $$ {#eq:mxmn-opening-monotone}
Let $y + \lambda T y = x$ and $y' + \lambda T y' = x'$. Expand the square of $x - x' = (y - y') + \lambda (T y - T y')$:
$$ \lVert x - x' \rVert^2 = \lVert y - y' \rVert^2 + 2 \lambda \langle y - y', T y - T y' \rangle + \lambda^2 \lVert T y - T y' \rVert^2 \ge \lVert y - y' \rVert^2 . $$
So the implicit step is nonexpansive, and it fixes each zero $z$ of $T$. Hence $\lVert y - z \rVert \le \lVert x - z \rVert$: the implicit step never moves away from a zero. For the explicit step the middle term has the sign $-$, and for the rotation it is $0$. So the last term $\lambda^2 \lVert A x - A x' \rVert^2$ makes the distance grow.

Two questions remain. First, the equation $y + \lambda T y = x$ needs a solution. For the rotation the matrix $I + \lambda A$ is invertible, but for an operator on $H$ this is a theorem: @thm:mxmn-minty. Second, a nonexpansive step need not reach a zero. Take the implicit steps with the sizes $\lambda_k = 1/k$. Since $\prod_{k \ge 1} (1 + 1/k^2) = \sinh(\pi)/\pi$, the norms decrease to
$$ \prod_{k \ge 1} (1 + k^{-2})^{-1/2} = \Bigl( \frac{\pi}{\sinh \pi} \Bigr)^{1/2} = 0.5216 , $$
and not to $0$. The sum $\sum \lambda_k^2$ is finite here. @thm:mxmn-proximal-point proves that $\sum \lambda_k^2 = \infty$ is enough for weak convergence to a zero.

## The plan of the chapter

Condition @eq:mxmn-opening-monotone makes sense for set-valued operators. The subdifferential $\partial f$ of Chapter 3 is one, and its implicit step is the [[proximal-operator|proximal operator]] of C4. @sec:mxmn-monotone defines monotone and maximally monotone operators. @sec:mxmn-resolvents studies the implicit step $(I + \lambda A)^{-1}$, and @sec:mxmn-subdifferential the case $A = \partial f$. @sec:mxmn-sums and @sec:mxmn-browder-minty treat sums and equations. @sec:mxmn-fejer and @sec:mxmn-splitting prove convergence of the iterations, and @sec:mxmn-flow lets the step size tend to $0$.

::: check chk:mxmn-opening
1. For the rotation and $\lambda = 1$, compute $(I + A)^{-1} (2, 0)$ and its norm.
2. Let $T x = 2x$ on $\mathbb{R}$. For which $\lambda > 0$ does the explicit step $x \mapsto x - \lambda T x$ decrease $\lvert x \rvert$ for all $x \ne 0$?
3. Show that the implicit step for $T x = 2x$ on $\mathbb{R}$ divides $\lvert x \rvert$ by $1 + 2 \lambda$.
:::
