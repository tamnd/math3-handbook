---
title: Two brooms on one cart
---

A cart carries two inverted pendulums side by side, as in @fig:ctrb-two-pendulums. The rods have the lengths $\ell_1$ and $\ell_2$, and they turn about axes on the cart. The control $u$ is the acceleration of the cart. For small angles each rod obeys the equation of the broom of Chapter 1,
$$ \theta_1'' = \frac{g}{\ell_1} \theta_1 - \frac{u}{\ell_1} , \qquad \theta_2'' = \frac{g}{\ell_2} \theta_2 - \frac{u}{\ell_2} , $$ {#eq:ctrb-pendulums}
where $g$ is the acceleration of gravity. Both rods feel the same $u$. Can one cart bring both rods to rest at the top from each start of this linear model?

## Equal rods

Let $\ell_1 = \ell_2 = \ell$, and put $\delta = \theta_1 - \theta_2$. Subtract the two equations of @eq:ctrb-pendulums. The control cancels, and
$$ \delta'' = \frac{g}{\ell} \delta . $$
So $\delta(t) = \delta(0) \cosh(\omega t) + \delta'(0) \sinh(\omega t) / \omega$ with $\omega = \sqrt{g / \ell}$, for each control. If $\delta(0) = 1$ and $\delta'(0) = 0$, then $\delta(t) \ge 1$ for all $t \ge 0$, and the two rods are never both upright. No control can change this. Two equal rods make one rod that the cart moves and one difference that the cart cannot touch.

## Different rods

Now let $\ell_1 \ne \ell_2$. With the state $x = (\theta_1, \theta_1', \theta_2, \theta_2')$ the system is $x' = Ax + bu$, where we put $a_i = g / \ell_i$ and $c_i = 1 / \ell_i$ and
$$ A = \begin{bmatrix} 0 & 1 & 0 & 0 \\ a_1 & 0 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & a_2 & 0 \end{bmatrix} , \qquad b = -\begin{bmatrix} 0 \\ c_1 \\ 0 \\ c_2 \end{bmatrix} . $$
The difference $\delta$ is now not free of $u$, but this does not yet show that $u$ can steer it. @sec:ctrb-kalman proves that one number decides: the system can be steered from each state to each state if and only if the $4 \times 4$ matrix $[b, Ab, A^2 b, A^3 b]$ is invertible. This section computes that number.

::: example ex:ctrb-pendulum-determinant (The determinant of the two pendulums)
Multiply by $A$ three times:
$$ Ab = -\begin{bmatrix} c_1 \\ 0 \\ c_2 \\ 0 \end{bmatrix} , \qquad A^2 b = -\begin{bmatrix} 0 \\ a_1 c_1 \\ 0 \\ a_2 c_2 \end{bmatrix} , \qquad A^3 b = -\begin{bmatrix} a_1 c_1 \\ 0 \\ a_2 c_2 \\ 0 \end{bmatrix} . $$
The four columns each carry the factor $-1$, and $(-1)^4 = 1$. Put the rows in the order $2, 4, 1, 3$, a cycle of length four with the sign $-1$. Put the columns in the order $1, 3, 2, 4$, one swap with the sign $-1$. The two signs cancel, and the matrix becomes block diagonal with two equal blocks
$$ N = \begin{bmatrix} c_1 & a_1 c_1 \\ c_2 & a_2 c_2 \end{bmatrix} , \qquad \det N = c_1 c_2 (a_2 - a_1) = \frac{g (\ell_1 - \ell_2)}{\ell_1^2 \ell_2^2} . $$
So
$$ \det [b, Ab, A^2 b, A^3 b] = (\det N)^2 = \frac{g^2 (\ell_1 - \ell_2)^2}{\ell_1^4 \ell_2^4} . $$ {#eq:ctrb-pendulum-det}
It is $0$ exactly when $\ell_1 = \ell_2$. For $\ell_1 = 1 \, \mathrm{m}$, $\ell_2 = 0.5 \, \mathrm{m}$ and $g = 9.81 \, \mathrm{m/s^2}$ the value is $384.9444$, and the program of this chapter (`examples/C24/linsys`) gets the same value from the matrix.
:::

The number in @eq:ctrb-pendulum-det is small when the lengths are close. Then the rods can still be balanced, but the controls must be large. @sec:ctrb-cost makes this precise with the energy of the least control. The example also shows the pattern of the whole chapter. A control acts on the state through $b$ in the first instant, through $Ab$ in the next order of time, and so on. The system can be steered everywhere when these directions span $\mathbb{R}^n$.

::: check chk:ctrb-opening
1. For $\ell_1 = \ell_2$, which combination of the states does the control not reach? Give it as a function of $x$.
2. Compute the value of @eq:ctrb-pendulum-det for $\ell_1 = 2 \, \mathrm{m}$, $\ell_2 = 3 \, \mathrm{m}$ and $g = 9.81 \, \mathrm{m/s^2}$.
3. Add a third pendulum of the length $\ell_3$. Without a computation, which condition on the three lengths do you expect?
:::
