---
title: The module of an operator
---

Let $V$ be a vector space of finite dimension $n$ over a field $F$, and $T$ an operator on $V$. Chapter 8 made $V$ a module over $F[x]$ (@ex:modh-examples). We recall the definition, and then list what Chapters 8 and 9 say about this module.

::: definition def:canf-module-of-operator (The module of an operator)
The [[module-of-operator|module of the operator]] $T$ is the $F[x]$-module $V_T$ with the vectors of $V$ as elements, the sum of $V$, and the product
$$ f \cdot v = f(T)\,v \qquad (f \in F[x],\ v \in V) . $$
For an $n \times n$ matrix $A$ over $F$, $V_A$ is the module $V_T$ of $T(v) = Av$ on $F^n$.
:::

::: lean def:canf-module-of-operator
:::

The constants of $F[x]$ act as the scalars of $V$, so a basis of $V$ over $F$ generates $V_T$ over $F[x]$. So $V_T$ is finitely generated. The module $V_T$ also remembers $T$, since $x \cdot v = Tv$. By @ex:modh-homomorphisms, $V_A \cong V_B$ exactly when $A$ and $B$ are similar. So the classes of matrices up to similarity are the classes of modules $V_A$ up to isomorphism.

::: proposition prop:canf-submodules-invariant (Submodules and cyclic submodules)
Let $T$ be an operator on $V$, with $\dim V = n$.

1. The submodules of $V_T$ are the $T$-invariant subspaces of $V$.
2. The cyclic submodule $F[x]\,v$ of $V_T$ is the cyclic subspace $Z(v) = \operatorname{span}(v, Tv, T^2 v, \dots)$ of A2.
3. Every element of $V_T$ is a torsion element. So $V_T$ is a finitely generated torsion module over $F[x]$, and its rank is $0$.
:::

::: proof
1. A submodule is a subgroup that is closed under the product by each $f \in F[x]$. Closed under the constants means a subspace, and closed under $x$ means $T$-invariant. Then it is closed under every polynomial $f$, since $f(T)$ is a combination of powers of $T$.
2. $F[x]\,v = \{ f(T) v : f \in F[x] \}$, and this is the span of the vectors $T^k v$.
3. The $n + 1$ vectors $v, Tv, \dots, T^n v$ are dependent, so $\sum_{k=0}^{n} c_k T^k v = 0$ with some $c_k \neq 0$. Then $f = \sum c_k x^k$ is a nonzero polynomial with $f \cdot v = 0$. A torsion module has rank $0$, by the uniqueness of the rank in @thm:snf-uniqueness.
:::

::: lean prop:canf-submodules-invariant
:::

The proof of part 3 does not use the Cayley-Hamilton theorem. @sec:canf-cayley-hamilton proves that theorem again from the structure theorem, so it must not appear among the tools.

The annihilator of a module is the ideal of the ring elements that kill every element (@sec:modh-torsion). For $V_T$ it is an old friend.

::: proposition prop:canf-annihilator-minpoly (The annihilator is the minimal polynomial)
$\operatorname{Ann}(V_T) = (m_T)$, where $m_T$ is the minimal polynomial of $T$. For $v \in V$, $\operatorname{Ann}(v) = (m_{T,v})$.
:::

::: proof
A polynomial $f$ lies in $\operatorname{Ann}(V_T)$ exactly when $f(T) v = 0$ for all $v$, that is when $f(T) = 0$. By @thm:minp-minimal-polynomial, these $f$ are the multiples of $m_T$. In the same way $f \cdot v = 0$ exactly when $m_{T,v} \mid f$.
:::

::: lean prop:canf-annihilator-minpoly
:::

So the minimal polynomial of A2 is the annihilator of Chapter 8, and the minimal polynomial of a vector is the annihilator of an element. By @prop:modh-cyclic, the cyclic submodule $F[x]\,v$ is isomorphic to $F[x]/(m_{T,v})$. The dimension of $F[x]/(f)$ over $F$ is $\deg f$, by division with remainder. So $\dim Z(v) = \deg m_{T,v}$, as in @thm:rcf-cyclic-companion.

::: example ex:canf-module (A cyclic vector and a vector that is not cyclic)
Let
$$ A = \begin{pmatrix} 0 & 0 & 1 \\ -2 & 3 & 0 \\ -2 & 2 & 1 \end{pmatrix} $$
be the matrix of @fig:canf-opening, acting on $\mathbb{Q}^3$.

1. For $v = e_3$, $Av = (1, 0, 1)$ and $A^2 v = (1, -2, -1)$. These three vectors are independent: the determinant of the matrix with these columns is $-2$. So $Z(e_3) = \mathbb{Q}^3$, and $e_3$ generates $V_A$. Then $V_A \cong \mathbb{Q}[x]/(m_{A,e_3})$ is a cyclic module. The next vector is $A^3 v = (-1, -8, -7) = 4A^2 v - 5Av + 2v$, so $m_{A,e_3} = x^3 - 4x^2 + 5x - 2 = (x - 1)^2 (x - 2)$.
2. For $u = e_1$, $Au = (0, -2, -2)$ and $A^2 u = (-2, -6, -6) = 3Au - 2u$. So $m_{A,e_1} = x^2 - 3x + 2 = (x - 1)(x - 2)$, and $Z(e_1)$ is a plane. It is a submodule of $V_A$ isomorphic to $\mathbb{Q}[x]/((x - 1)(x - 2))$.

Since $V_A$ is cyclic with the annihilator $((x - 1)^2(x - 2))$, $m_A = (x - 1)^2 (x - 2)$. @fig:canf-cyclic-vectors draws the two sequences.
:::

::: figure fig:canf-cyclic-vectors {fig=a4-canf-cyclic-vectors width=0.95}
The vectors $v$, $Av$ and $A^2 v$ for the matrix $A$ of @ex:canf-module. Left: $u = e_1$, whose three vectors lie in one plane, the cyclic subspace $Z(e_1)$. Right: $v = e_3$, whose three vectors span $\mathbb{Q}^3$. In the basis $v, Av, A^2 v$ the matrix of $A$ is the companion matrix of $(x - 1)^2(x - 2)$.
:::

::: check chk:canf-module
1. Let $A = \operatorname{diag}(1, 2)$. Is $V_A$ cyclic? Find $\operatorname{Ann}(V_A)$ and $\operatorname{Ann}(e_1)$.
2. Let $A = I_2$. Show that $V_A \cong F[x]/(x - 1) \oplus F[x]/(x - 1)$, and that $V_A$ is not cyclic.
3. Which subspaces of $\mathbb{R}^2$ are submodules of $V_A$ for $A = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$?
:::
