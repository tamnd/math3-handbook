---
title: The orthogonality relations
---

The irreducible characters of $S_3$ are $1$, $\operatorname{sgn}$ and the character $2, 0, -1$ of the plane. Weight each class by its size, $1, 3, 2$, and take products of rows. Then $1 \cdot 1 + 3 \cdot (-1) + 2 \cdot 1 = 0$, and $1 \cdot 2 + 3 \cdot 0 + 2 \cdot (-1) = 0$. This section explains these zeros.

## The inner product

::: definition def:chor-inner-product (Inner product of class functions)
The **inner product of characters**, and more generally of class functions $\varphi, \psi \in \mathcal{C}(G)$, is
$$ \langle \varphi, \psi \rangle = \frac{1}{|G|}\sum_{g \in G}\varphi(g)\overline{\psi(g)}. $$
:::

::: lean def:chor-inner-product
:::

It is a Hermitian inner product on $\mathcal{C}(G)$, since $\langle \varphi, \varphi \rangle = \frac{1}{|G|}\sum_g |\varphi(g)|^2 > 0$ for $\varphi \ne 0$. It is linear in the first slot and conjugate linear in the second. A2, @def:cip-hermitian-inner-product, puts the linear slot second, so $\langle \varphi, \psi \rangle$ here is $\langle \psi, \varphi \rangle$ there. With the classes $C_1, \dots, C_r$ and $\varphi(C)$ for the value on $C$,
$$ \langle \varphi, \psi \rangle = \frac{1}{|G|}\sum_{k=1}^{r}|C_k|\,\varphi(C_k)\overline{\psi(C_k)}. $$
For a character $\psi$ we have $\overline{\psi(g)} = \psi(g^{-1})$ by @prop:chor-basic, so $\langle \varphi, \psi \rangle = \frac{1}{|G|}\sum_g \varphi(g)\psi(g^{-1})$, a formula with no conjugates.

## Orthonormality

::: theorem thm:chor-orthogonality (Orthogonality relations)
Let $\chi$ and $\psi$ be the characters of irreducible representations $V$ and $W$ of $G$. Then $\langle \chi, \chi \rangle = 1$, and $\langle \chi, \psi \rangle = 0$ when $V$ and $W$ are not equivalent. These are the **orthogonality relations**.
:::

::: proof
Let $\rho$ and $\sigma$ be the matrices of $V$ and $W$ in fixed bases, of degrees $n$ and $m$. For a linear map $X: V \to W$, put
$$ X^{\circ} = \frac{1}{|G|}\sum_{g \in G}\sigma(g)X\rho(g)^{-1}. $$
For $h \in G$, $\sigma(h)X^{\circ}\rho(h)^{-1} = \frac{1}{|G|}\sum_g \sigma(hg)X\rho(hg)^{-1} = X^{\circ}$, since $hg$ runs over $G$ when $g$ does. So $X^{\circ}$ is an intertwining map. By @thm:rgal-modules, $V$ and $W$ are simple $\mathbb{C}[G]$-modules, and $X^{\circ}$ is a module map.

Suppose that $V$ and $W$ are not equivalent. Then $X^{\circ} = 0$ by Schur's lemma, A6, @thm:ssm-schur. Take for $X$ the matrix unit $E_{kj}$, with $1$ in the place $(k, j)$ and $0$ elsewhere. The entry $(i, l)$ of $X^{\circ}$ gives
$$ \frac{1}{|G|}\sum_{g}\sigma(g)_{ik}\,\rho(g^{-1})_{jl} = 0 \quad \text{for all } i, k, j, l. $$
Put $k = i$ and $l = j$, and add over $i$ and $j$. The left side becomes $\frac{1}{|G|}\sum_g \psi(g)\chi(g^{-1}) = \langle \psi, \chi \rangle$. So $\langle \psi, \chi \rangle = 0$, and its conjugate $\langle \chi, \psi \rangle$ is $0$ too.

Now let $W = V$ and $\sigma = \rho$. By A6, @prop:ssm-schur-closed, $X^{\circ} = cI$ for a number $c$, since $\mathbb{C}$ is algebraically closed. Each term of $X^{\circ}$ has the trace $\operatorname{tr}X$, so $nc = \operatorname{tr}X$. For $X = E_{kj}$ this gives $X^{\circ} = \frac{\delta_{kj}}{n}I$, and the entry $(i, l)$ reads
$$ \frac{1}{|G|}\sum_{g}\rho(g)_{ik}\,\rho(g^{-1})_{jl} = \frac{\delta_{kj}\delta_{il}}{n}. $$
Put $k = i$ and $l = j$, and add over $i$ and $j$. The left side becomes $\langle \chi, \chi \rangle$, and the right side becomes $\sum_{i, j}\delta_{ij}/n = n/n = 1$.
:::

::: lean thm:chor-orthogonality
:::

The proof gives more than the theorem: the matrix entries themselves are orthogonal. @fig:chor-orthogonality checks the theorem for $S_3$. The norm of the plane character is $\frac{1}{6}(1 \cdot 4 + 3 \cdot 0 + 2 \cdot 1) = 1$.

::: figure fig:chor-orthogonality {fig=a8-chor-orthogonality width=0.95}
Left: the irreducible characters of $S_3$ as rows over the classes of $1$, $(1\ 2)$ and $(1\ 2\ 3)$, with the class sizes $1, 3, 2$ above. Right: the matrix of the inner products $\langle \chi_i, \chi_j \rangle$, each a sum of three products weighted by the class sizes and divided by $6$. It is the identity matrix.
:::

## Multiplicities

The same averaging gives the dimension of a space of intertwining maps.

::: proposition prop:chor-hom-dim (Dimension of intertwining maps)
For representations $V$ and $W$ of $G$, $\dim \operatorname{Hom}_G(V, W) = \langle \chi_V, \chi_W \rangle = \langle \chi_W, \chi_V \rangle$.
:::

::: proof
For a representation $U$ with the matrices $\tau(g)$, let $p = \frac{1}{|G|}\sum_g \tau(g)$. Then $\tau(h)p = p$ for each $h$, so $p$ maps $U$ into $U^G$, and $p$ fixes each vector of $U^G$. So $p$ is a projection onto $U^G$, and $\dim U^G = \operatorname{tr}p = \frac{1}{|G|}\sum_g \chi_U(g)$, the formula of Chapter 2. By @thm:rgal-hom-invariants, $\operatorname{Hom}_G(V, W) = \operatorname{Hom}(V, W)^G$. By @prop:chor-constructions the character of $\operatorname{Hom}(V, W)$ is $\overline{\chi_V}\chi_W$. So $\dim \operatorname{Hom}_G(V, W) = \frac{1}{|G|}\sum_g \chi_W(g)\overline{\chi_V(g)} = \langle \chi_W, \chi_V \rangle$. This is a real number, so it equals its conjugate $\langle \chi_V, \chi_W \rangle$.
:::

::: lean prop:chor-hom-dim
:::

By Maschke's theorem (Chapter 2), each representation $V$ is a direct sum of irreducible representations. Let $W_1, \dots, W_k$ be irreducible and pairwise not equivalent, with the characters $\chi_1, \dots, \chi_k$, and suppose that $V \cong W_1^{a_1} \oplus \dots \oplus W_k^{a_k}$. Then $\chi_V = a_1\chi_1 + \dots + a_k\chi_k$ by @prop:chor-constructions.

::: corollary cor:chor-multiplicity (Multiplicities from characters) {lean="none: the proof needs the decomposition of a representation into irreducible ones and the fact that the character determines the representation, which is left to a later pass"}
In this decomposition, $a_i = \langle \chi_V, \chi_i \rangle$. So the number of summands equivalent to an irreducible $W$ is $\langle \chi_V, \chi_W \rangle$, in every decomposition of $V$.
:::

::: proof
By @thm:chor-orthogonality, $\langle \chi_V, \chi_i \rangle = \sum_j a_j\langle \chi_j, \chi_i \rangle = a_i$. An irreducible $W$ equivalent to none of the $W_i$ has $\langle \chi_V, \chi_W \rangle = 0$, and it appears $0$ times.
:::

This number is the multiplicity of $W$ in $V$, as in A6, @prop:ssm-isotypic. Here it comes from one sum over $G$.

::: corollary cor:chor-determines (The character determines the representation) {lean="none: the proof needs the decomposition of a representation into irreducible ones and the fact that the character determines the representation, which is left to a later pass"}
Two representations of $G$ with the same character are equivalent.
:::

::: proof
Let $V$ and $V'$ have the same character $\chi$. By @cor:chor-multiplicity, each irreducible $W$ appears in both with the multiplicity $\langle \chi, \chi_W \rangle$. So both are equivalent to the same direct sum of irreducible representations.
:::

This answers the question of Section 3.1. Two representations of $S_3$ with the same traces are equivalent, and the matrix $P$ exists. The corollary needs the field $\mathbb{C}$: over a field of characteristic $p$ the trace of $I_p$ is $0$, so the trace cannot see multiplicities.

::: theorem thm:chor-irreducibility (Irreducibility test)
A representation $V \ne 0$ is irreducible exactly when $\langle \chi_V, \chi_V \rangle = 1$.
:::

::: proof
With the decomposition above, $\langle \chi_V, \chi_V \rangle = \sum_{i, j}a_ia_j\langle \chi_i, \chi_j \rangle = a_1^2 + \dots + a_k^2$. The $a_i$ are nonnegative integers, not all $0$. The sum is $1$ exactly when one $a_i$ is $1$ and the others are $0$, that is, when $V$ is irreducible.
:::

::: lean thm:chor-irreducibility
:::

The plane of the square has the character $2, -2, 0, 0, 0$ on the classes of $1$, $r^2$, $\{r, r^3\}$, $\{s, sr^2\}$ and $\{sr, sr^3\}$ of $D_4$, of sizes $1, 1, 2, 2, 2$. Its norm is $\frac{1}{8}(4 + 4) = 1$, so it is irreducible. The standard character of $S_4$ has the norm $\frac{1}{24}(9 + 6 \cdot 1 + 3 \cdot 1 + 0 + 6 \cdot 1) = 1$, so it is irreducible too. In general a norm of $2$ means two summands that are not equivalent, and a norm of $4$ means four irreducible summands that are pairwise not equivalent, or one irreducible summand that appears twice.

::: check chk:chor-orthogonality
1. Show that the character of $Q_8$ of degree $2$ has the norm $1$.
2. A character has the norm $3$. What can you say about the representation?
3. Which representation of $S_3$ has the character $4, 0, -2$?
:::
