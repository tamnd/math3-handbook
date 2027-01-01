---
title: The stable subspace
---

For the double integrator the Hamiltonian matrix of @ex:lqrg-double-hamiltonian has the roots $\rho^{-1/4} (\pm 1 \pm i) / \sqrt2$, and the optimal loop of @ex:lqrg-double-are has the characteristic polynomial $s^2 + \sqrt2 \, \rho^{-1/4} s + \rho^{-1/2}$. Its roots are $\rho^{-1/4} (-1 \pm i) / \sqrt2$, the two roots of $H$ in the left half plane. This is no accident. This section finds the solution of @eq:lqrg-are from the eigenvectors of $H$, with no limit in time.

## Stabilizing solutions

::: definition def:lqrg-stabilizing (Stabilizing solution) {lean="none: Mathlib has no control systems"}
A solution $X$ of @eq:lqrg-are is a **stabilizing solution** if $A - G X$ is a Hurwitz matrix.
:::

With $K = -R^{-1} B^{\mathsf T} X$ we have $A + BK = A - GX$, so a stabilizing solution gives a law that stabilizes. By @thm:lqrg-detectable, the matrix $P$ of @thm:lqrg-infinite is a stabilizing solution when $(Q, A)$ is detectable. In the example $x' = x + u$ with $Q = 0$ of @sec:lqrg-infinite, the solution $p = 2$ is stabilizing and $p = 0$ is not.

::: proposition prop:lqrg-unique-stabilizing (At most one stabilizing solution) {lean="none: Mathlib has no control systems"}
The equation @eq:lqrg-are has at most one stabilizing solution.
:::

::: proof
Let $X_1$ and $X_2$ be stabilizing solutions, put $F_i = A - G X_i$ and $D = X_1 - X_2$. Since $X_1 G X_1 - X_2 G X_2 = X_1 G D + D G X_2$, the difference of the two equations is $A^{\mathsf T} D + D A - X_1 G D - D G X_2 = 0$, that is,
$$ F_1^{\mathsf T} D + D F_2 = 0 . $$
The eigenvalues of $F_1^{\mathsf T}$ have negative real parts and those of $-F_2$ have positive real parts, so $F_1^{\mathsf T}$ and $-F_2$ have no common eigenvalue. By @cor:tp-sylvester the equation has only the solution $D = 0$.
:::

## The lemma on the stable subspace

Chapter 8 needs the same construction with the other sign of the quadratic term. So the lemma allows a symmetric matrix $N$ that is positive semidefinite or negative semidefinite. For the regulator, $N = -G$.

For a real matrix $H \in \mathbb{R}^{2n \times 2n}$, let $\mathcal{X}_-(H) \subseteq \mathbb{C}^{2n}$ be the sum of the generalized eigenspaces of @def:jor-generalized-eigenspace for the eigenvalues with negative real part. We call it the **stable subspace** of $H$. It is invariant under $H$, and the restriction of $H$ to it has exactly these eigenvalues. Since $H$ is real, the conjugate of the generalized eigenspace of $\lambda$ is that of $\bar\lambda$, so the stable subspace is closed under conjugation. For each $z$ in it, $\operatorname{Re} z = \frac12 (z + \bar z)$ and $\operatorname{Im} z$ lie in it too. So it is spanned by real vectors, and it has a basis of real vectors.

::: lemma lem:lqrg-stable-subspace (The stable subspace is a graph) {lean="none: Mathlib has no Hamiltonian matrices"}
Let $A, N, Q \in \mathbb{R}^{n \times n}$ with $N$ and $Q$ symmetric, and let $N \succeq 0$ or $N \preceq 0$. Let $(A, N)$ be stabilizable, and let
$$ H = \begin{bmatrix} A & N \\ -Q & -A^{\mathsf T} \end{bmatrix} $$
have no eigenvalue on the imaginary axis. Then $\mathcal{X}_-(H)$ has the dimension $n$, and there is a real symmetric matrix $X$ such that $\mathcal{X}_-(H)$ is the span of the columns of $\begin{bmatrix} I \\ X \end{bmatrix}$. This $X$ satisfies
$$ A^{\mathsf T} X + X A + X N X + Q = 0 , $$ {#eq:lqrg-are-general}
and $A + N X$ is a Hurwitz matrix.
:::

The plan of the proof has four steps.

- The pairing of @prop:lqrg-pairs gives the dimension $n$, and a real basis gives $H Z = Z \Lambda$ with a Hurwitz matrix $\Lambda$.
- The symmetry of $J H$ turns into a Lyapunov equation for $Z^{\mathsf T} J Z$, whose only solution is $0$.
- The kernel of the upper block $Z_1$ is invariant under $\Lambda$, and an eigenvector in it contradicts stabilizability.
- So $Z_1$ is invertible, and $X = Z_2 Z_1^{-1}$ has all the properties.

::: proof
Step 1: the dimension. The matrix $H$ is Hamiltonian, since $J H$ has the blocks $-Q$, $-A^{\mathsf T}$ and $-A$, $-N$, and $N$ and $Q$ are symmetric. By @prop:lqrg-pairs, $\lambda$ and $-\lambda$ have the same algebraic multiplicity. No eigenvalue is imaginary, so the eigenvalues with negative real part have the total multiplicity $n$. By @thm:jor-decomposition the generalized eigenspace of an eigenvalue has the dimension of its multiplicity, so $\mathcal{X}_-(H)$ has the dimension $n$. Let the columns of a real matrix $Z = \begin{bmatrix} Z_1 \\ Z_2 \end{bmatrix} \in \mathbb{R}^{2n \times n}$ be a basis. Since the space is invariant, $H Z = Z \Lambda$ for a real matrix $\Lambda$, which represents $H$ on the space. So $\Lambda$ is Hurwitz. In blocks,
$$ A Z_1 + N Z_2 = Z_1 \Lambda , \qquad -Q Z_1 - A^{\mathsf T} Z_2 = Z_2 \Lambda . $$ {#eq:lqrg-invariant-blocks}

Step 2: a symmetric product. The symmetry of $J H$ gives $H^{\mathsf T} J = -J H$, since $J^{\mathsf T} = -J$. Put $V = Z^{\mathsf T} J Z$. Then
$$ \Lambda^{\mathsf T} V = (H Z)^{\mathsf T} J Z = Z^{\mathsf T} H^{\mathsf T} J Z = -Z^{\mathsf T} J H Z = -V \Lambda . $$
So $\Lambda^{\mathsf T} V + V \Lambda = 0$, and by the uniqueness in @lem:lqrg-lyapunov, $V = 0$. Since $V = Z_1^{\mathsf T} Z_2 - Z_2^{\mathsf T} Z_1$, the matrix $Z_1^{\mathsf T} Z_2$ is symmetric.

Step 3: the kernel of $Z_1$ is invariant. Let $w \in \mathbb{C}^n$ with $Z_1 w = 0$. The first equation of @eq:lqrg-invariant-blocks gives $N Z_2 w = Z_1 \Lambda w$. Multiply by $(Z_2 w)^*$ on the left and use step 2:
$$ (Z_2 w)^* N (Z_2 w) = w^* Z_2^{\mathsf T} Z_1 \Lambda w = w^* Z_1^{\mathsf T} Z_2 \Lambda w = (Z_1 w)^* Z_2 \Lambda w = 0 . $$
For a semidefinite $N$ this forces $N Z_2 w = 0$, as we see from the square root of $N$ or of $-N$. Then $Z_1 \Lambda w = N Z_2 w = 0$. So $\ker Z_1$ is invariant under $\Lambda$, and $N Z_2 w = 0$ for each $w$ in it.

Step 4: $Z_1$ is invertible. Suppose $\ker Z_1 \ne 0$. Then $\Lambda$ has an eigenvector $w$ in it, with $\Lambda w = \lambda w$ and $\operatorname{Re} \lambda < 0$. Put $y = Z_2 w$. Since $Z w = (0, y)$ and the columns of $Z$ are independent, $y \ne 0$. The second equation of @eq:lqrg-invariant-blocks gives $-A^{\mathsf T} y = \lambda y$, and step 3 gives $N y = 0$. Take the conjugate transpose: $y^* A = -\bar\lambda y^*$ and $y^* N = 0$. So $y^* [\mu I - A, N] = 0$ with $\mu = -\bar\lambda$ and $\operatorname{Re} \mu > 0$. This is against @thm:stbz-stabilizable (b). So $Z_1$ is invertible.

Step 5: the graph. Put $X = Z_2 Z_1^{-1}$, which is real. Then $Z = \begin{bmatrix} I \\ X \end{bmatrix} Z_1$, so the two matrices have the same column space. The matrix $X = Z_1^{-\mathsf T} (Z_1^{\mathsf T} Z_2) Z_1^{-1}$ is symmetric by step 2. Put $\Lambda' = Z_1 \Lambda Z_1^{-1}$, which is Hurwitz. Then $H \begin{bmatrix} I \\ X \end{bmatrix} = \begin{bmatrix} I \\ X \end{bmatrix} \Lambda'$. The first block row says $A + N X = \Lambda'$. The second says $-Q - A^{\mathsf T} X = X \Lambda' = X A + X N X$, which is @eq:lqrg-are-general.
:::

The converse holds too. Let $X$ be a symmetric solution of @eq:lqrg-are-general, and put $T = \begin{bmatrix} I & 0 \\ X & I \end{bmatrix}$. A direct product, with @eq:lqrg-are-general for the lower left block, gives
$$ T^{-1} H T = \begin{bmatrix} A + N X & N \\ 0 & -(A + N X)^{\mathsf T} \end{bmatrix} . $$
So the eigenvalues of $H$ are those of $A + NX$ and their negatives. If $A + NX$ is Hurwitz, then $H$ has no imaginary eigenvalue, and the span of the columns of $\begin{bmatrix} I \\ X \end{bmatrix}$ is an invariant subspace on which $H$ acts like $A + NX$. So it is the stable subspace.

## When a stabilizing solution exists

::: theorem thm:lqrg-hamiltonian (Existence of the stabilizing solution) {lean="none: Mathlib has no control systems"}
Let $A$, $B$ and $R \succ 0$ be as in @sec:lqrg-infinite, and let $Q = C^{\mathsf T} C$ with $C \in \mathbb{R}^{p \times n}$. Then @eq:lqrg-are has a stabilizing solution if and only if $(A, B)$ is stabilizable and
$$ \operatorname{rank}_{\mathbb{C}} \begin{bmatrix} A - i \omega I \\ C \end{bmatrix} = n \quad \text{for each } \omega \in \mathbb{R} . $$ {#eq:lqrg-axis-rank}
The stabilizing solution $X$ is positive semidefinite, and the stable subspace of the matrix $H$ of @eq:lqrg-hamiltonian is the span of the columns of $\begin{bmatrix} I \\ X \end{bmatrix}$.
:::

::: proof
For $y \in \mathbb{C}^n$ we have $y^* G y = |R^{-1/2} B^{\mathsf T} y|^2$. So $y^* G = 0$ if and only if $y^* B = 0$. By @thm:stbz-stabilizable (b), $(A, -G)$ is stabilizable if and only if $(A, B)$ is.

If. Let $H$ be the matrix of @eq:lqrg-hamiltonian, which is the matrix of the lemma with $N = -G$. Suppose $H z = i \omega z$ with $\omega$ real and $z = (x, y) \ne 0$. The two block rows are $A x - G y = i \omega x$ and $-C^{\mathsf T} C x - A^{\mathsf T} y = i \omega y$. Multiply the first by $y^*$, and the conjugate transpose of the second by $x$:
$$ y^* A x - y^* G y = i \omega \, y^* x , \qquad -|C x|^2 - y^* A x = -i \omega \, y^* x . $$
The sum is $-y^* G y - |Cx|^2 = 0$. So $C x = 0$ and $B^{\mathsf T} y = 0$, hence $G y = 0$. Then $A x = i \omega x$ and $y^* A = i \omega y^*$. If $x \ne 0$, this is against @eq:lqrg-axis-rank. If $x = 0$, then $y \ne 0$ and $y^* [i \omega I - A, B] = 0$, against @thm:stbz-stabilizable (b). So $H$ has no imaginary eigenvalue, and @lem:lqrg-stable-subspace gives a symmetric $X$ with $\operatorname{Ric}(X) = 0$ and $A - GX$ Hurwitz.

Semidefinite. With $F = A - GX$, as in @eq:lqrg-closed-lyapunov, $F^{\mathsf T} X + X F = -(Q + X G X)$. Here $Q + XGX \succeq 0$ and $F$ is Hurwitz, so $X \succeq 0$ by @lem:lqrg-lyapunov.

Only if. Let $X$ be stabilizing. Then $K = -R^{-1} B^{\mathsf T} X$ makes $A + BK$ Hurwitz, so $(A, B)$ is stabilizable. Let $A x = i \omega x$ and $C x = 0$ with $x \ne 0$. Multiply $F^{\mathsf T} X + X F = -C^{\mathsf T} C - X G X$ by $x^*$ and $x$. On the left, $x^* (A^{\mathsf T} X + X A) x = (-i\omega + i \omega) x^* X x = 0$, so the left side is $-2 x^* X G X x$. The right side is $-x^* X G X x$. So $x^* X G X x = |R^{-1/2} B^{\mathsf T} X x|^2 = 0$, and $G X x = 0$. Then $F x = A x = i \omega x$, against $F$ Hurwitz.
:::

If $(C, A)$ is also detectable, then @thm:lqrg-detectable shows that the matrix $P$ of @thm:lqrg-infinite is the stabilizing solution. Without detectability the two can differ: for $x' = x + u$ with $C = 0$ the axis condition holds, since $1 - i\omega \ne 0$, and the stabilizing solution is $p = 2$, while $P = 0$. An exercise shows that the stabilizing solution is the largest solution.

::: example ex:lqrg-butterworth (Cheap and expensive control)
For the double integrator, @ex:lqrg-double-hamiltonian gives the stable eigenvalues $\rho^{-1/4} (-1 \pm i) / \sqrt2$ of $H$. By the converse above they are the roots of the optimal loop, so its characteristic polynomial is $s^2 + \sqrt2 \, \rho^{-1/4} s + \rho^{-1/2}$, as in @ex:lqrg-double-are. The roots lie on the two rays from $0$ at $45$ degrees to the negative real axis, at the distance $\rho^{-1/4}$ from $0$. Cheap control, $\rho \to 0$, sends them out to infinity along the rays. Expensive control, $\rho \to \infty$, draws them into $0$, the roots of the plant. The angle of the rays does not depend on $\rho$. @fig:lqrg-butterworth shows the roots.
:::

::: figure fig:lqrg-butterworth {fig=c24-lqrg-butterworth width=0.7}
The roots of the optimal closed loop of the double integrator for $\rho$ from $100$ to $0.01$, with dots at $\rho = 100, 1, 0.01$. They move on the two rays at $45$ degrees to the negative real axis, at the distance $\rho^{-1/4}$ from $0$. The dashed half circle has the radius $1$.
:::

::: example ex:lqrg-broom (The broom on the cart)
Take the broom of @eq:stbz-cart with the state $(z, z', \theta, \theta')$, $\lambda^2 = 9.81$, $Q = \operatorname{diag}(1, 0, 1, 0)$ and $R = \rho$. So $C$ has the rows $e_1^{\mathsf T}$ and $e_3^{\mathsf T}$. The pair $(C, A)$ is observable, since $z$ and $\theta$ and their derivatives give the whole state. The program of this chapter computes the stable subspace of $H$ and $X = Z_2 Z_1^{-1}$. In the sign convention of @ex:stbz-cart-gains, the optimal gains are these, rounded to four decimals:

| $\rho$ | $k_1$ | $k_2$ | $k_3$ | $k_4$ |
|---|---|---|---|---|
| $1$ | $1.0000$ | $2.0546$ | $30.5164$ | $9.7379$ |
| $0.01$ | $10.0000$ | $11.0190$ | $69.3655$ | $21.9154$ |

For $\rho = 1$ the roots of the closed loop are $-3.1359 \pm 0.1586 i$ and $-0.7057 \pm 0.7050 i$. Unlike the laws of @ex:stbz-cart-gains, these gains come from a price and not from a choice of roots.
:::

## When the semidefinite hypothesis fails

@lem:lqrg-stable-subspace needs $N$ to be semidefinite. Let $A = \operatorname{diag}(-1, 1)$ and $N = Q = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$. Here $N$ is invertible, so $(A, N)$ is stabilizable, but $N$ is indefinite. The rows of $H$ are $(-1, 0, 0, 1)$, $(0, 1, 1, 0)$, $(0, -1, 1, 0)$ and $(-1, 0, 0, -1)$. So $H e_1 = -e_1 - e_4$ and $H e_4 = e_1 - e_4$. The span of $e_1$ and $e_4$ is invariant, and $H$ acts on it by $\Lambda = \begin{bmatrix} -1 & 1 \\ -1 & -1 \end{bmatrix}$, with the eigenvalues $-1 \pm i$. By @prop:lqrg-pairs the other eigenvalues are $1 \pm i$. So $H$ has no imaginary eigenvalue, and its stable subspace is the span of $e_1$ and $e_4$. Its upper block $Z_1 = \operatorname{diag}(1, 0)$ is singular, so the subspace is not a graph. By the converse above, @eq:lqrg-are-general has no solution $X$ with $A + NX$ Hurwitz.

::: check chk:lqrg-subspace
1. For $x' = ax + bu$ with $q > 0$ and $r > 0$, find the stable eigenvalue of $H$ and compare it with @ex:lqrg-scalar-infinite.
2. For $A = 0$, $B = 1$ and $Q = 0$, which condition of @thm:lqrg-hamiltonian fails, and what are the solutions of @eq:lqrg-are?
3. In step 3 of the proof of @lem:lqrg-stable-subspace, where do we use that $N$ is semidefinite?
:::
