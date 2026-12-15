---
title: Multilinear maps
---

Chapter 11 turned maps of two vectors into linear maps. The determinant of an $n \times n$ matrix is a map of $n$ vectors, its columns, and the triple product $u \cdot (v \times w)$ of A1 is a map of three. This section gives the general notion and then the special class of maps that contains the determinant.

::: definition def:wedge-multilinear (Multilinear map)
Let $V_1, \dots, V_k$ and $W$ be vector spaces over a field $F$. A map $f : V_1 \times \dots \times V_k \to W$ is a **multilinear map**, or a $k$-linear map, if it is linear in each argument when the other arguments are fixed: for each $i$,
$$ f(\dots, v_i + v_i', \dots) = f(\dots, v_i, \dots) + f(\dots, v_i', \dots), \qquad f(\dots, c\, v_i, \dots) = c\, f(\dots, v_i, \dots), $$
where the dots stand for the same vectors in all three places. When $W = F$, a multilinear map is a multilinear form. When all $V_i$ are one space $V$, we write $V^k$ for $V \times \dots \times V$.
:::

A bilinear map of @def:tp-bilinear is a 2-linear map. Here are more examples, each over a field $F$.

::: example ex:wedge-multilinear-maps (Multilinear maps)
1. The product $(x_1, \dots, x_k) \mapsto x_1 x_2 \cdots x_k$ of $k$ numbers is a $k$-linear form on $F^k$.
2. For linear forms $\varphi_1, \dots, \varphi_k$ on $V$, the map $(v_1, \dots, v_k) \mapsto \varphi_1(v_1) \varphi_2(v_2) \cdots \varphi_k(v_k)$ is a $k$-linear form on $V^k$.
3. The determinant of the matrix with the columns $v_1, \dots, v_n$ is an $n$-linear form on $(F^n)^n$. This is the first rule of @def:determinant, applied to the transpose (@prop:det-transpose).
4. The product of three matrices, $(A, B, C) \mapsto ABC$, is a 3-linear map on triples of $n \times n$ matrices.
5. The map $(u, v) \mapsto u \otimes v$ of Chapter 11 is bilinear, and $(v_1, \dots, v_k) \mapsto v_1 \otimes \dots \otimes v_k$ is $k$-linear with values in the tensor product $V_1 \otimes \dots \otimes V_k$.
:::

The last example is the universal one. The construction of @sec:tp-construction works for $k$ factors without change, or you can form $(V_1 \otimes V_2) \otimes V_3$ and so on, and use the associativity of @thm:tp-isomorphisms. The result is a space $V_1 \otimes \dots \otimes V_k$ with a basis of the tensors $e^{(1)}_{i_1} \otimes \dots \otimes e^{(k)}_{i_k}$, one basis vector $e^{(j)}_{i_j}$ from each factor. It has this property: every $k$-linear map $f$ on $V_1 \times \dots \times V_k$ is $L(v_1 \otimes \dots \otimes v_k)$ for exactly one linear map $L$ on the tensor product. As in @prop:tp-bilinear-basis, a $k$-linear map is fixed by its values on the tuples of basis vectors, and these values can be any vectors of $W$. So the $k$-linear forms on $V^k$, for $\dim V = n$, form a space of dimension $n^k$.

## Alternating maps

The determinant has two more properties: it is zero when two columns are equal, and it changes sign when two columns change places. A1 took the first one as a rule and derived the second. We do the same.

::: definition def:wedge-alternating (Alternating map)
A $k$-linear map $f : V^k \to W$ is **alternating** if $f(v_1, \dots, v_k) = 0$ whenever $v_i = v_j$ for some $i \ne j$.
:::

::: proposition prop:wedge-alternating-rules (Rules for alternating maps)
Let $f : V^k \to W$ be alternating.

1. If two arguments change places, $f$ changes sign: $f(\dots, v_j, \dots, v_i, \dots) = -f(\dots, v_i, \dots, v_j, \dots)$.
2. For each permutation $\sigma$ of $\{1, \dots, k\}$, $f(v_{\sigma(1)}, \dots, v_{\sigma(k)}) = \operatorname{sgn} \sigma \; f(v_1, \dots, v_k)$.
3. If a multiple of one argument is added to another, $f$ does not change.
4. If $v_1, \dots, v_k$ are linearly dependent, then $f(v_1, \dots, v_k) = 0$.
:::

::: proof
For part 1, write only the places $i$ and $j$, and put $v_i + v_j$ in both of them. The map is alternating, so this gives 0, and linearity in each of the two places gives
$$ 0 = f(v_i + v_j, v_i + v_j) = f(v_i, v_i) + f(v_i, v_j) + f(v_j, v_i) + f(v_j, v_j) = f(v_i, v_j) + f(v_j, v_i) . $$
For part 2, write $\sigma$ as a product of transpositions. Each one changes the sign by part 1, and the number of transpositions is even exactly when $\operatorname{sgn} \sigma = 1$ (@def:permutation-sign). For part 3, $f(\dots, v_i + c v_j, \dots, v_j, \dots) = f(\dots, v_i, \dots, v_j, \dots) + c f(\dots, v_j, \dots, v_j, \dots)$, and the last term is 0. For part 4, one of the vectors, say $v_i$, is a combination $\sum_{j \ne i} c_j v_j$ of the others. Linearity in the place $i$ gives $f(v_1, \dots, v_k) = \sum_{j \ne i} c_j f(\dots, v_j, \dots)$, where $v_j$ stands in the place $i$, and each term has $v_j$ in two places, so it is 0.
:::

@fig:wedge-dependent shows part 4 for the volume in space: when the third edge of a box falls into the plane of the other two, the box is flat. Part 4 also says that an alternating $k$-linear map on a space of dimension $n < k$ is zero, since $k$ vectors in such a space are always dependent.

::: figure fig:wedge-dependent {fig=a2-wedge-dependent width=0.95}
The boxes on $u = (1.4, 0, 0)$, $v = (0.4, 1.3, 0)$ and $w = (0.3, 0.4, h)$ for $h = 1.2$, $0.6$ and $0$. The determinant $\det[u \; v \; w] = 1.82 h$ is an alternating form in the three edges. In (c) the three vectors lie in one plane, they are dependent, and the volume is 0.
:::

::: pitfall pit:wedge-antisymmetric (Sign changes do not give alternating maps in characteristic 2)
A $k$-linear map with the property of part 1 is called antisymmetric. Every alternating map is antisymmetric. If $1 + 1 \ne 0$ in $F$, the converse holds: from $f(v, v) = -f(v, v)$ you get $2 f(v, v) = 0$, so $f(v, v) = 0$. Over the field $\mathbb{F}_2$ of Chapter 1 the converse fails. The bilinear form $f(x, y) = x_1 y_1$ on $\mathbb{F}_2^2$ is symmetric, and since $-1 = 1$ in $\mathbb{F}_2$, it is also antisymmetric. But $f(e_1, e_1) = 1$, so it is not alternating. This is why @def:wedge-alternating asks for zero on equal arguments and not for a change of sign.
:::

## The determinant as an alternating form

The alternating $n$-linear forms on $F^n$ are all multiples of one of them. This is the uniqueness theorem of A1 in a new form.

::: proposition prop:wedge-top-forms (Alternating forms of $n$ vectors in $F^n$)
Let $D$ be an alternating $n$-linear form on $(F^n)^n$. Then $D(v_1, \dots, v_n) = D(e_1, \dots, e_n) \det[v_1 \; \cdots \; v_n]$ for all $v_1, \dots, v_n$. So these forms make a space of dimension 1, spanned by the determinant.
:::

::: proof
Write $v_j = \sum_i a_{ij} e_i$. Expand $D(v_1, \dots, v_n)$ by linearity in each place:
$$ D(v_1, \dots, v_n) = \sum_{i_1, \dots, i_n} a_{i_1 1} a_{i_2 2} \cdots a_{i_n n} \, D(e_{i_1}, \dots, e_{i_n}) . $$
A term with two equal indices is 0, since $D$ is alternating. In the other terms, $j \mapsto i_j$ is a permutation $\sigma$, and part 2 of @prop:wedge-alternating-rules gives $D(e_{\sigma(1)}, \dots, e_{\sigma(n)}) = \operatorname{sgn} \sigma \, D(e_1, \dots, e_n)$. So
$$ D(v_1, \dots, v_n) = D(e_1, \dots, e_n) \sum_{\sigma} \operatorname{sgn} \sigma \; a_{\sigma(1) 1} \cdots a_{\sigma(n) n} , $$
and the sum is the determinant of the matrix $A = [a_{ij}]$ by @thm:det-formula and @prop:det-transpose.
:::

The proof does more than A1 did. It never used that $F$ is $\mathbb{R}$, and it shows where the formula with permutations comes from: the $n^n$ terms of the expansion of a multilinear form shrink to the $n!$ terms with distinct indices. The next section turns this computation into a space.

::: check chk:wedge-multilinear
1. Is $(u, v, w) \mapsto u \cdot (v \times w)$ on $(\mathbb{R}^3)^3$ alternating? Is $(u, v) \mapsto u \times v$ alternating?
2. Let $f$ be an alternating 3-linear form with $f(e_1, e_2, e_3) = 2$. Find $f(e_3, e_1, e_2)$ and $f(e_1 + e_2, e_2, e_3)$.
3. What is the dimension of the space of all 3-linear forms on $(F^2)^3$, and of the space of the alternating ones?
:::
