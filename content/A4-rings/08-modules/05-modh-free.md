---
title: Free modules
---

## Bases

The words of A1 carry over. A family $(e_i)_{i \in I}$ of elements of an $R$-module $M$ *spans* $M$ when every element is a combination $r_1 e_{i_1} + \dots + r_k e_{i_k}$ of finitely many of them. It is *linearly independent* when such a combination of distinct $e_i$ is $0$ only if all its coefficients are $0$. A *basis* is a linearly independent family that spans $M$.

::: definition def:modh-free (Free module)
An $R$-module is a **free module** when it has a basis.
:::

::: lean def:modh-free
:::

If $(e_i)$ is a basis of $M$, then each $m \in M$ is a combination of the $e_i$ in exactly one way, as in A1. So $M$ is isomorphic to the direct sum of copies of $R$, one for each $i$. When the basis has $n$ elements, $M \cong R^n$.

::: example ex:modh-free (Free and not free)
1. $R^n$ is free, with the basis $e_1, \dots, e_n$ of the standard columns. $R[x]$ is free, with the basis $1, x, x^2, \dots$.
2. A free abelian group of A3, Chapter 8 is a free $\mathbb{Z}$-module, and conversely.
3. For $n \geq 2$, $\mathbb{Z}/n$ is not free over $\mathbb{Z}$. Each element $m$ has $nm = 0$ with $n \neq 0$, so no element is linearly independent, and the only module with an empty basis is $0$.
4. The ring $\mathbb{Z}/6$ is free as a module over itself, with basis $1$. Its submodule $\{0, 2, 4\}$ is not free over $\mathbb{Z}/6$: each element $m$ of it has $3m = 0$ with $3 \neq 0$ in $\mathbb{Z}/6$.
:::

So a submodule of a free module need not be free. Over a principal ideal domain it is, by Chapter 9.

::: pitfall pit:modh-basis (Spanning sets and independent sets)
In a vector space, every spanning set contains a basis, and every independent set lies in a basis. Over $\mathbb{Z}$ both fail. The set $\{2, 3\}$ spans $\mathbb{Z}$, since $3 - 2 = 1$, but it is not independent, since $3 \cdot 2 - 2 \cdot 3 = 0$. No subset of it is a basis: $\{2\}$ and $\{3\}$ do not span. The set $\{2\}$ is independent, but it lies in no basis. The only bases of $\mathbb{Z}$ are $\{1\}$ and $\{-1\}$.
:::

## The universal property

The point of a basis is that maps out of a free module can be built freely.

::: theorem thm:modh-free-universal (Maps out of a free module)
Let $M$ be a free $R$-module with basis $(e_i)_{i \in I}$, and let $N$ be an $R$-module. For each family $(n_i)_{i \in I}$ of elements of $N$ there is exactly one homomorphism $\varphi: M \to N$ with $\varphi(e_i) = n_i$ for all $i$.
:::

::: proof
Each $m \in M$ is $\sum_i r_i e_i$ for exactly one family $(r_i)$ with only finitely many $r_i \neq 0$. Put $\varphi(m) = \sum_i r_i n_i$. This is well defined by the uniqueness of the $r_i$. It is a homomorphism, since the coefficients of $m + m'$ and of $rm$ are $r_i + r'_i$ and $r r_i$. It sends $e_i$ to $n_i$. Any homomorphism $\psi$ with $\psi(e_i) = n_i$ has $\psi(m) = \sum_i r_i \psi(e_i) = \varphi(m)$, so $\varphi$ is the only one.
:::

::: lean thm:modh-free-universal
:::

The theorem shows that every module is a quotient of a free module.

::: proposition prop:modh-quotient-of-free (Every module is a quotient of a free module)
Let $(m_i)_{i \in I}$ be a family that spans the $R$-module $M$, and let $F$ be free with basis $(e_i)_{i \in I}$. The homomorphism $\pi: F \to M$ with $\pi(e_i) = m_i$ is onto, and $M \cong F / \ker \pi$. If $M$ is spanned by $n$ elements, then $M \cong R^n / K$ for a submodule $K$ of $R^n$.
:::

::: proof
The map $\pi$ exists by @thm:modh-free-universal. Its image contains every $m_i$, so it is $M$. Apply the first isomorphism theorem (@thm:modh-isomorphism-theorems).
:::

::: lean prop:modh-quotient-of-free
:::

## Matrices

A homomorphism $\varphi: R^m \to R^n$ is fixed by the columns $\varphi(e_1), \dots, \varphi(e_m)$ of $R^n$. Put them side by side as an $n \times m$ matrix $A$ over $R$. Then $\varphi(v) = Av$ for every column $v$.

::: proposition prop:modh-free-matrices (Homomorphisms of free modules are matrices)
The map $A \mapsto (v \mapsto Av)$ is an isomorphism of $R$-modules from the $n \times m$ matrices over $R$ to $\operatorname{Hom}_R(R^m, R^n)$. The composite of $v \mapsto Bv$ and $v \mapsto Av$ is $v \mapsto ABv$. The map $v \mapsto Av$ on $R^n$ is an isomorphism exactly when $\det A$ is a unit of $R$.
:::

::: proof
By @thm:modh-free-universal each homomorphism comes from exactly one matrix, its matrix of columns $\varphi(e_j)$. The sums, scalar multiples and composites match, as in A1. For the last part, the determinant and the adjugate are defined over every commutative ring by the same formulas as over a field. The identities $\det(AB) = \det A \det B$ and $A \operatorname{adj}(A) = \operatorname{adj}(A) A = (\det A) I$ hold there too. Each entry of each side is a polynomial in the entries of $A$ and $B$, with integer coefficients. The two sides agree for all real entries, so they are equal as polynomials, and then they agree for entries in any commutative ring. If $\det A = u$ is a unit, then $u^{-1}\operatorname{adj}(A)$ is an inverse of $A$. If $AB = I$, then $\det A \det B = 1$, so $\det A$ is a unit.
:::

::: lean prop:modh-free-matrices
:::

So the automorphisms of $\mathbb{Z}^n$ are the integer matrices with determinant $\pm 1$, as in A3 (@prop:fab-unimodular). Over $F[x]$ they are the polynomial matrices whose determinant is a nonzero constant.

## The rank

Over a field, a space with a basis of $m$ vectors and a basis of $n$ vectors has $m = n$. Over a nonzero commutative ring the same holds, and the proof brings the question to a field.

For an ideal $I$ of $R$ and a module $M$, let $IM$ be the submodule generated by the products $am$ with $a \in I$ and $m \in M$. The quotient $M/IM$ is a module over $R/I$, with $(r + I)(m + IM) = rm + IM$. This is well defined, since $am \in IM$ for $a \in I$.

::: theorem thm:modh-rank (The rank is well defined)
Let $R$ be a nonzero commutative ring. If $R^m \cong R^n$, then $m = n$. So all bases of a free module with a finite basis have the same number of elements.
:::

::: proof
The ring $R$ has a maximal ideal $\mathfrak{m}$, by @prop:rquo-maximal-exists, and $k = R/\mathfrak{m}$ is a field (@thm:rquo-prime-maximal). In $R^n$ the submodule $\mathfrak{m}R^n$ is the set of the columns with all entries in $\mathfrak{m}$. So reduction of each entry modulo $\mathfrak{m}$ gives an isomorphism $R^n / \mathfrak{m}R^n \cong k^n$ of vector spaces over $k$.

Let $\varphi: R^m \to R^n$ be an isomorphism. It maps $\mathfrak{m}R^m$ into $\mathfrak{m}R^n$, since $\varphi(am) = a\varphi(m)$, and its inverse maps $\mathfrak{m}R^n$ into $\mathfrak{m}R^m$. So $\varphi$ induces an isomorphism $R^m/\mathfrak{m}R^m \to R^n/\mathfrak{m}R^n$, and it is $k$-linear. So $k^m \cong k^n$ as vector spaces over $k$, and $m = n$ by the dimension of A1.

If $M$ has bases with $m$ and with $n$ elements, then $R^m \cong M \cong R^n$, and so $m = n$.
:::

::: lean thm:modh-rank
:::

::: definition def:modh-rank (Rank of a free module)
The **rank of a free module** $M$ with a finite basis is the number of elements of a basis.
:::

::: lean def:modh-rank
:::

For $R = \mathbb{Z}$ the rank is the rank of a free abelian group (A3, @thm:fab-rank-invariant). The proof there reduces modulo $2$, which is the same proof with $\mathfrak{m} = 2\mathbb{Z}$.

## The rationals are not free

A torsion-free abelian group need not be free. The rationals are the standard example.

::: proposition prop:modh-q-not-free (The rationals are not free over the integers)
The $\mathbb{Z}$-module $\mathbb{Q}$ is not free.
:::

::: proof
Any two nonzero elements $a/b$ and $c/d$ of $\mathbb{Q}$ are linearly dependent over $\mathbb{Z}$:
$$ bc \cdot \frac{a}{b} - ad \cdot \frac{c}{d} = ac - ac = 0 , $$
and $bc \neq 0$. So a basis of $\mathbb{Q}$ has at most one element. It is not empty, since $\mathbb{Q} \neq 0$. If $\{q\}$ were a basis, then $q \neq 0$ and $\mathbb{Q} = \mathbb{Z}q$. But $q/2 \notin \mathbb{Z}q$, since $q/2 = nq$ gives $n = 1/2$.
:::

::: lean prop:modh-q-not-free
:::

@fig:modh-q-not-free shows the idea of the proof. Every cyclic submodule $\mathbb{Z}q$ misses $q/2$, and the chain $\mathbb{Z} \subset \tfrac12\mathbb{Z} \subset \tfrac14\mathbb{Z} \subset \cdots$ never stops inside $\mathbb{Q}$. The same proof shows that $\mathbb{Q}$ is not finitely generated over $\mathbb{Z}$ (@exr:modh-q-not-free).

::: figure fig:modh-q-not-free {fig=a4-modh-q-not-free width=0.8}
The submodules $\mathbb{Z}$, $\tfrac12\mathbb{Z}$, $\tfrac14\mathbb{Z}$ and $\tfrac18\mathbb{Z}$ of $\mathbb{Q}$, drawn on four copies of the interval from $0$ to $2$. Each row has the points of the row above, and a new point halfway between each two of them. No row holds all the points of the next one.
:::

::: check chk:modh-free
1. Find a basis of the submodule $\{(a, b) \in \mathbb{Z}^2 : a + b \text{ is even}\}$ of $\mathbb{Z}^2$.
2. Is $\begin{pmatrix} 2 & 3 \\ 1 & 2 \end{pmatrix}$ an automorphism of $\mathbb{Z}^2$? Is $\begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}$?
3. Is $\mathbb{Z}[x]$ free over $\mathbb{Z}$? Is $\mathbb{Z}[\tfrac12]$, the set of the fractions $a/2^k$?
:::
