---
title: Representations of quivers
---

A $k[x]$-module is a vector space with one matrix. What if there are several matrices, with no condition, going between several spaces? A quiver records the shape of such data, and its path algebra is the ring whose modules are that data.

## Quivers and their representations

A **quiver** $Q$ is a directed graph: a finite set of vertices, a finite set of arrows, and for each arrow $a$ a source vertex $s(a)$ and a target vertex $t(a)$. Loops and several arrows between the same two vertices are allowed. Three quivers will occur again and again:

- $A_2$: two vertices $1$ and $2$ and one arrow $1 \to 2$.
- The loop quiver: one vertex and one arrow from it to itself.
- The Kronecker quiver: two vertices and two arrows $1 \to 2$.

::: definition def:lmod-quiver-representation (Representation of a quiver)
Let $Q$ be a quiver and $k$ a field. A **representation of a quiver** $Q$ over $k$ is a choice of a vector space $V_i$ for each vertex $i$ and a linear map $V_a : V_{s(a)} \to V_{t(a)}$ for each arrow $a$. A morphism $f : V \to W$ of representations is a choice of linear maps $f_i : V_i \to W_i$ with $f_{t(a)} V_a = W_a f_{s(a)}$ for each arrow $a$. The dimension vector of $V$ lists the numbers $\dim V_i$.
:::

::: lean def:lmod-quiver-representation
:::

When all $V_i$ have finite dimension, a representation is a list of matrices, one for each arrow, of the right sizes. A representation of the loop quiver is a space $V$ with one matrix $A : V \to V$, that is, a $k[x]$-module. A morphism is a matrix $f$ with $fA = Bf$, a homomorphism of $k[x]$-modules. A representation of the Kronecker quiver is a pair of matrices $A, B : V_1 \to V_2$, with no condition at all.

Direct sums are formed vertex by vertex: $(V \oplus W)_i = V_i \oplus W_i$, with block diagonal matrices on the arrows. A representation is indecomposable if it is not zero and is not the direct sum of two nonzero representations.

## The quiver with one arrow

The representations of $A_2$ are the matrices $A : V_1 \to V_2$. Here we can list them all (@fig:lmod-quiver).

::: proposition prop:lmod-two-vertex (Representations of one arrow) {lean="none: this library has not stated the direct sum yet"}
Every representation $A : V_1 \to V_2$ of $A_2$ of finite dimension is a direct sum of copies of three indecomposable representations:
$$
S_1 = (k \to 0), \qquad S_2 = (0 \to k), \qquad P_1 = (k \xrightarrow{1} k).
$$
If $A$ has rank $r$, there are $r$ copies of $P_1$, $\dim V_1 - r$ copies of $S_1$ and $\dim V_2 - r$ copies of $S_2$.
:::

::: proof
An isomorphism of representations $(f_1, f_2)$ replaces $A$ by $f_2 A f_1^{-1}$, a change of basis in each space. By the rank normal form of A1, there are bases in which $A = \begin{pmatrix} I_r & 0 \\ 0 & 0 \end{pmatrix}$. The first $r$ basis vectors of $V_1$, each with its image, give $r$ copies of $P_1$. The other basis vectors of $V_1$ go to $0$ and give the copies of $S_1$. The other basis vectors of $V_2$ are not hit and give the copies of $S_2$. The representations $S_1$ and $S_2$ have total dimension $1$, so they are indecomposable. A splitting of $P_1$ into two nonzero summands would have to be $(k \to 0) \oplus (0 \to k)$, with the map $0$, but the map of $P_1$ is not $0$.
:::

::: figure fig:lmod-quiver {fig=a6-lmod-quiver width=0.9}
The quiver $A_2$ and its three indecomposable representations $S_1 = (k \to 0)$, $P_1 = (k \to k)$ and $S_2 = (0 \to k)$. Below, the matrix $\begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix} : k^3 \to k^2$ of rank $2$, split as $P_1 \oplus P_1 \oplus S_1$.
:::

The numbers of copies depend only on $r$ and the dimensions, so the decomposition is unique up to order; Chapter 9 proves such uniqueness for every module of finite length.

For the loop quiver there are infinitely many indecomposable representations: over an algebraically closed field they are the Jordan blocks $J_n(\lambda)$, by Chapter 4. For the Kronecker quiver the list is longer still, and Kronecker found it in 1890 for pairs of matrices; @exr:lmod-kronecker treats the dimension vector $(1, 1)$. Gabriel showed in 1972 that a connected quiver has only finitely many indecomposable representations exactly when its underlying graph is a Dynkin diagram of type A, D or E [@gabriel1972].

## The path algebra

A path in $Q$ is a sequence of arrows $a_1, \dots, a_m$ with $t(a_j) = s(a_{j+1})$, written $a_m \cdots a_2 a_1$ like a composite of maps. For each vertex $i$ there is also a path $e_i$ of length $0$.

::: definition def:lmod-path-algebra (Path algebra) {lean="none: Mathlib has paths in a quiver but no path algebra, the ring with the paths as a basis and concatenation as the product"}
The **path algebra** $kQ$ is the vector space with basis the paths of $Q$. The product of two paths $q$ and $p$ is the path $qp$ ($p$ first, then $q$) if $p$ ends where $q$ starts, and $0$ otherwise. The sum $e_1 + \dots + e_n$ of the paths of length $0$ is the identity.
:::

::: example ex:lmod-path-algebras (Three path algebras)
1. For $A_2$ the paths are $e_1$, $e_2$ and $a$. The products are $e_i^2 = e_i$, $e_1e_2 = e_2e_1 = 0$, $ae_1 = e_2a = a$, and all other products are $0$. Sending $e_1 \mapsto E_{11}$, $e_2 \mapsto E_{22}$ and $a \mapsto E_{21}$ gives an isomorphism of $kA_2$ with the lower triangular $2 \times 2$ matrices, a copy of $T_2(k)$.
2. For the loop quiver the paths are $e, x, x^2, \dots$, and $kQ = k[x]$.
3. For the quiver with one vertex and two loops $x$ and $y$, the paths are the words in $x$ and $y$, and $kQ$ is the free algebra $k\langle x, y\rangle$. Its modules are vector spaces with two matrices that need not commute. The $k[x, y]$-modules of @sec:lmod-concrete are the modules over its quotient by the two-sided ideal generated by $xy - yx$.
:::

::: proposition prop:lmod-quiver-modules (Representations are modules) {lean="none: the proof rests on the path algebra, which is not in Lean yet"}
Representations of $Q$ and left $kQ$-modules are the same data. To a representation $V$ attach $M = \bigoplus_i V_i$, with $e_i$ acting as the projection onto $V_i$ and an arrow $a$ acting as $V_a$ on $V_{s(a)}$ and as $0$ on the other $V_j$. To a module $M$ attach the spaces $V_i = e_iM$, and let $V_a$ be the action of $a$ on $e_{s(a)}M$. Morphisms of representations are the homomorphisms of $kQ$-modules.
:::

::: proof
The elements $e_i$ are idempotents with $e_ie_j = 0$ for $i \neq j$ and sum $1$, so $M = \bigoplus e_iM$ for every module $M$, by the argument of @thm:lmod-summands-idempotents applied $n$ times. Since $a = e_{t(a)}ae_{s(a)}$, the arrow $a$ maps $e_{s(a)}M$ into $e_{t(a)}M$ and kills the other $e_jM$. So a module gives a representation, and the action of every path is fixed by the actions of the arrows, so the two constructions are inverse. A linear map $f : M \to N$ commutes with all $e_i$ exactly when it is a list of maps $f_i : e_iM \to e_iN$, and it commutes with an arrow $a$ exactly when $f_{t(a)}V_a = W_af_{s(a)}$.
:::

So the study of modules over the triangular ring $T_2(k)$ is the study of single matrices between two spaces, and @prop:lmod-two-vertex lists all of its modules of finite dimension. Representations of quivers give many rings whose modules can be drawn, and they will serve as examples through the book: projective modules in Chapter 3, length in Chapter 9 and the radical in Chapter 12.

::: check chk:lmod-quivers
1. Split the representation $\begin{pmatrix} 1 & 2 \\ 2 & 4 \end{pmatrix} : k^2 \to k^2$ of $A_2$ into indecomposables.
2. What is the dimension of $kQ$ for the quiver $1 \to 2 \to 3$?
3. Which $kA_2$-module is the left ideal $kA_2 e_1$?
:::
