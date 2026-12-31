---
title: Exercises
---

::: exercise exr:obsv-three-pairs {level=1}
Which of these pairs are observable? Find $N(C, A)$ for each.

1. $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$, $C = \begin{bmatrix} 0 & 1 \end{bmatrix}$.
2. $A = \begin{bmatrix} 1 & 0 \\ 0 & 2 \end{bmatrix}$, $C = \begin{bmatrix} 1 & 1 \end{bmatrix}$.
3. $A = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$, $C = \begin{bmatrix} 0 & 1 \end{bmatrix}$.
:::

::: exercise exr:obsv-mass-spring {level=1}
A mass $m > 0$ on a spring with the constant $k > 0$ and a damper with the constant $c \ge 0$ obeys $m x'' + c x' + k x = u$, and we measure $y = x$. Write the system with the state $(x, x')$, and compute $G(s)$.
:::

::: exercise exr:obsv-tanks {level=1}
Three tanks in a chain obey $x_1' = -x_1 + u$, $x_2' = x_1 - x_2$, $x_3' = x_2 - x_3$. Which single output $y = x_i$ gives an observable pair? Find $N$ for the other two.
:::

::: exercise exr:obsv-diagonal-parts {level=1}
Let $A = \operatorname{diag}(-1, -2, -3, -4)$, $B = (1, 1, 0, 0)^{\mathsf T}$ and $C = \begin{bmatrix} 1 & 0 & 1 & 0 \end{bmatrix}$. Find $R$, $N$ and the four parts of @thm:obsv-four-parts, and compute $G(s)$.
:::

::: exercise exr:obsv-discrete-duality {level=2}
For $x_{k+1} = A x_k + B u_k$, show that each state is reached from $0$ in $n$ steps if and only if the outputs $y_k = B^{\mathsf T} (A^{\mathsf T})^k p$ for $k = 0, \dots, n - 1$ determine $p \in \mathbb{R}^n$.
:::

::: exercise exr:obsv-invariant-direct {level=2}
Prove from @eq:obsv-kernels, without the matrix $\mathcal{O}(C, A)$, that $z \in N$ implies $Az \in N$. Use the derivative of $t \mapsto C e^{At} z$.
:::

::: exercise exr:obsv-known-control {level=2}
For the car $x_1' = x_2$, $x_2' = u$, $y = x_1$ with the control $u = 1$ on $[0, 1]$ we measure $y(t) = 1 + 2t + t^2/2$. Find $x^0$ with @eq:obsv-recover.
:::

::: exercise exr:obsv-output-injection {level=2}
Show that $(C, A)$ and $(C, A + LC)$ have the same unobservable subspace for each real $n \times p$ matrix $L$.
:::

::: exercise exr:obsv-double-integrator-forms {level=2}
The systems $\bigl( \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}, e_2, e_1^{\mathsf T} \bigr)$ and $\bigl( \begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix}, e_1, e_2^{\mathsf T} \bigr)$ both realize $1/s^2$. Show that both are minimal, and find the matrix $T$ of @thm:obsv-minimal.
:::

::: exercise exr:obsv-noisy-ho-kalman {level=2 compute=true}
Take the data with noise of @fig:obsv-hankel. The matrices $H_{9,9}$ and $H^\sigma_{9,9}$ use $h_1, \dots, h_{18}$. Build $A$, $B$, $C$ of dimension $3$ from them with the factors of the singular value decomposition, and compare the eigenvalues of $A$ with $0.8$, $0.5$ and $-0.6$. What happens with the dimension $4$?
:::

::: exercise exr:obsv-detectable-pair {level=2}
Let $A = \operatorname{diag}(-1, 2)$ and $C = \begin{bmatrix} c_1 & c_2 \end{bmatrix}$. For which $c$ is the pair detectable, and for which is it observable?
:::

::: exercise exr:obsv-four-entries {level=2}
Find the least dimension of a realization of the $2 \times 2$ matrix $G$ whose four entries are $1/(s + 1)$, and give a minimal realization.
:::

::: exercise exr:obsv-two-output-samples {level=3}
Two oscillators $x_1' = x_2$, $x_2' = -x_1$ and $x_3' = x_4$, $x_4' = -x_3$ are measured by $y = (x_1, x_3)$. Show that the two samples $y(0)$ and $y(h)$ fix the start when $h$ is not a multiple of $\pi$. Why do $p$ outputs always need at least $n/p$ samples?
:::

::: exercise exr:obsv-square {level=3}
Show that $(C, A)$ is observable if $(C, A^2)$ is. Give an observable pair $(C, A)$ for which $(C, A^2)$ is not observable.
:::

::: exercise exr:obsv-cube {level=3}
Let $n = 1$, $x' = 0$ and $y = x^3$. Show that the hypothesis of @thm:obsv-nonlinear fails at $x^0 = 0$, and that different starts still give different outputs.
:::

::: exercise exr:obsv-harmonic {level=3}
Let $h_k = 1/k$. Show that $\operatorname{rank} H_{r,r} = r$ for each $r$, so no system realizes this sequence. Hint: $1/(i + j - 1) = \int_0^1 t^{i + j - 2} \, dt$.
:::

::: exercise exr:obsv-lean-kernel {level=2 lean=true}
In Lean with Mathlib, let $A$ be a real $2 \times 2$ matrix, $C$ a real $p \times 2$ matrix and $v \in \mathbb{R}^2$ with $Cv = 0$ and $CAv = 0$. Prove that $CA(Av) = 0$, so that the kernel of the matrix with the blocks $C$ and $CA$ is invariant under $A$. Use `Matrix.mulVec`, and the formula $A^2 = (\operatorname{tr} A) A - (\det A) I$ or `Matrix.aeval_self_charpoly`.
:::

## Talk about it

- A station that measures only the radius of the satellite misses the angle. What would you add to it, and how would you check the choice before you build it?
- Near $h = \pi$ the oscillator is observable from its samples, but the recovery divides by $\sin h$. Where else in this chapter does a number that is not $0$ still cause trouble?
- @fig:obsv-hankel shows a clear gap. What would you do if the singular values fell slowly with no gap?
