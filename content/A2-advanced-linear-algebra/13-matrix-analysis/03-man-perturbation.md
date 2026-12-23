---
title: Perturbation of linear systems
---

A computer stores $A$ and $b$ with relative errors near $10^{-16}$ and rounds at each step. So the computed solution of $Ax = b$ is the exact solution of a nearby system, at best. This section answers two questions. How far is the solution of a nearby system from $x$? And how near is the system that a given $y$ solves exactly? A1 bounded the effect of a change in $b$ only, in @eq:condition-bound. Here $A$ changes too, and the norm can be any operator norm.

For an invertible $A$ and an operator norm, the condition number is $\kappa(A) = \lVert A \rVert \, \lVert A^{-1} \rVert$. For the 2-norm this is $\sigma_1 / \sigma_n$, the number of @def:condition-number, and we write $\kappa_1$, $\kappa_2$ and $\kappa_\infty$ when the norm matters. Always $\kappa(A) \ge 1$, since $1 = \lVert I \rVert \le \lVert A \rVert \, \lVert A^{-1} \rVert$.

::: lemma lem:man-near-invertible (Matrices near an invertible matrix)
Let $A$ be invertible and $\lVert A^{-1} \rVert \, \lVert E \rVert < 1$ in an operator norm. Then $A + E$ is invertible, and
$$ \lVert (A + E)^{-1} \rVert \le \frac{\lVert A^{-1} \rVert}{1 - \lVert A^{-1} \rVert \, \lVert E \rVert} . $$
:::

::: proof
Write $A + E = A (I + A^{-1} E)$. Since $\lVert -A^{-1} E \rVert \le \lVert A^{-1} \rVert \, \lVert E \rVert < 1$, @prop:man-neumann shows that $I + A^{-1} E$ is invertible, with the inverse of norm at most $1 / (1 - \lVert A^{-1} \rVert \, \lVert E \rVert)$. Then $(A + E)^{-1} = (I + A^{-1} E)^{-1} A^{-1}$.
:::

::: lean lem:man-near-invertible
:::

So every matrix $A + E$ with $\lVert E \rVert / \lVert A \rVert < 1 / \kappa(A)$ is invertible: $1 / \kappa(A)$ is a lower bound for the relative distance from $A$ to the singular matrices. For the 2-norm it is the distance, as A1 found with the theorem of Eckart and Young.

::: theorem thm:man-perturbation (Perturbation of a linear system) {lean="none: the proof needs the Neumann series bound for the inverse of A plus E in an operator norm, and it is long"}
Let $A$ be invertible, $Ax = b$ with $b \ne 0$, and $(A + E) y = b + e$, in an operator norm with $\kappa(A) \lVert E \rVert / \lVert A \rVert < 1$. Then
$$ \frac{\lVert y - x \rVert}{\lVert x \rVert} \le \frac{\kappa(A)}{1 - \kappa(A) \lVert E \rVert / \lVert A \rVert} \left( \frac{\lVert E \rVert}{\lVert A \rVert} + \frac{\lVert e \rVert}{\lVert b \rVert} \right) . $$ {#eq:man-perturbation}
:::

::: proof
Subtract $Ax = b$ from $(A + E) y = b + e$ to get $(A + E)(y - x) = e - E x$. By @lem:man-near-invertible,
$$ \lVert y - x \rVert \le \frac{\lVert A^{-1} \rVert}{1 - \lVert A^{-1} \rVert \, \lVert E \rVert} \left( \lVert e \rVert + \lVert E \rVert \, \lVert x \rVert \right) . $$
Divide by $\lVert x \rVert$, and use $\lVert b \rVert \le \lVert A \rVert \, \lVert x \rVert$ in the form $\lVert e \rVert / \lVert x \rVert \le \lVert A \rVert \, \lVert e \rVert / \lVert b \rVert$. Then write $\lVert A^{-1} \rVert = \kappa(A) / \lVert A \rVert$.
:::

When the relative changes of the data are small, the factor in front is close to $\kappa(A)$. So the relative error of the solution is at most about $\kappa(A)$ times the relative error of the data. @fig:man-perturbed-solutions shows the bound at work. The direction in which the solutions spread is the direction that $A$ shrinks the most.

::: figure fig:man-perturbed-solutions {fig=a2-man-perturbed-solutions width=0.95}
The solutions $y$ of $(A + E) y = b$ for 400 random $E$ with $\lVert E \rVert_2 = 0.01$, with $b = A(1, 1)$, so that $x = (1, 1)$. (a) $A = \begin{bmatrix} 1 & 0.2 \\ 0.2 & 1 \end{bmatrix}$ with $\kappa_2 = 1.5$: a small round cloud. (b) $A = \begin{bmatrix} 1 & 0.9 \\ 0.9 & 1 \end{bmatrix}$ with $\kappa_2 = 19$: a thin cloud along $(1, -1)$, about eight times longer. Every $y$ obeys @eq:man-perturbation.
:::

## The residual and the backward error

Let $y$ be a computed solution. The error $y - x$ is unknown, but the residual $r = b - Ay$ of @def:residual costs one product. Since $A(x - y) = r$, we get $\lVert x - y \rVert \le \lVert A^{-1} \rVert \, \lVert r \rVert$, and with $\lVert b \rVert \le \lVert A \rVert \, \lVert x \rVert$,
$$ \frac{\lVert y - x \rVert}{\lVert x \rVert} \le \kappa(A) \frac{\lVert r \rVert}{\lVert b \rVert} . $$ {#eq:man-residual-bound}
A small residual does not mean a small error when $\kappa(A)$ is large. The residual measures something else, the backward error.

::: proposition prop:man-backward-error (Backward error of a solution) {lean="none: this library has not stated it yet: the proof is a computation with the rank one matrix r times y star"}
Let $y \ne 0$ and $r = b - Ay$. The matrix $E = r y^* / \lVert y \rVert_2^2$ has $(A + E) y = b$ and $\lVert E \rVert_2 = \lVert r \rVert_2 / \lVert y \rVert_2$, and every $E'$ with $(A + E') y = b$ has $\lVert E' \rVert_2 \ge \lVert r \rVert_2 / \lVert y \rVert_2$.
:::

::: proof
$E y = r \, (y^* y) / \lVert y \rVert_2^2 = r$, so $(A + E) y = Ay + r = b$. For a unit vector $z$, $\lVert E z \rVert_2 = |y^* z| \, \lVert r \rVert_2 / \lVert y \rVert_2^2$, which is largest for $z = y / \lVert y \rVert_2$ by the Cauchy-Schwarz inequality. If $(A + E') y = b$, then $E' y = r$ and $\lVert r \rVert_2 \le \lVert E' \rVert_2 \, \lVert y \rVert_2$.
:::

So $y$ solves exactly a system whose matrix differs from $A$ by the relative amount $\lVert r \rVert_2 / (\lVert A \rVert_2 \lVert y \rVert_2)$. A method that always makes this number of the size of the unit roundoff $u = 2^{-53} \approx 1.1 \times 10^{-16}$ is as good as the data allow. Chapter 14 calls such a method backward stable. By @thm:man-perturbation its error is then about $\kappa(A) u$, and @fig:man-error-bound shows this for Gaussian elimination with partial pivoting.

::: figure fig:man-error-bound {fig=a2-man-error-bound width=0.95}
Gaussian elimination with partial pivoting in `float64` on 41 matrices of order 12 with $\kappa_2$ from 1 to $10^{12}$. The relative residual (circles) stays near $u$ for every matrix. The relative error (dots) grows with $\kappa_2$ along the line $u \kappa_2$ (dashed), and it obeys @eq:man-residual-bound.
:::

## Estimating the condition number

The bounds need $\kappa(A)$, and $\lVert A^{-1} \rVert$ seems to need $A^{-1}$, which costs more than the solution itself. W. Hager found a way around this for the 1-norm [@hager1984]. The function $x \mapsto \lVert A^{-1} x \rVert_1$ is convex, and its largest value on the ball $\lVert x \rVert_1 \le 1$ is $\lVert A^{-1} \rVert_1$, reached at a corner $e_j$ by @eq:man-norm-formulas. Hager's method climbs from corner to corner with solves by $A$ and $A^{\mathsf T}$. Once the LU factors of A1 are known, each step costs about $n^2$ operations, and a few steps are enough. The function `Cond1Estimate` of `examples/A2/cond` does this. On the Hilbert matrices $H_2, \dots, H_{10}$ of A1 it finds the exact $\kappa_1$, from 27 up to $3.5 \times 10^{13}$. On 200 random matrices it was exact 177 times and never below 0.58 of the true value. That is enough to count lost digits.

::: check chk:man-perturbation
1. Find $\kappa_\infty(A)$ for $A = \begin{bmatrix} 1 & 1 \\ 1 & 1.01 \end{bmatrix}$.
2. A system with $\kappa(A) = 10^8$ has a computed solution with $\lVert r \rVert / \lVert b \rVert = 10^{-15}$. Bound the relative error.
3. Let $A = I$ and $b = (1, 1)$. Find the $E$ of least 2-norm with $(A + E) y = b$ for $y = (1, 0)$.
:::
