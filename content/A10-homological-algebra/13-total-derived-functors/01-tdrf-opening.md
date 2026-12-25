---
title: Two algebras with one derived category
---

## Three vertices in a row

Let $k$ be a field. Let $R$ be the ring of upper triangular $3 \times 3$ matrices over $k$, with the matrix units $e_{ij}$ for $i \leq j$. A left $R$-module $M$ is the direct sum of the spaces $M_i = e_{ii}M$, and $e_{12}$ and $e_{23}$ act as linear maps
$$ M_3 \to M_2 \to M_1 . $$ {#eq:tdrf-row}
So $R$ is the path algebra of a row of two arrows, and its modules are the representations of this quiver (@prop:lmod-quiver-modules).

The products $e_{13}r$ and $re_{13}$ are multiples of $e_{13}$. So $ke_{13}$ is an ideal, and
$$ S = R/ke_{13} $$ {#eq:tdrf-relation}
is an algebra of dimension $5$. As $e_{13} = e_{12}e_{23}$, a left $S$-module is a row @eq:tdrf-row in which the composite is $0$.

::: example ex:tdrf-opening (Modules and global dimension)
For $1 \leq i \leq j \leq 3$ let $[i, j]$ be the $R$-module with $k$ at the vertices $i, \dots, j$ and $0$ elsewhere, where the maps between the spaces $k$ are $1$. These six modules are the indecomposable $R$-modules of finite dimension. The projective module $P_j = Re_{jj}$ is $[1, j]$, so $P_1 \subset P_2 \subset P_3$ and $[i, j] = P_j/P_{i-1}$ with $P_0 = 0$.

For every $R$-module $M$ the sequence
$$ 0 \to P_1 \otimes_k M_2 \oplus P_2 \otimes_k M_3 \to \bigoplus_{i=1}^{3} P_i \otimes_k M_i \to M \to 0 , \qquad x \otimes m \mapsto xe_{i,i+1} \otimes m - x \otimes e_{i,i+1}m , $$ {#eq:tdrf-standard}
is exact, with $x \in P_i$ and $m \in M_{i+1}$ in the first term. So $\operatorname{gl.dim} R = 1$. The module $[2, 2] = P_2/P_1$ is not projective.

Over $S$ all these modules are left except $[1, 3]$. The projective modules are $S_1 = [1, 1]$, $[1, 2]$ and $[2, 3]$. The simple module $S_3 = [3, 3]$ has the minimal resolution
$$ 0 \to [1, 1] \to [1, 2] \to [2, 3] \to S_3 \to 0 . $$ {#eq:tdrf-relation-resolution}
So $\operatorname{Ext}^2_S(S_3, S_1) = k$. The other two simple modules have the projective dimensions $0$ and $1$. Every module has a finite filtration with semisimple layers, so $\operatorname{gl.dim} S = 2$.
:::

By @prop:exto-morita no equivalence exists between the $R$-modules and the $S$-modules. An equivalence of derived categories must send some modules to complexes.

## What a functor must do

An additive functor $F\colon \mathcal{A} \to \mathcal{B}$ acts on complexes and on homotopy classes. It acts on derived categories without a correction only if it keeps acyclic complexes, that is, only if it is exact. We look for the best substitute. For a module $T$ with good properties, we apply this to $F = \operatorname{Hom}_R(T, -)$. The values are modules over the endomorphism ring of $T$. The complexes $\mathbf{R}F(A)$ with more than one cohomology group are exactly what is missing in the abelian categories.

The answer to the opening question is in Section 13.7. There $T$ is a sum of three of the six modules, its endomorphism ring is $S$ with the order of the products reversed, and $\mathbf{R}F$ is an equivalence $\mathsf{D}(R) \to \mathsf{D}(S)$.

::: check chk:tdrf-opening
1. Find $\dim \operatorname{Hom}_R([i, j], [i', j'])$ for $[i, j] = [1, 2]$ and all $[i', j']$.
2. Is $\operatorname{Hom}_R(P_j, -)$ exact? What is $\operatorname{Hom}_R(P_j, M)$?
3. Check that the dimensions in @eq:tdrf-standard fit at the vertex $1$.
:::
