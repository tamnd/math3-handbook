---
title: Exterior powers
---

The proof of @prop:wedge-top-forms expands an alternating form on tuples of basis vectors. Do the same for $k$ vectors of $F^n$ with $k < n$. If $f$ is alternating and $k$-linear, and $v_j = \sum_i a_{ij} e_i$ for $j = 1, \dots, k$, then
$$ f(v_1, \dots, v_k) = \sum_{i_1, \dots, i_k} a_{i_1 1} \cdots a_{i_k k} \, f(e_{i_1}, \dots, e_{i_k}) . $$
The terms with a repeated index are 0. In each other term the indices form a set $S = \{s_1 < \dots < s_k\}$ in some order, and part 2 of @prop:wedge-alternating-rules moves them into increasing order at the cost of a sign. Collect the terms with the same set $S$. Their coefficients add up to the sum over the permutations of $S$ with signs, which is the determinant of the $k \times k$ matrix of the rows $s_1, \dots, s_k$ of $A = [v_1 \; \cdots \; v_k]$. We write $A_S$ for this matrix. So
$$ f(v_1, \dots, v_k) = \sum_{S} \det(A_S) \, f(e_{s_1}, \dots, e_{s_k}) , $$ {#eq:wedge-expand}
where $S$ runs over the $k$-element subsets of $\{1, \dots, n\}$. An alternating map is fixed by its $\binom{n}{k}$ values on the increasing tuples of basis vectors. We now build the space in which these values live.

::: definition def:wedge-exterior-power (Exterior power)
Let $V$ be a vector space over $F$ and $k \ge 1$. An **exterior power** $\Lambda^k V$ is a vector space with an alternating $k$-linear map $V^k \to \Lambda^k V$, written $(v_1, \dots, v_k) \mapsto v_1 \wedge \dots \wedge v_k$. It has this universal property: for every vector space $W$ and every alternating $k$-linear map $f : V^k \to W$ there is exactly one linear map $L : \Lambda^k V \to W$ with
$$ L(v_1 \wedge \dots \wedge v_k) = f(v_1, \dots, v_k) \quad \text{for all } v_1, \dots, v_k \in V . $$
We set $\Lambda^0 V = F$ and $\Lambda^1 V = V$. The elements of $\Lambda^k V$ are called $k$-vectors, and the elements $v_1 \wedge \dots \wedge v_k$ are the wedges of $k$ vectors.
:::

::: lean def:wedge-exterior-power
:::

As in @thm:tp-universal, two exterior powers are isomorphic by exactly one isomorphism that maps wedges to wedges, so we may speak of the exterior power.

::: proposition prop:wedge-construction (Construction of $\Lambda^k V$) {lean="none: Mathlib builds the exterior power inside the exterior algebra, not as this quotient of the tensor power"}
Let $A_k$ be the subspace of $V^{\otimes k} = V \otimes \dots \otimes V$ spanned by the tensors $v_1 \otimes \dots \otimes v_k$ with $v_i = v_j$ for some $i \ne j$. The quotient space $V^{\otimes k} / A_k$, with $v_1 \wedge \dots \wedge v_k$ defined as the class of $v_1 \otimes \dots \otimes v_k$, is an exterior power of $V$.
:::

::: proof
The composite of $(v_1, \dots, v_k) \mapsto v_1 \otimes \dots \otimes v_k$ and the quotient map $\pi$ is $k$-linear, and it is alternating, since a tensor with two equal factors lies in $A_k$. An alternating $f$ gives a linear map $\tilde L$ on $V^{\otimes k}$ by the universal property of the tensor product. It is 0 on the spanning tensors of $A_k$, so @thm:quo-universal gives $L$ on the quotient. The wedges span the quotient, so $L$ is unique. @exr:wedge-symmetric-construction writes out the same argument for symmetric maps.
:::

The wedge is linear in each vector and alternating, so the rules of @prop:wedge-alternating-rules hold for it. In particular $v \wedge u = -u \wedge v$, $v \wedge v = 0$, and a wedge of dependent vectors is 0. With these rules, every wedge of basis vectors is $0$ or $\pm e_{s_1} \wedge \dots \wedge e_{s_k}$ with $s_1 < \dots < s_k$. For a set $S = \{s_1 < \dots < s_k\}$ we write
$$ e_S = e_{s_1} \wedge e_{s_2} \wedge \dots \wedge e_{s_k} , $$
and $e_{\emptyset} = 1 \in \Lambda^0 V$. For example $e_3 \wedge e_1 \wedge e_2 = -e_1 \wedge e_3 \wedge e_2 = e_1 \wedge e_2 \wedge e_3$: put the factors in increasing order and count the swaps.

::: theorem thm:wedge-basis (Basis of the exterior power)
Let $e_1, \dots, e_n$ be a basis of $V$ and $0 \le k \le n$. The $\binom{n}{k}$ elements $e_S$, for the $k$-element subsets $S$ of $\{1, \dots, n\}$, form a basis of $\Lambda^k V$. So $\dim \Lambda^k V = \binom{n}{k}$, and $\Lambda^k V = 0$ for $k > n$. In this basis, for vectors $v_1, \dots, v_k$ with the coordinate matrix $A = [v_1 \; \cdots \; v_k]$,
$$ v_1 \wedge \dots \wedge v_k = \sum_{S} \det(A_S) \, e_S . $$ {#eq:wedge-coords}
:::

::: proof
The map $(v_1, \dots, v_k) \mapsto v_1 \wedge \dots \wedge v_k$ is alternating, so @eq:wedge-expand applies to it with $f(e_{s_1}, \dots, e_{s_k}) = e_S$. This gives @eq:wedge-coords. The wedges span $\Lambda^k V$, and each wedge is a combination of the $e_S$, so the $e_S$ span. For $k > n$ there is no $k$-element subset, and $\Lambda^k V = 0$.

For the independence, fix a set $T$ with $k$ elements. The minor $\det(A_T)$ on the rows $T$ is $k$-linear and alternating in $v_1, \dots, v_k$, so it gives a linear form $L_T$ on $\Lambda^k V$. For $v_j = e_{s_j}$, the matrix $A_T$ is the identity if $S = T$, and it has a zero row if $S \ne T$. So $L_T(e_S)$ is 1 for $S = T$ and 0 otherwise. If $\sum_S c_S e_S = 0$, apply $L_T$ to get $c_T = 0$, for each $T$.
:::

::: lean thm:wedge-basis
:::

The coefficients in @eq:wedge-coords have a meaning in $\mathbb{R}^n$. For $k = 2$, the coefficient of $e_i \wedge e_j$ is $u_i v_j - u_j v_i$, the signed area of the parallelogram on the vectors $(u_i, u_j)$ and $(v_i, v_j)$ of the plane. That parallelogram is the shadow of the parallelogram on $u$ and $v$ on the plane of the coordinates $i$ and $j$.

::: example ex:wedge-r3 (A wedge in $\mathbb{R}^3$)
Let $u = (1, 2, 0)$ and $v = (0, 1, 3)$. The matrix $A = [u \; v]$ has the rows $(1, 0)$, $(2, 1)$, $(0, 3)$, and its three $2 \times 2$ minors give
$$ u \wedge v = \det \begin{bmatrix} 1 & 0 \\ 2 & 1 \end{bmatrix} e_1 \wedge e_2 + \det \begin{bmatrix} 1 & 0 \\ 0 & 3 \end{bmatrix} e_1 \wedge e_3 + \det \begin{bmatrix} 2 & 1 \\ 0 & 3 \end{bmatrix} e_2 \wedge e_3 = e_1 \wedge e_2 + 3\, e_1 \wedge e_3 + 6\, e_2 \wedge e_3 . $$
@fig:wedge-projections shows the three shadows. @sec:wedge-volume shows that the area of the parallelogram itself is $\sqrt{1^2 + 3^2 + 6^2} = \sqrt{46}$.
:::

::: figure fig:wedge-projections {fig=a2-wedge-projections width=1}
The parallelogram on $u = (1, 2, 0)$ and $v = (0, 1, 3)$, in dashed outline, and its shadows on the three coordinate planes. The shadows have the areas 1, 3 and 6, the coefficients of $u \wedge v$ on $e_1 \wedge e_2$, $e_1 \wedge e_3$ and $e_2 \wedge e_3$.
:::

The dimensions $\binom{n}{k}$ form a row of Pascal's triangle, and their sum is $2^n$, the number of subsets of $\{1, \dots, n\}$. @fig:wedge-subsets shows the basis for $n = 3$. The two ends $\Lambda^0 V = F$ and $\Lambda^n V$ are lines.

::: figure fig:wedge-subsets {fig=a2-wedge-subsets width=1}
(a) The basis elements $e_S$ for $V = F^3$, one for each subset $S$ of $\{1, 2, 3\}$, in rows by the size of $S$. A line joins $e_S$ to $e_T$ when $T$ has one element more than $S$. The rows have $1, 3, 3, 1$ elements. (b) The dimensions $\binom{n}{k}$ for $n = 0, \dots, 6$; the row $n = 3$ is the one of (a), and the numbers at the right are the sums $2^n$.
:::

::: pitfall pit:wedge-not-every (Not every $k$-vector is a wedge)
An element of $\Lambda^k V$ is a sum of wedges, and it need not be one wedge. In $\Lambda^2 F^4$ the element $e_1 \wedge e_2 + e_3 \wedge e_4$ is not $u \wedge v$ for any $u, v$: @thm:wedge-decomposable gives a test. For $k = 1$ and for $k = n - 1$, every element is a wedge (@exr:wedge-n-minus-one).
:::

::: check chk:wedge-powers
1. Write $(e_1 - e_3) \wedge (2e_1 + e_2 + e_3)$ in the basis $e_1 \wedge e_2$, $e_1 \wedge e_3$, $e_2 \wedge e_3$ of $\Lambda^2 F^3$.
2. What are the dimensions of $\Lambda^k F^5$ for $k = 0, \dots, 5$?
3. Write $e_4 \wedge e_2 \wedge e_1 \wedge e_3$ as $\pm e_1 \wedge e_2 \wedge e_3 \wedge e_4$.
:::
