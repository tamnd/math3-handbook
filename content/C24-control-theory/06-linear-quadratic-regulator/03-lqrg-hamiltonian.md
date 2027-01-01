---
title: The Riccati equation is linear in disguise
---

In the example with $Q = -1$ at the end of @sec:lqrg-finite the solution was $p = -\tan(T - t)$, a quotient of $-\sin(T - t)$ and $\cos(T - t)$. These two functions solve a linear system: $X = \cos(T - t)$ and $Y = -\sin(T - t)$ satisfy $X' = -Y$, $Y' = X$, with $X(T) = 1$ and $Y(T) = 0$. The blow-up of $p$ is a zero of $X$. This section shows that each matrix Riccati equation is a quotient of this kind.

## The linear system behind the equation

::: proposition prop:lqrg-linear (Linear form of the Riccati equation) {lean="none: Mathlib has no matrix differential equations of this kind"}
Let the data satisfy the hypotheses of @thm:lqrg-finite, and let $X, Y \colon [0, T] \to \mathbb{R}^{n \times n}$ solve the linear system
$$ X' = A X - B R^{-1} B^{\mathsf T} Y , \qquad Y' = -Q X - A^{\mathsf T} Y , \qquad X(T) = I , \quad Y(T) = S . $$ {#eq:lqrg-linear}
Then $X(t)$ is invertible for each $t \in [0, T]$, and $P(t) = Y(t) X(t)^{-1}$ is the solution of @eq:lqrg-riccati.
:::

::: proof
Let $P$ be the solution from @thm:lqrg-finite, and let $\Phi$ solve $\Phi' = (A - B R^{-1} B^{\mathsf T} P) \Phi$ on $[0, T]$ with $\Phi(T) = I$. By @prop:fbck-linear, $\Phi(t)$ is the principal matrix solution from the time $T$ to the time $t$, and it is invertible. Put $\Psi = P \Phi$. By @eq:lqrg-riccati,
$$ \Psi' = P' \Phi + P \Phi' = -(A^{\mathsf T} P + Q) \Phi + P B R^{-1} B^{\mathsf T} P \Phi + P (A - B R^{-1} B^{\mathsf T} P) \Phi - P A \Phi , $$
and the terms with $B$ and with $PA$ cancel, so $\Psi' = -Q \Phi - A^{\mathsf T} \Psi$. Also $\Phi' = A \Phi - B R^{-1} B^{\mathsf T} \Psi$, $\Phi(T) = I$ and $\Psi(T) = S$. So $(\Phi, \Psi)$ solves @eq:lqrg-linear. A linear system with continuous coefficients has only one solution with given values at $T$, so $X = \Phi$ and $Y = \Psi$. Hence $X(t)$ is invertible and $Y X^{-1} = P$.
:::

The converse is a direct computation: on each interval where $X(t)$ is invertible, $Y X^{-1}$ solves @eq:lqrg-riccati, with no sign condition on $Q$ and $S$. For $x' = u$ with $Q = -1$ and $S = 0$ the system @eq:lqrg-linear is $X' = -Y$, $Y' = X$, which gives the functions of the opening. The Riccati solution exists exactly as long as $X$ has no zero, that is for $T - t < \pi/2$.

## Hamiltonian matrices

For constant data, @eq:lqrg-linear is $Z' = H Z$ with $Z = \begin{bmatrix} X \\ Y \end{bmatrix}$ and one constant matrix $H$ of size $2n$. This matrix has a special symmetry. Let
$$ J = \begin{bmatrix} 0 & I \\ -I & 0 \end{bmatrix} \in \mathbb{R}^{2n \times 2n} , \qquad J^{\mathsf T} = J^{-1} = -J . $$

::: definition def:lqrg-hamiltonian-matrix (Hamiltonian matrix) {lean="none: Mathlib has the symplectic group but not Hamiltonian matrices"}
A matrix $H \in \mathbb{R}^{2n \times 2n}$ is a **Hamiltonian matrix** if $J H$ is symmetric. For constant $A$, $B$, $Q$ and $R$ as in @thm:lqrg-finite, the Hamiltonian matrix of the problem is
$$ H = \begin{bmatrix} A & -B R^{-1} B^{\mathsf T} \\ -Q & -A^{\mathsf T} \end{bmatrix} . $$ {#eq:lqrg-hamiltonian}
:::

For @eq:lqrg-hamiltonian, $J H$ has the blocks $-Q$, $-A^{\mathsf T}$ in the first row and $-A$, $B R^{-1} B^{\mathsf T}$ in the second, and it is symmetric. In general, a matrix $\begin{bmatrix} A & G \\ -Q & -A^{\mathsf T} \end{bmatrix}$ is Hamiltonian if and only if $G$ and $Q$ are symmetric.

::: proposition prop:lqrg-pairs (Eigenvalues of a Hamiltonian matrix) {lean="none: Mathlib has no Hamiltonian matrices"}
Let $H \in \mathbb{R}^{2n \times 2n}$ be a Hamiltonian matrix. Then $H$ is similar to $-H^{\mathsf T}$, and $\det(sI - H) = \det(-sI - H)$ for all $s \in \mathbb{C}$. So if $\lambda$ is an eigenvalue of $H$, then so are $-\lambda$, $\bar\lambda$ and $-\bar\lambda$, and $\lambda$ and $-\lambda$ have the same algebraic multiplicity.
:::

::: proof
Since $J H$ is symmetric, $J H = (J H)^{\mathsf T} = H^{\mathsf T} J^{\mathsf T} = -H^{\mathsf T} J$. So $H = J^{-1} (-H^{\mathsf T}) J$. Similar matrices have the same characteristic polynomial, and so have a matrix and its transpose. Hence
$$ \det(sI - H) = \det(sI + H^{\mathsf T}) = \det(sI + H) = \det(-sI - H) , $$
where the last step multiplies each of the $2n$ rows by $-1$. So $\chi_H(s) = \chi_H(-s)$, and a root $\lambda$ of multiplicity $k$ gives the root $-\lambda$ of multiplicity $k$. The polynomial has real coefficients, so $\bar\lambda$ is a root too.
:::

::: example ex:lqrg-double-hamiltonian (The double integrator)
For @eq:lqrg-double with $Q = \operatorname{diag}(1, 0)$ and $R = \rho$, let $H z = s z$ with $z = (x_1, x_2, y_1, y_2) \ne 0$. The four rows of @eq:lqrg-hamiltonian read
$$ x_2 = s x_1 , \qquad -\rho^{-1} y_2 = s x_2 , \qquad -x_1 = s y_1 , \qquad -y_1 = s y_2 . $$
So $y_2 = -\rho s^2 x_1$, $y_1 = \rho s^3 x_1$ and $-x_1 = \rho s^4 x_1$. If $x_1 = 0$, all entries vanish. So $s$ is an eigenvalue if and only if $\rho s^4 + 1 = 0$, and $\chi_H(s) = s^4 + 1/\rho$. The four roots $\rho^{-1/4} (\pm 1 \pm i) / \sqrt2$ lie on the diagonals of the plane, in pairs $\lambda, -\lambda$ as @prop:lqrg-pairs says.
:::

The two roots with negative real part will return in @sec:lqrg-subspace as the roots of the optimal closed loop.

## When the first block becomes singular

@prop:lqrg-linear uses @thm:lqrg-finite, and so it needs $Q \succeq 0$ and $S \succeq 0$. The linear system @eq:lqrg-linear has a solution on $[0, T]$ for all data, but its first block can become singular. For $x' = u$, $Q = -1$ and $S = 0$ the block $X(t) = \cos(T - t)$ vanishes at $T - t = \pi/2$. The same happens with $Q = 0$ and an indefinite end price: for $x' = u$, $R = 1$ and $S = -1$ the system is $X' = -Y$, $Y' = 0$, so $Y = -1$ and $X(t) = 1 - (T - t)$. Then $p = Y / X = -1/(1 - T + t)$ blows up at $T - t = 1$.

::: check chk:lqrg-hamiltonian
1. For $n = 1$ and constant $a$, $b$, $q$, $r$, write $H$ and find its eigenvalues.
2. Is $\begin{bmatrix} 1 & 2 \\ 3 & -1 \end{bmatrix}$ a Hamiltonian matrix?
3. In @prop:lqrg-linear, why is the solution of @eq:lqrg-linear unique?
:::
