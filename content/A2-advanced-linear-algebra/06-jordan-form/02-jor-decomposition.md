---
title: The generalized eigenspace decomposition
---

An operator is diagonalizable when its eigenspaces fill the space. In general they do not, but the generalized eigenspaces do, as soon as the characteristic polynomial splits into factors of degree $1$. Over $\mathbb{C}$ it always splits, by the fundamental theorem of algebra.

::: theorem thm:jor-decomposition (The generalized eigenspace decomposition) {lean="none: Mathlib has the direct sum of the generalized eigenspaces, but not their dimensions a_i or the characteristic polynomials of the restrictions"}
Let the characteristic polynomial of $T$ split over $F$:
$$ \chi_T = (x - \lambda_1)^{a_1} \cdots (x - \lambda_k)^{a_k}, $$
with distinct $\lambda_1, \dots, \lambda_k$. Then
$$ V = G_{\lambda_1}(T) \oplus \cdots \oplus G_{\lambda_k}(T). $$
Each $G_{\lambda_i}$ is invariant under $T$ and has dimension $a_i$, and the restriction of $T$ to it has the characteristic polynomial $(x - \lambda_i)^{a_i}$.
:::

::: proof
By the Cayley-Hamilton theorem (@thm:minp-cayley-hamilton), $m_T$ divides $\chi_T$, and both have the eigenvalues of $T$ as their roots (@thm:minp-minimal-polynomial). So $m_T = (x - \lambda_1)^{e_1} \cdots (x - \lambda_k)^{e_k}$ with $1 \leq e_i \leq a_i$. The primary decomposition (@thm:minp-primary-decomposition) gives
$$ V = K_1 \oplus \cdots \oplus K_k, \qquad K_i = \ker (T - \lambda_i)^{e_i}, $$
with each $K_i$ invariant under $T$.

We show $K_i = G_{\lambda_i}$. Every vector killed by $(T - \lambda_i)^{e_i}$ lies in $G_{\lambda_i}$, so $K_i \subseteq G_{\lambda_i}$. Let $v$ be in $G_{\lambda_i}$, and write $v = v_1 + \dots + v_k$ with $v_j$ in $K_j$. Then $0 = (T - \lambda_i)^n v = \sum_j (T - \lambda_i)^n v_j$, and the $j$-th term lies in the invariant subspace $K_j$. The sum is direct, so $(T - \lambda_i)^n v_j = 0$ for each $j$. For $j \neq i$, $v_j$ lies in $K_j \subseteq G_{\lambda_j}$, where $T - \lambda_i$ is invertible (@prop:jor-generalized-invariant). So $v_j = 0$ for $j \neq i$, and $v = v_i$ lies in $K_i$.

For the dimensions, let $d_i = \dim G_{\lambda_i}$, and take a basis of $V$ made of bases of the $G_{\lambda_i}$. The matrix of $T$ is block diagonal, with the matrix $A_i$ of $T|_{G_{\lambda_i}}$ in block $i$. So $\chi_T = \chi_{A_1} \cdots \chi_{A_k}$. Each $\chi_{A_i}$ divides $\chi_T$, so it splits, and its roots are eigenvalues of $T|_{G_{\lambda_i}}$. By @prop:jor-generalized-invariant, part 3, the only eigenvalue there is $\lambda_i$. So $\chi_{A_i} = (x - \lambda_i)^{d_i}$, and unique factorization (@prop:minp-unique-factorization) gives $d_i = a_i$.
:::

So the dimension of $G_\lambda$ is the algebraic multiplicity of $\lambda$, and the dimension of $E_\lambda \subseteq G_\lambda$ is its geometric multiplicity. The two agree for each $\lambda$ exactly when $G_\lambda = E_\lambda$ for each $\lambda$, that is, when $T$ is diagonalizable. The proof also shows that the exponent $e_i$ of $x - \lambda_i$ in $m_T$ is the least $k$ with $\ker (T - \lambda_i)^k = G_{\lambda_i}$: the point where the chain of kernels in @lem:jor-kernel-chain stops.

::: example ex:jor-decomposition (The decomposition for a 3 by 3 matrix)
For $B$ of @ex:jor-three, $\chi_B = (x - 3)^2 (x - 2)$. The plane $G_3$, $z = x$, has dimension $2$, and the line $G_2$ of $e_3$ has dimension $1$, as the theorem says. The two together give $\mathbb{R}^3$: for example $(1, 0, 0) = (1, 0, 1) + (0, 0, -1)$, with the first vector in $G_3$ and the second in $G_2$. The exponents of $m_B = (x - 3)^2 (x - 2)$ are the steps at which the kernels stop: $\ker (B - 3I)^2 = G_3$ and $\ker (B - 2I) = G_2$. @fig:jor-generalized-spaces draws the plane and the line.
:::

::: figure fig:jor-generalized-spaces {fig=a2-jor-generalized-spaces width=0.7}
The generalized eigenspaces of $B$ in @ex:jor-three. The plane $G_3$ ($z = x$) holds the eigenline of $(1, 0, 1)$ and the vector $e_2$, which $B - 3I$ maps onto $(1, 0, 1)$. The line $G_2$ is the axis of $e_3$. The vector $(1, 0, 0)$ splits into $(1, 0, 1)$ in the plane and $(0, 0, -1)$ on the line.
:::

The projections onto the $G_{\lambda_i}$ along the others are polynomials in $T$, as in Chapter 5. They give the Jordan-Chevalley decomposition again: $S = \sum_i \lambda_i E_i$ is diagonalizable, $N = T - S$ is nilpotent, and $S N = N S$ (@thm:minp-jordan-chevalley). The Jordan form, in the next two sections, finds a basis in which $N$ has a simple shape.

::: pitfall pit:jor-split (The characteristic polynomial must split)
Over $\mathbb{R}$, the rotation $R = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ has $\chi_R = x^2 + 1$ and no real eigenvalue. Each $G_\lambda(R)$ with $\lambda$ real is $\{0\}$, and they do not fill $\mathbb{R}^2$. Over $\mathbb{C}$ the theorem applies, with $G_i$ and $G_{-i}$. Section 6.7 gives a real form that keeps the real numbers.
:::

::: check chk:jor-decomposition
Let $A = \begin{bmatrix} 1 & 1 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 4 \end{bmatrix}$. Find $G_1$ and $G_4$, and split $(1, 1, 1)$ into its parts in $G_1$ and $G_4$.
:::
