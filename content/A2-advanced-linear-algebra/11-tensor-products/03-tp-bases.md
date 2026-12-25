---
title: Bases and rank
---

The universal property says what $V \otimes W$ does, but not how large it is. A basis answers this.

::: theorem thm:tp-basis (The basis of a tensor product)
Let $e_1, \dots, e_m$ be a basis of $V$ and $f_1, \dots, f_n$ a basis of $W$. Then the $mn$ tensors $e_i \otimes f_j$ form a basis of $V \otimes W$. In particular
$$ \dim (V \otimes W) = \dim V \cdot \dim W. $$ {#eq:tp-dimension}
:::

::: proof
*Spanning.* Let $v = \sum_i v_i e_i$ and $w = \sum_j w_j f_j$. Since $\otimes$ is bilinear,
$$ v \otimes w = \sum_{i=1}^{m} \sum_{j=1}^{n} v_i w_j \, e_i \otimes f_j. $$ {#eq:tp-pure-coordinates}
So every pure tensor is a combination of the $e_i \otimes f_j$, and by @prop:tp-sum-of-pure every tensor is.

*Independence.* Let $\varepsilon_1, \dots, \varepsilon_m$ be the dual basis of $V^{*}$ and $\varphi_1, \dots, \varphi_n$ the dual basis of $W^{*}$ (@thm:dual-basis): $\varepsilon_k(v) = v_k$ and $\varphi_l(w) = w_l$. For each pair $(k, l)$ the map $(v, w) \mapsto \varepsilon_k(v)\varphi_l(w)$ is bilinear, so there is a linear map $c_{kl} : V \otimes W \to F$ with $c_{kl}(v \otimes w) = v_k w_l$. In particular $c_{kl}(e_i \otimes f_j)$ is 1 when $(i, j) = (k, l)$ and 0 otherwise. If $\sum_{i, j} t_{ij}\, e_i \otimes f_j = 0$, apply $c_{kl}$ to get $t_{kl} = 0$. This holds for every $(k, l)$.
:::

::: lean thm:tp-basis
:::

The same proof works for spaces of infinite dimension with bases $(e_i)_{i \in I}$ and $(f_j)_{j \in J}$: the $e_i \otimes f_j$ form a basis of $V \otimes W$. In particular $F[x] \otimes F[y]$ has the basis $x^a \otimes y^b$, and it is isomorphic to the space $F[x, y]$ of polynomials in two variables by $p \otimes q \mapsto p(x)q(y)$.

## Tensors as matrices

By @thm:tp-basis a tensor $t \in V \otimes W$ has exactly one expression $t = \sum_{i, j} t_{ij}\, e_i \otimes f_j$. We call the $m \times n$ matrix $[t_{ij}]$ the coefficient matrix of $t$ in the two bases. The map $t \mapsto [t_{ij}]$ is an isomorphism from $V \otimes W$ to $F^{m \times n}$, and by @eq:tp-pure-coordinates it sends a pure tensor $v \otimes w$ to the matrix $[v_i w_j]$, the outer product of the coordinate vectors.

For $V = F^m$ and $W = F^n$ with their standard bases this gives
$$ F^m \otimes F^n \cong F^{m \times n}, \qquad v \otimes w \mapsto v w^{\mathsf T}. $$ {#eq:tp-matrices}
So the outer product of @sec:tp-problem is a tensor product, as we hoped. For $v = (1, 2, -1)$ and $w = (2, 0, 3)$ the tensor $v \otimes w$ has the coefficient matrix of @fig:tp-opening:
$$ v w^{\mathsf T} = \begin{bmatrix} 2 & 0 & 3 \\ 4 & 0 & 6 \\ -2 & 0 & -3 \end{bmatrix}. $$

The tensor depends only on $v$ and $w$; the matrix depends also on the bases. If the new coordinates are $P^{-1}v$ and $Q^{-1}w$ for invertible $P$ and $Q$, the coefficient matrix $C$ of every tensor becomes $P^{-1} C Q^{-\mathsf T}$, by linearity. Multiplying by invertible matrices on the two sides does not change the rank, and this leads to a definition of rank for tensors that needs no basis.

::: definition def:tp-tensor-rank (Rank of a tensor)
The **tensor rank** of $t \in V \otimes W$ is the least number $r$ such that $t$ is a sum of $r$ pure tensors. The zero tensor has rank 0.
:::

::: lean def:tp-tensor-rank
:::

The nonzero pure tensors are the tensors of rank 1. For a tensor in two factors the rank is a familiar number.

::: proposition prop:tp-rank-matrix (Tensor rank is matrix rank) {lean="none: this library has the tensor rank, but not its link with the rank of the coefficient matrix; the proof is long"}
The tensor rank of $t \in V \otimes W$ is the rank of its coefficient matrix in any pair of bases.
:::

::: proof
If $t = \sum_{k=1}^{r} v_k \otimes w_k$, the coefficient matrix is $C = \sum_k a_k b_k^{\mathsf T}$ with the coordinate vectors $a_k$ of $v_k$ and $b_k$ of $w_k$, so its columns lie in the span of $a_1, \dots, a_r$ and $\operatorname{rank} C \le r$. Conversely, a basis $a_1, \dots, a_r$ of the column space writes $C$ as a sum $\sum_k a_k b_k^{\mathsf T}$ of $r$ outer products, and this gives $t$ as a sum of $r$ pure tensors. @exr:tp-rank-matrix fills in the details.
:::

In particular, a nonzero tensor is pure exactly when its coefficient matrix has rank 1, which is when all its $2 \times 2$ minors $t_{ij} t_{kl} - t_{il} t_{kj}$ vanish. The tensor $e_1 \otimes e_1 + e_2 \otimes e_2$ of @pit:tp-not-pure has the coefficient matrix $I$ of rank 2, so it is not pure.

## Rules for tensor products of spaces

The tensor product behaves like a product of numbers: it is commutative, associative and distributive over direct sums, and $F$ is its unit. Each of these holds in the sense of one natural isomorphism.

::: theorem thm:tp-isomorphisms (Commutativity, associativity, unit and distributivity)
Let $U$, $V$, $V_1$, $V_2$ and $W$ be finite-dimensional vector spaces over $F$. There are unique linear isomorphisms
$$ V \otimes W \to W \otimes V, \qquad v \otimes w \mapsto w \otimes v, $$
$$ (U \otimes V) \otimes W \to U \otimes (V \otimes W), \qquad (u \otimes v) \otimes w \mapsto u \otimes (v \otimes w), $$
$$ F \otimes V \to V, \qquad c \otimes v \mapsto cv, $$
$$ (V_1 \oplus V_2) \otimes W \to (V_1 \otimes W) \oplus (V_2 \otimes W), \qquad (v_1 + v_2) \otimes w \mapsto (v_1 \otimes w, v_2 \otimes w). $$
:::

::: proof
Each map comes from a bilinear map by the universal property, which also makes it unique, and it sends a basis to a basis by @thm:tp-basis. For the first, $(v, w) \mapsto w \otimes v$ is bilinear, and the map sends $e_i \otimes f_j$ to $f_j \otimes e_i$. @ex:tp-f-tensor-v did the third. The second needs one more step, because $(U \otimes V) \otimes W$ is built from the space $U \otimes V$; @exr:tp-associative does it, and @exr:tp-distributive does the fourth.
:::

::: lean thm:tp-isomorphisms
:::

The isomorphisms hold for spaces of any dimension, with the same proofs and inverse maps in place of bases [@roman2008, Chapter 14]. Because of the second one we write $U \otimes V \otimes W$ and $u \otimes v \otimes w$ without brackets.

When $W = V$ the first isomorphism is a map $V \otimes V \to V \otimes V$ that is not the identity: in coefficient matrices it is the transpose. Chapter 12 studies the tensors that it fixes and the tensors that it negates.

## Three factors

A tensor in $U \otimes V \otimes W$, with bases of sizes $m$, $n$ and $p$, is a table $t_{ijk}$ of $mnp$ numbers, a box of numbers in place of a rectangle. Its rank is defined in the same way, as the least number of pure tensors $u \otimes v \otimes w$ with sum $t$. There is no elimination for boxes, and the rank of a three-way table behaves in ways that the rank of a matrix does not.

First, it is hard to compute. Deciding if the rank of a box of rational numbers is at most $r$ is NP-hard [@hastad1990]. Second, the rank can depend on the field: @exr:tp-rank-r-vs-c gives a real $2 \times 2 \times 2$ table of rank 3 over $\mathbb{R}$ and rank 2 over $\mathbb{C}$. Third, a limit of tensors of rank 2 can have rank 3. Take
$$ t = e_1 \otimes e_1 \otimes e_2 + e_1 \otimes e_2 \otimes e_1 + e_2 \otimes e_1 \otimes e_1 \in F^2 \otimes F^2 \otimes F^2. $$ {#eq:tp-w-tensor}
Over $\mathbb{R}$ and over $\mathbb{C}$ this tensor has rank 3 [@landsberg2012, Chapter 3]. Expand the cube of $e_1 + \varepsilon e_2$ by trilinearity:
$$ (e_1 + \varepsilon e_2)^{\otimes 3} = e_1^{\otimes 3} + \varepsilon\, t + \varepsilon^2 (e_1 \otimes e_2 \otimes e_2 + e_2 \otimes e_1 \otimes e_2 + e_2 \otimes e_2 \otimes e_1) + \varepsilon^3 e_2^{\otimes 3}, $$
where $x^{\otimes 3} = x \otimes x \otimes x$. So the tensor $\frac{1}{\varepsilon}\bigl((e_1 + \varepsilon e_2)^{\otimes 3} - e_1^{\otimes 3}\bigr)$ has rank at most 2, and it tends to $t$ as $\varepsilon \to 0$. For matrices this cannot happen: the matrices of rank at most $r$ are the zeros of the minors of size $r + 1$, and a limit of zeros of polynomials is a zero. @sec:tp-rank shows why the rank of three-way tables matters for computing.

::: check chk:tp-bases
1. What is the dimension of $F^2 \otimes F^3 \otimes F^4$? Of $F^{2 \times 2} \otimes F^3$?
2. Find the rank of the tensor $e_1 \otimes f_1 + e_1 \otimes f_2 + e_2 \otimes f_1 + e_2 \otimes f_2$ in $F^2 \otimes F^2$, and write it with that many pure tensors.
3. Under @eq:tp-matrices, which matrix belongs to $e_1 \otimes (e_1 + e_2) - e_2 \otimes e_2$ in $F^2 \otimes F^2$?
:::
