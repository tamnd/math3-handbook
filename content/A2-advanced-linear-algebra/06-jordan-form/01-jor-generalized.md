---
title: Generalized eigenvectors
---

The shear $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ has one eigenvalue, $1$, and its eigenvectors fill only the line of $e_1$. The vector $e_2$ is not an eigenvector, but $(A - I) e_2 = e_1$ and $(A - I)^2 e_2 = 0$. A power of $A - I$ kills it. Such vectors fill the space, and they replace the eigenvectors when there are too few of them. In this chapter $T$ is an operator on a space $V$ of dimension $n \geq 1$ over a field $F$, and we write $T - \lambda$ for $T - \lambda I$.

::: definition def:jor-generalized-eigenvector (Generalized eigenvector)
Let $\lambda$ be in $F$. A **generalized eigenvector** of $T$ for $\lambda$ is a vector $v \neq 0$ with $(T - \lambda)^k v = 0$ for some $k \geq 1$.
:::

::: lean def:jor-generalized-eigenvector
:::

::: definition def:jor-generalized-eigenspace (Generalized eigenspace)
The **generalized eigenspace** of $T$ for $\lambda$ is
$$ G_\lambda(T) = \{ v \in V : (T - \lambda)^k v = 0 \text{ for some } k \geq 1 \}. $$
:::

::: lean def:jor-generalized-eigenspace
:::

Each eigenvector is a generalized eigenvector, with $k = 1$. So the eigenspace $E_\lambda = \ker(T - \lambda)$ lies in $G_\lambda$. The set $G_\lambda$ is a subspace: it is the union of the kernels $\ker (T - \lambda)^k$, and these kernels grow with $k$. The next lemma shows that they stop growing, so that $G_\lambda$ is one of them.

::: lemma lem:jor-kernel-chain (The kernels grow and stop)
Let $S$ be an operator on $V$, with $\dim V = n$. Then
$$ \{0\} = \ker S^0 \subseteq \ker S^1 \subseteq \ker S^2 \subseteq \cdots. $$
If $\ker S^k = \ker S^{k+1}$ for some $k$, then $\ker S^{k+j} = \ker S^k$ for each $j \geq 0$. The chain stops at some $k \leq n$, so $\ker S^n = \ker S^{n+1} = \cdots$.
:::

::: proof
If $S^k v = 0$, then $S^{k+1} v = S(S^k v) = 0$. So the kernels grow. Let $\ker S^k = \ker S^{k+1}$, and let $S^{k+2} v = 0$. Then $S^{k+1}(Sv) = 0$, so $Sv$ is in $\ker S^{k+1} = \ker S^k$. Thus $S^{k+1} v = S^k(Sv) = 0$, and $\ker S^{k+2} = \ker S^{k+1}$. Induction on $j$ gives the second claim. While the chain grows, each step adds at least $1$ to the dimension, and the dimension is at most $n$. So the chain grows at most $n$ times, and $\ker S^n = \ker S^{n+1}$.
:::

::: lean lem:jor-kernel-chain
:::

So $G_\lambda(T) = \ker (T - \lambda)^n$ with $n = \dim V$. For a computation, we compute the ranks $r_k = \operatorname{rank}(A - \lambda I)^k$ until two in a row are equal. Then $\dim \ker (A - \lambda I)^k = n - r_k$.

::: example ex:jor-four (The kernels of a 4 by 4 matrix)
Let
$$ A = \begin{bmatrix} 2 & -1 & 0 & 0 \\ -1 & 2 & 1 & 0 \\ 0 & -1 & 2 & 0 \\ -1 & -2 & 1 & 2 \end{bmatrix}, \qquad N = A - 2I = \begin{bmatrix} 0 & -1 & 0 & 0 \\ -1 & 0 & 1 & 0 \\ 0 & -1 & 0 & 0 \\ -1 & -2 & 1 & 0 \end{bmatrix}. $$
Then
$$ N^2 = \begin{bmatrix} 1 & 0 & -1 & 0 \\ 0 & 0 & 0 & 0 \\ 1 & 0 & -1 & 0 \\ 2 & 0 & -2 & 0 \end{bmatrix}, \qquad N^3 = 0. $$
The ranks are $r_0 = 4$, $r_1 = 2$, $r_2 = 1$ and $r_3 = 0$. So the kernels of $N^k$ have dimensions $0, 2, 3, 4$, and $G_2(A) = \mathbb{Q}^4$. The eigenspace $E_2 = \ker N$ is the plane spanned by $(1, 0, 1, 0)$ and $e_4$. The vector $e_1$ is a generalized eigenvector with $N e_1 \neq 0$, $N^2 e_1 = (1, 0, 1, 2) \neq 0$ and $N^3 e_1 = 0$. The characteristic polynomial is $(x - 2)^4$ and the minimal polynomial is $(x - 2)^3$. We use this matrix through the whole chapter.
:::

@fig:jor-kernel-chain draws the dimensions of the kernels against $k$. Each curve rises and then stays flat. The steps get smaller, a fact that Section 6.3 proves and uses.

::: figure fig:jor-kernel-chain {fig=a2-jor-kernel-chain width=0.75}
The dimension of $\ker (A - \lambda I)^k$ against $k$. For the $4 \times 4$ matrix of @ex:jor-four and $\lambda = 2$, the values are $0, 2, 3, 4, 4$. For the $3 \times 3$ matrix of @ex:jor-three and $\lambda = 3$, they are $0, 1, 2, 2$. Each curve stops at the dimension of the generalized eigenspace, and its steps do not grow.
:::

::: proposition prop:jor-generalized-invariant (The generalized eigenspace)
Let $\lambda$ be in $F$, and let $G = G_\lambda(T)$.

1. $G$ is invariant under $T$.
2. On $G$, the operator $T - \lambda$ is nilpotent.
3. For $\mu \neq \lambda$, the restriction of $T - \mu$ to $G$ is invertible.
4. $G \neq \{0\}$ exactly when $\lambda$ is an eigenvalue of $T$.
:::

::: proof
1. $G = \ker (T - \lambda)^n$ is the kernel of a polynomial in $T$, so it is invariant (@cor:minp-kernel-invariant).
2. $(T - \lambda)^n$ is $0$ on $G$.
3. Let $v$ be in $G$ with $(T - \mu) v = 0$. Then $(T - \lambda) v = (\mu - \lambda) v$, so $0 = (T - \lambda)^n v = (\mu - \lambda)^n v$. Since $\mu \neq \lambda$, $v = 0$. So $T - \mu$ is injective on the finite-dimensional invariant subspace $G$, and therefore invertible on it.
4. If $\lambda$ is an eigenvalue, its eigenvectors lie in $G$. Conversely, let $v \neq 0$ be in $G$, and let $k \geq 1$ be least with $(T - \lambda)^k v = 0$. Then $w = (T - \lambda)^{k-1} v \neq 0$ and $(T - \lambda) w = 0$, so $w$ is an eigenvector.
:::

::: lean prop:jor-generalized-invariant
:::

Part 3 says that a generalized eigenvector for $\lambda$ is not a generalized eigenvector for any other $\mu$. The generalized eigenspaces of distinct eigenvalues meet only at $0$.

::: example ex:jor-three (Two generalized eigenspaces)
Let
$$ B = \begin{bmatrix} 3 & 1 & 0 \\ 0 & 3 & 0 \\ 1 & 1 & 2 \end{bmatrix}, \qquad \chi_B = (x - 3)^2 (x - 2). $$
For $\lambda = 3$:
$$ B - 3I = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 0 \\ 1 & 1 & -1 \end{bmatrix}, \qquad (B - 3I)^2 = \begin{bmatrix} 0 & 0 & 0 \\ 0 & 0 & 0 \\ -1 & 0 & 1 \end{bmatrix}. $$
The eigenspace $E_3$ is the line of $(1, 0, 1)$, and $G_3 = \ker (B - 3I)^2$ is the plane $z = x$, spanned by $(1, 0, 1)$ and $e_2$. The vector $e_2$ is a generalized eigenvector: $(B - 3I) e_2 = (1, 0, 1)$. For $\lambda = 2$, $G_2 = E_2$ is the line of $e_3$, since $(B - 2I) e_3 = 0$ and the multiplicity of $2$ is $1$. The plane and the line together span $\mathbb{R}^3$ (@fig:jor-generalized-spaces in the next section).
:::

The eigenspace $E_3$ of @ex:jor-three has dimension $1$, less than the multiplicity $2$ of the root $3$ of $\chi_B$. The generalized eigenspace $G_3$ has dimension $2$. The next section proves that this always happens: the dimension of $G_\lambda$ is the algebraic multiplicity of $\lambda$.

::: check chk:jor-generalized
Find the eigenspace and the generalized eigenspace of $\begin{bmatrix} 5 & 1 & 0 \\ 0 & 5 & 0 \\ 0 & 0 & 5 \end{bmatrix}$ for $\lambda = 5$, and the ranks $r_0, r_1, r_2$ of the powers of $A - 5I$.
:::
