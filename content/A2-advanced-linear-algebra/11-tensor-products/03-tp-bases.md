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

The same proof works for spaces of infinite dimension with bases $(e_i)_{i \in I}$ and $(f_j)_{j \in J}$: the $e_i \otimes f_j$ form a basis of $V \otimes W$. In particular $F[x] \otimes F[y]$ has the basis $x^a \otimes y^b$, and it is isomorphic to the space $F[x, y]$ of polynomials in two variables by $p \otimes q \mapsto p(x)q(y)$.

## Tensors as matrices

By @thm:tp-basis a tensor $t \in V \otimes W$ has exactly one expression $t = \sum_{i, j} t_{ij}\, e_i \otimes f_j$. We call the $m \times n$ matrix $[t_{ij}]$ the coefficient matrix of $t$ in the two bases. The map $t \mapsto [t_{ij}]$ is an isomorphism from $V \otimes W$ to $F^{m \times n}$, and by @eq:tp-pure-coordinates it sends a pure tensor $v \otimes w$ to the matrix $[v_i w_j]$, the outer product of the coordinate vectors.

For $V = F^m$ and $W = F^n$ with their standard bases this gives
$$ F^m \otimes F^n \cong F^{m \times n}, \qquad v \otimes w \mapsto v w^{\mathsf T}. $$ {#eq:tp-matrices}
So the outer product of @sec:tp-problem is a tensor product, as we hoped. For $v = (1, 2, -1)$ and $w = (2, 0, 3)$ the tensor $v \otimes w$ has the coefficient matrix of @fig:tp-opening:
$$ v w^{\mathsf T} = \begin{bmatrix} 2 & 0 & 3 \\ 4 & 0 & 6 \\ -2 & 0 & -3 \end{bmatrix}. $$

The tensor depends only on $v$ and $w$; the matrix depends also on the bases. If you change the basis of $V$ with an invertible matrix $P$ and the basis of $W$ with $Q$, so that the new coordinates are $P^{-1}v$ and $Q^{-1}w$, then the coefficient matrix of $v \otimes w$ becomes $P^{-1} v w^{\mathsf T} Q^{-\mathsf T}$. By linearity the coefficient matrix $C$ of every tensor becomes $P^{-1} C Q^{-\mathsf T}$. Multiplying by invertible matrices on the two sides does not change the rank, and this leads to a definition of rank for tensors that needs no basis.

::: definition def:tp-tensor-rank (Rank of a tensor)
The **tensor rank** of $t \in V \otimes W$ is the least number $r$ such that $t$ is a sum of $r$ pure tensors. The zero tensor has rank 0.
:::

The nonzero pure tensors are the tensors of rank 1. For a tensor in two factors the rank is a familiar number.

::: proposition prop:tp-rank-matrix (Tensor rank is matrix rank)
The tensor rank of $t \in V \otimes W$ is the rank of its coefficient matrix in any pair of bases.
:::

::: proof
Let $C$ be the coefficient matrix of $t$. If $t = \sum_{k=1}^{r} v_k \otimes w_k$, then $C = \sum_k a_k b_k^{\mathsf T}$, where $a_k$ and $b_k$ are the coordinate vectors of $v_k$ and $w_k$. Each column of $C$ is then a combination of $a_1, \dots, a_r$, so the column space of $C$ has dimension at most $r$ and $\operatorname{rank} C \le r$. Hence $\operatorname{rank} C$ is at most the tensor rank.

Conversely, let $\operatorname{rank} C = r$ and let $a_1, \dots, a_r$ be a basis of the column space of $C$. Column $j$ of $C$ is $\sum_k b_{jk} a_k$ for some numbers $b_{jk}$, which means $C = \sum_{k=1}^{r} a_k b_k^{\mathsf T}$ with $b_k = (b_{1k}, \dots, b_{nk})$. Let $v_k \in V$ and $w_k \in W$ have the coordinates $a_k$ and $b_k$. Then $t$ and $\sum_k v_k \otimes w_k$ have the same coefficient matrix, so they are equal, and the tensor rank is at most $r$.
:::

In particular, a nonzero tensor is pure exactly when its coefficient matrix has rank 1, which is when all its $2 \times 2$ minors $t_{ij} t_{kl} - t_{il} t_{kj}$ vanish. The tensor $e_1 \otimes e_1 + e_2 \otimes e_2$ of @pit:tp-not-pure has the coefficient matrix $I$ of rank 2, so it is not pure. @fig:tp-pure-vs-sum shows three tables: a pure tensor, a sum of two pure tensors that has rank 2, and a sum of two pure tensors that is pure again.

::: figure fig:tp-pure-vs-sum {fig=a2-tp-pure-vs-sum width=1}
Three tensors in $F^3 \otimes F^4$ as tables of coefficients. (a) A pure tensor $v \otimes w$ with $v = (1, 2, 3)$ and $w = (1, 0, -1, 2)$: every row is a multiple of $w$. (b) The sum $e_1 \otimes f_1 + e_2 \otimes f_2$ has rank 2, so it is not pure. (c) The sum $e_1 \otimes f_1 + e_1 \otimes f_2$ is the pure tensor $e_1 \otimes (f_1 + f_2)$.
:::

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
We show the first two; @ex:tp-f-tensor-v did the third, and the fourth is @exr:tp-distributive. The map $(v, w) \mapsto w \otimes v$ is bilinear, so there is a linear map $\sigma : V \otimes W \to W \otimes V$ with $\sigma(v \otimes w) = w \otimes v$, and it is unique. It sends the basis $e_i \otimes f_j$ of @thm:tp-basis to the basis $f_j \otimes e_i$, so it is an isomorphism.

For the second, fix $w \in W$. The map $(u, v) \mapsto u \otimes (v \otimes w)$ is bilinear, so it gives a linear map $L_w : U \otimes V \to U \otimes (V \otimes W)$ with $L_w(u \otimes v) = u \otimes (v \otimes w)$. The map $(x, w) \mapsto L_w(x)$ on $(U \otimes V) \times W$ is linear in $x$, and it is linear in $w$ because $L_{w + w'}$ and $L_w + L_{w'}$ agree on pure tensors $u \otimes v$, which span. So it is bilinear and gives a linear map $\alpha$ on $(U \otimes V) \otimes W$ with $\alpha((u \otimes v) \otimes w) = u \otimes (v \otimes w)$. Uniqueness holds because the tensors $(u \otimes v) \otimes w$ span. With bases $e_i$, $f_j$, $g_k$, the map $\alpha$ sends the basis $(e_i \otimes f_j) \otimes g_k$ of the left side to the basis $e_i \otimes (f_j \otimes g_k)$ of the right side, so it is an isomorphism.
:::

The isomorphisms hold for spaces of any dimension, with the same proofs and inverse maps in place of bases [@roman2008, Chapter 14]. Because of the second one we write $U \otimes V \otimes W$ and $u \otimes v \otimes w$ without brackets.

The first isomorphism is a map between two different spaces. When $W = V$ it becomes a map $V \otimes V \to V \otimes V$, and it is not the identity: it sends $e_1 \otimes e_2$ to $e_2 \otimes e_1$, a different tensor. In coefficient matrices it is the transpose. The tensors that it fixes are the symmetric tensors, and Chapter 12 studies them and the tensors that it negates.

## Three factors

A tensor in $U \otimes V \otimes W$, with bases of sizes $m$, $n$ and $p$, is a table $t_{ijk}$ of $mnp$ numbers, a box of numbers in place of a rectangle. Its rank is defined in the same way, as the least number of pure tensors $u \otimes v \otimes w$ with sum $t$. There is no elimination for boxes, and the rank of a three-way table behaves in ways that the rank of a matrix does not.

First, it is hard to compute. Deciding if the rank of a given box of rational numbers is at most $r$ is an NP-hard problem [@hastad1990], while the rank of a matrix comes from elimination in about $n^3$ steps. Second, the rank can depend on the field: @exr:tp-rank-r-vs-c gives a real $2 \times 2 \times 2$ table of rank 3 over $\mathbb{R}$ and rank 2 over $\mathbb{C}$. Third, a limit of tensors of rank 2 can have rank 3. Take
$$ t = e_1 \otimes e_1 \otimes e_2 + e_1 \otimes e_2 \otimes e_1 + e_2 \otimes e_1 \otimes e_1 \in F^2 \otimes F^2 \otimes F^2. $$ {#eq:tp-w-tensor}
Over $\mathbb{R}$ and over $\mathbb{C}$ this tensor has rank 3 [@landsberg2012, Chapter 3]. Expand the cube of $e_1 + \varepsilon e_2$ by trilinearity:
$$ (e_1 + \varepsilon e_2)^{\otimes 3} = e_1^{\otimes 3} + \varepsilon\, t + \varepsilon^2 (e_1 \otimes e_2 \otimes e_2 + e_2 \otimes e_1 \otimes e_2 + e_2 \otimes e_2 \otimes e_1) + \varepsilon^3 e_2^{\otimes 3}, $$
where $x^{\otimes 3} = x \otimes x \otimes x$. So the tensor $\frac{1}{\varepsilon}\bigl((e_1 + \varepsilon e_2)^{\otimes 3} - e_1^{\otimes 3}\bigr)$ has rank at most 2, and it tends to $t$ as $\varepsilon \to 0$. For matrices this cannot happen: the matrices of rank at most $r$ are the zeros of the minors of size $r + 1$, and a limit of zeros of polynomials is a zero. @sec:tp-rank shows why the rank of three-way tables matters for computing.

::: check chk:tp-bases
1. What is the dimension of $F^2 \otimes F^3 \otimes F^4$? Of $F^{2 \times 2} \otimes F^3$?
2. Find the rank of the tensor $e_1 \otimes f_1 + e_1 \otimes f_2 + e_2 \otimes f_1 + e_2 \otimes f_2$ in $F^2 \otimes F^2$, and write it with that many pure tensors.
3. Under @eq:tp-matrices, which matrix belongs to $e_1 \otimes (e_1 + e_2) - e_2 \otimes e_2$ in $F^2 \otimes F^2$?
:::
