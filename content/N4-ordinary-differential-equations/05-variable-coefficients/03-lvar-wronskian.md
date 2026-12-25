---
title: The Wronskian and Abel's formula
---

By @thm:lvar-dimension, $n$ solutions form a fundamental system exactly when their values at one point are independent, and this is a test by a determinant. Abel's formula says how this determinant changes with the time. It needs no knowledge of the solutions, only the trace of $A$.

## The Wronskian

::: definition def:lvar-wronskian (Wronskian)
The **Wronskian** of $n$ functions $\mathbf{x}_1, \dots, \mathbf{x}_n \colon J \to \mathbb{R}^n$ is the function
$$ W(t) = \det \big[ \mathbf{x}_1(t) \; \cdots \; \mathbf{x}_n(t) \big] . $$
The Wronskian of $n$ functions $y_1, \dots, y_n \colon J \to \mathbb{R}$ of class $C^{n-1}$ is
$$ W(y_1, \dots, y_n)(t) = \det \begin{bmatrix} y_1(t) & \cdots & y_n(t) \\ y_1'(t) & \cdots & y_n'(t) \\ \vdots & & \vdots \\ y_1^{(n-1)}(t) & \cdots & y_n^{(n-1)}(t) \end{bmatrix} . $$ {#eq:lvar-wronskian-scalar}
:::

::: lean def:lvar-wronskian
:::

The second form is the first one for the vectors $(y_k, y_k', \dots, y_k^{(n-1)})$, which are the states of the companion system. For two functions, $W(y_1, y_2) = y_1 y_2' - y_1' y_2$. For $n$ vectors in $\mathbb{R}^n$ the determinant is the signed volume of the box that they span, so $W(t)$ is the signed volume of the box spanned by the solution vectors at the time $t$.

## Abel's formula

::: theorem thm:lvar-abel (Abel's formula) {lean="none: this library has only the formula for two solutions of an equation of second order, not for a linear system"}
Let $X$ be a solution of $X' = A(t) X$ on $J$, and let $W = \det X$. For $s, t \in J$,
$$ W(t) = W(s) \exp \int_s^t \operatorname{tr} A(r) \, dr . $$ {#eq:lvar-abel}
For $n$ solutions $y_1, \dots, y_n$ of @eq:lvar-order-n with $g = 0$,
$$ W(y_1, \dots, y_n)(t) = W(y_1, \dots, y_n)(s) \exp \Big( -\int_s^t p_{n-1}(r) \, dr \Big) . $$ {#eq:lvar-abel-order-n}
:::

::: proof
The first statement is @lem:dep-det of Chapter 4, which differentiates the determinant row by row. For the second, the vectors $(y_k, \dots, y_k^{(n-1)})$ solve the companion system. The companion matrix has the entries $1$ above the diagonal and the last row $(-p_0, \dots, -p_{n-1})$, so its only nonzero diagonal entry is $-p_{n-1}$ and its trace is $-p_{n-1}$.
:::

For an equation of second order $y'' + p(t) y' + q(t) y = 0$ the formula reads
$$ y_1 y_2' - y_1' y_2 = C \exp\Big( -\int p \Big) , $$ {#eq:lvar-abel-two}
and this is the form in which Abel found it (@exr:lvar-abel-direct). The coefficient $q$ does not appear. In particular, if $p = 0$, as for $y'' + q(t) y = 0$, then the Wronskian of two solutions is constant.

::: proposition prop:lvar-wronskian-zero (A Wronskian of solutions has no zero, or is zero) {lean="none: this library has only the case of two solutions of an equation of order two, not the general case"}
Let $\mathbf{x}_1, \dots, \mathbf{x}_n$ be solutions of @eq:lvar-homogeneous on $J$ with the Wronskian $W$. Either $W(t) = 0$ for all $t \in J$, or $W(t) \ne 0$ for all $t \in J$. The second case holds exactly when $\mathbf{x}_1, \dots, \mathbf{x}_n$ is a fundamental system. The same holds for $n$ solutions of a homogeneous equation of order $n$.
:::

::: proof
The exponential in @eq:lvar-abel has no zero, so $W(t) = 0$ for one $t$ implies $W = 0$ everywhere. By @thm:lvar-dimension the solutions are a basis exactly when their values at one point are a basis of $\mathbb{R}^n$, that is, when $W$ does not vanish there. For an equation of order $n$ apply this to the companion system.
:::

::: example ex:lvar-airy-wronskian (The Wronskian of the Airy functions)
Airy's equation $y'' - ty = 0$ has $p_1 = 0$, so $W(\mathrm{Ai}, \mathrm{Bi})$ is constant. At $t = 0$ it is
$$ \mathrm{Ai}(0) \, \mathrm{Bi}'(0) - \mathrm{Ai}'(0) \, \mathrm{Bi}(0) = 0.35503 \cdot 0.44829 + 0.25882 \cdot 0.61493 = 0.31831 , $$
which is $1/\pi$ to five digits. Chapter 6 proves $W(\mathrm{Ai}, \mathrm{Bi}) = 1/\pi$ from the exact values. This is the determinant of the system for $c_1, c_2$ in @sec:lvar-solution-space. For large $t > 0$ the identity says that $\mathrm{Bi}$ must grow at the rate at which $\mathrm{Ai}$ decays, since $\mathrm{Ai}\,\mathrm{Bi}' - \mathrm{Ai}'\,\mathrm{Bi}$ stays equal to $1/\pi$.
:::

@fig:lvar-wronskian shows the meaning of the formula for $y'' + \frac{t}{4} y' + y = 0$. Here $p = t/4$, so $W(t) = W(0) e^{-t^2/8}$. The parallelogram spanned by the two solution vectors turns and changes its shape, and its area shrinks by exactly this factor.

::: figure fig:lvar-wronskian {fig=n4-lvar-wronskian width=0.95}
The solutions $y_1$, $y_2$ of $y'' + \frac{t}{4} y' + y = 0$ with $(y_1, y_1')(0) = (1, 0)$ and $(y_2, y_2')(0) = (0, 1)$. Each panel shows the vectors $(y_1, y_1')$ and $(y_2, y_2')$ in the $(y, y')$ plane and the parallelogram that they span, at $t = 0$, $1.5$ and $3$. The areas are $1$, $0.755$ and $0.325$, the values of $e^{-t^2/8}$, as Abel's formula predicts.
:::

## Functions that are not solutions

For arbitrary functions only one direction remains. If $W(y_1, \dots, y_n)(t_0) \ne 0$ at one point, then the functions are independent. A relation $\sum c_k y_k = 0$ on $J$ can be differentiated $n - 1$ times. This gives a linear system for the $c_k$ with the matrix of @eq:lvar-wronskian-scalar at $t_0$, so all $c_k = 0$. The converse fails.

::: example ex:lvar-wronskian-counter (Independent functions with Wronskian zero)
Let $y_1(t) = t^3$ and $y_2(t) = t^2 |t|$ on $\mathbb{R}$. Both are of class $C^2$, with $y_2' = 3t|t|$ and $y_2'' = 6|t|$. Their Wronskian is
$$ t^3 \cdot 3t|t| - 3t^2 \cdot t^2 |t| = 0 \qquad \text{for all } t . $$
But they are independent on $\mathbb{R}$: $y_2 = y_1$ for $t > 0$ and $y_2 = -y_1$ for $t < 0$, so no single constant $c$ gives $y_2 = c y_1$. By @prop:lvar-wronskian-zero they are not two solutions of one equation $y'' + p y' + q y = 0$ with continuous $p$ and $q$ on $\mathbb{R}$.
:::

::: check chk:lvar-wronskian
1. Compute $W(1, t, t^2)$.
2. Two solutions of $y'' + \frac{1}{t} y' + q(t) y = 0$ on $(0, \infty)$ have $W(1) = 2$. Find $W(t)$.
3. Can $\sin t$ and $t \sin t$ be solutions of one equation $y'' + p(t) y' + q(t) y = 0$ on $\mathbb{R}$ with continuous $p$ and $q$?
:::
