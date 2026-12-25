---
title: The module of an operator
---

Let $T$ be an operator on a vector space $V$ of finite dimension $n$ over a field $F$. For a polynomial $p$ in $F[x]$ and a vector $v$, the vector $p(T)v$ is defined, and Chapter 5 showed that $p \mapsto p(T)$ keeps sums and products (@prop:minp-evaluation). So the polynomials act on $V$, in the same way that the scalars do.

::: definition def:rcf-module-of-operator (Module of an operator)
The **module of the operator** $T$ is the space $V$ with the multiplication of a vector by a polynomial
$$ p \cdot v = p(T) v \qquad (p \in F[x], \; v \in V). $$
We write it $V_T$. For an $n \times n$ matrix $A$, we write $V_A$ for the module of $A$ on $F^n$.
:::

::: lean def:rcf-module-of-operator
:::

The rules of a vector space hold for this multiplication, with polynomials in the place of scalars:
$$ p \cdot (u + v) = p \cdot u + p \cdot v, \quad (p + q) \cdot v = p \cdot v + q \cdot v, \quad (pq) \cdot v = p \cdot (q \cdot v), \quad 1 \cdot v = v. $$
The third rule is $(pq)(T) = p(T) q(T)$. A set with an addition and a multiplication by the elements of a ring, with these rules, is a [module]{.idx} over the ring. A6 studies modules in general. Here we need only the module $V_T$, and we use the word as a name for this structure. A constant polynomial $c$ acts as the scalar $c$, and $x$ acts as $T$. So $V_T$ holds the vector space $V$ and the operator $T$ in one object.

There is one large difference from a vector space. In a vector space, $c \cdot v = 0$ with $c \neq 0$ forces $v = 0$. In $V_T$, the polynomial $m_T$ is not $0$, and $m_T \cdot v = 0$ for each $v$.

::: example ex:rcf-module-diagonal (The module of a diagonal matrix)
Let $A = \operatorname{diag}(2, 3)$ on $\mathbb{Q}^2$. Then $p \cdot (a, b) = (p(2) a, p(3) b)$. The polynomial $x - 2$ kills the first axis, and $x - 3$ kills the second. Their product $(x - 2)(x - 3) = m_A$ kills $\mathbb{Q}^2$. The vector $v = (1, 1)$ is killed only by the multiples of $m_A$, and $p \cdot v = (p(2), p(3))$ runs through all of $\mathbb{Q}^2$ as $p$ runs through $\mathbb{Q}[x]$.
:::

## The dictionary

Each notion for one operator has a name in the language of modules. A [submodule]{.idx} of $V_T$ is a subspace $W$ with $p \cdot w$ in $W$ for each $p$ and each $w$ in $W$. A [module map]{.idx} $S: V_T \to V'_{T'}$ is a linear map with $S(p \cdot v) = p \cdot S(v)$. An isomorphism of modules is a module map that is one to one and onto.

::: proposition prop:rcf-dictionary (The dictionary)
Let $T$ act on $V$ and $T'$ act on $V'$, both over $F$.

1. A subspace $W$ of $V$ is a submodule of $V_T$ exactly when it is invariant under $T$.
2. A linear map $S: V \to V'$ is a module map $V_T \to V'_{T'}$ exactly when $S T = T' S$.
3. $V_T$ and $V'_{T'}$ are isomorphic exactly when there is an invertible linear map $S: V \to V'$ with $T' = S T S^{-1}$. For two $n \times n$ matrices, $V_A \cong V_B$ exactly when $A$ and $B$ are similar.
4. The polynomials $p$ with $p \cdot v = 0$ for each $v$ in $V$ are the multiples of $m_T$.
5. The smallest submodule that contains $v$ is $\{ p(T)v : p \in F[x] \}$, the span of $v, Tv, T^2 v, \dots$
:::

::: proof
1. If $W$ is a submodule, then $x \cdot w = Tw$ is in $W$. If $W$ is invariant, then $T^k w$ is in $W$ for each $k$, and so is each combination $p(T)w$.
2. If $S$ is a module map, take $p = x$: $S(Tv) = T'S(v)$. If $ST = T'S$, then $S T^k = T'^k S$ by induction, and so $S p(T) = p(T') S$ for each $p$.
3. This is part 2 for an invertible $S$. For matrices, an invertible $S: F^n \to F^n$ is an invertible matrix, and $B = SAS^{-1}$ is the definition of similarity.
4. This is the definition of $m_T$ (@thm:minp-minimal-polynomial).
5. Each submodule that contains $v$ contains each $p(T)v$. The set of these vectors is a submodule, because $q \cdot p(T)v = (qp)(T)v$.
:::

::: lean prop:rcf-dictionary
:::

@fig:rcf-dictionary sets the two languages side by side. The rest of the chapter works in both. The statements are about matrices and similarity. The proofs often read better for modules.

::: figure fig:rcf-dictionary {fig=a2-rcf-dictionary width=0.85}
The dictionary between one operator and its module. Each row pairs a notion for $T$ on $V$ (left) with the notion for $V_T$ over $F[x]$ (right).
:::

The module of part 5 is the cyclic subspace of the next section. The direct sums of Chapter 4 also translate. If $V = W_1 \oplus W_2$ with both $W_i$ invariant, then $V_T$ is the direct sum of the submodules $W_1$ and $W_2$. In a basis made of bases of $W_1$ and $W_2$, the matrix of $T$ is block diagonal (@thm:inv-block-triangular). So a splitting of $V_T$ into submodules is a splitting of the matrix into blocks. The goal of the chapter is a splitting of $V_T$ into pieces that are as simple as possible.

::: pitfall pit:rcf-not-vector-space (A module over F[x] is not a vector space over F[x])
The ring $F[x]$ is not a field: $x$ has no inverse. So the facts about bases do not carry over. For example, $V_T$ has no basis over $F[x]$ unless $V = 0$, because $m_T \cdot v = 0$ for each $v$, and so no single vector is independent over $F[x]$. A finite-dimensional $V_T$ has a basis over $F$, but its structure over $F[x]$ is a direct sum of cyclic pieces, as this chapter shows.
:::

::: check chk:rcf-module
Let $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ on $\mathbb{Q}^2$. Compute $(x^2 + 3x + 5) \cdot (a, b)$ in $V_A$. Which polynomials kill each vector? Find the submodules of $V_A$.
:::
