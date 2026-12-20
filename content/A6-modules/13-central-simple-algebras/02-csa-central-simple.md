---
title: Central simple algebras
---

The quaternion algebras share two properties with the matrix rings $M_n(k)$. They are simple, and their center (@def:rng-center) is the field $k$. This section studies the algebras with these two properties.

## The definition

::: definition def:csa-central-simple (Central simple algebra)
An algebra $A$ over $k$ is a **central simple algebra** over $k$ when $A$ has finite dimension over $k$, $A$ is a simple ring (@def:artw-simple-ring), and the center of $A$ is $k = k \cdot 1$. A **division algebra** over $k$ is an algebra of finite dimension over $k$ that is a division ring. It is central when its center is $k$.
:::

The matrix ring $M_n(k)$ is simple by @thm:artw-matrix-simple, and its center is $k$ by @exr:artw-center-mnd. So $M_n(k)$ is central simple over $k$. Each quaternion algebra $(a, b)_k$ is central simple by @prop:csa-quaternion-simple. The field $\mathbb{C}$ is a simple $\mathbb{R}$-algebra, but its center is $\mathbb{C}$, so it is not central simple over $\mathbb{R}$. It is central simple over $\mathbb{C}$. The algebra $k \times k$ has center $k \times k$, and it is not simple.

Let $A$ be central simple over $k$. Its left ideals are subspaces of $A$, so $A$ is left Artinian, and @thm:artw-wedderburn gives $A \cong M_n(D)$ for a division ring $D$. The center of $M_n(D)$ is the center of $D$, by @exr:artw-center-mnd. So $D$ is a central division algebra over $k$, and
$$ \dim_k A = n^2 \dim_k D . $$ {#eq:csa-dim-mnd}
Conversely, for each central division algebra $D$, the ring $M_n(D)$ is central simple over $k$. The integer $n$ and the class of $D$ up to isomorphism are unique, by @thm:artw-wedderburn. We call $D$ the division algebra of $A$. By @thm:artw-matrix-simple and @thm:ssm-ring-modules, each left $A$-module is a direct sum of copies of the column module $D^n$. So two left $A$-modules of finite dimension over $k$ are isomorphic exactly when they have the same dimension.

## Tensor products

The tensor product of two algebras is an algebra by @thm:tnsm-algebra. In this chapter $\otimes$ means $\otimes_k$. Part 3 of @thm:tnsm-algebra builds maps out of $A \otimes B$ for commutative algebras. The proof works whenever the two images commute.

::: lemma lem:csa-commuting (Commuting images)
Let $A$, $B$ and $C$ be algebras, and let $f : A \to C$ and $g : B \to C$ be homomorphisms of algebras with $f(a)g(b) = g(b)f(a)$ for all $a \in A$ and $b \in B$. There is exactly one homomorphism of algebras $h : A \otimes B \to C$ with $h(a \otimes b) = f(a)g(b)$.
:::

::: proof
The map $(a, b) \mapsto f(a)g(b)$ is bilinear, so @thm:tnsm-universal gives a linear map $h$. Then $h(1 \otimes 1) = 1$, and
$$ h(a \otimes b)\, h(a' \otimes b') = f(a)g(b)f(a')g(b') = f(a)f(a')g(b)g(b') = h(aa' \otimes bb') . $$
Both sides of $h(xy) = h(x)h(y)$ are bilinear in $x$ and $y$, and the pure tensors span $A \otimes B$. So $h$ is a homomorphism. It is unique, since its values on the pure tensors are fixed.
:::

The next theorem is the main tool of this chapter. In it $B$ can have infinite dimension, for example a field $K \supseteq k$.

::: theorem thm:csa-tensor (Tensor products with a central simple algebra)
Let $A$ be central simple over $k$, and let $B$ be an algebra over $k$.

1. Each two-sided ideal $J$ of $A \otimes B$ is $A \otimes I$, where $I = \{ b \in B : 1 \otimes b \in J \}$ is a two-sided ideal of $B$.
2. The center of $A \otimes B$ is $1 \otimes Z(B)$, where $Z(B)$ is the center of $B$.

So $A \otimes B$ is simple when $B$ is simple, and it is central simple when $B$ is central simple.
:::

::: proof
We use one fact from @thm:tnsm-free. If $b_1, \dots, b_r \in B$ are linearly independent and $\sum_t a_t \otimes b_t = 0$, then all $a_t = 0$.

**Part 1.** The set $I$ is a two-sided ideal, since $1 \otimes bb'c = (1 \otimes b)(1 \otimes b')(1 \otimes c)$. Since $a \otimes b = (a \otimes 1)(1 \otimes b)$, we have $A \otimes I \subseteq J$. Choose a subspace $W$ with $B = I \oplus W$. Then $A \otimes B = (A \otimes I) \oplus (A \otimes W)$ by @prop:tnsm-direct-sums. Suppose $J \neq A \otimes I$. An element of $J$ outside $A \otimes I$, minus its part in $A \otimes I$, gives $0 \neq x \in J \cap (A \otimes W)$.

Take such an $x = \sum_{t=1}^r a_t \otimes w_t$ with $w_t \in W$ and $r$ as small as possible. Then the $w_t$ are linearly independent, and $a_1 \neq 0$. Since $A$ is simple, the ideal $A a_1 A$ is $A$, so $1 = \sum_s c_s a_1 d_s$ for some $c_s, d_s \in A$. Put $x' = \sum_s (c_s \otimes 1)\, x\, (d_s \otimes 1) = \sum_t a'_t \otimes w_t$. Then $x' \in J \cap (A \otimes W)$, and $a'_1 = 1$, so $x' \neq 0$.

For $c \in A$, the element $(c \otimes 1)x' - x'(c \otimes 1) = \sum_{t \geq 2} (ca'_t - a'_t c) \otimes w_t$ lies in $J \cap (A \otimes W)$ and has fewer than $r$ terms. So it is $0$, and each $a'_t$ commutes with each $c$. Since the center of $A$ is $k$, each $a'_t = \lambda_t \in k$. Then $x' = 1 \otimes w$ with $w = \sum_t \lambda_t w_t \neq 0$. So $w \in I \cap W = 0$, a contradiction.

**Part 2.** Let $z$ be central, and write $z = \sum_t a_t \otimes b_t$ with the $b_t$ linearly independent. For $c \in A$, $0 = (c \otimes 1)z - z(c \otimes 1) = \sum_t (ca_t - a_tc) \otimes b_t$, so each $a_t \in k$ as in part 1. So $z = 1 \otimes b$ for some $b \in B$. For $b' \in B$, $1 \otimes (bb' - b'b) = 0$, so $bb' = b'b$ and $b \in Z(B)$. Conversely $1 \otimes Z(B)$ is central.

If $B$ is simple, its only ideals are $0$ and $B$, so the only ideals of $A \otimes B$ are $0$ and $A \otimes B$. If also $Z(B) = k$, then the center of $A \otimes B$ is $k$. The dimension of $A \otimes B$ is $\dim A \cdot \dim B$.
:::

The condition on the center of $A$ is needed in part 1. The $\mathbb{R}$-algebra $\mathbb{C}$ is simple, but $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{C} \cong \mathbb{C} \times \mathbb{C}$ by @prop:tnsm-cc, and this ring is not simple. The proof breaks at the step $a'_t \in k$, since the center of $\mathbb{C}$ is larger than $\mathbb{R}$.

Let $K \supseteq k$ be a field, and let $A_K = A \otimes K$. The field $K$ acts on the right factor, so $A_K$ is an algebra over $K$, and a basis of $A$ over $k$ is a basis of $A_K$ over $K$ (@thm:tnsm-free). By @thm:csa-tensor, $A_K$ is simple with center $1 \otimes K$. So $A_K$ is central simple over $K$, with $\dim_K A_K = \dim_k A$. For instance $(a, b)_k \otimes K \cong (a, b)_K$, since the basis $1, i, j, ij$ keeps its table.

## The opposite algebra

The opposite ring $A^{\mathrm{op}}$ (@def:lmod-opposite-ring) is an algebra over $k$ with the same scalars. Its two-sided ideals and its center are those of $A$, so $A^{\mathrm{op}}$ is central simple when $A$ is.

::: proposition prop:csa-opposite (A central simple algebra and its opposite)
Let $A$ be central simple over $k$ with $\dim_k A = N$. The map $A \otimes A^{\mathrm{op}} \to \operatorname{End}_k(A)$ with $a \otimes b \mapsto (x \mapsto axb)$ is an isomorphism of algebras. So $A \otimes A^{\mathrm{op}} \cong M_N(k)$.
:::

::: proof
Let $f(a)$ be the map $x \mapsto ax$, and $g(b)$ the map $x \mapsto xb$. Then $f$ is a homomorphism $A \to \operatorname{End}_k(A)$. The map $g$ is a homomorphism $A^{\mathrm{op}} \to \operatorname{End}_k(A)$, since $g(b)g(b')$ maps $x$ to $xb'b$, which is $g(b'b)$, and $b'b$ is the product of $b$ and $b'$ in $A^{\mathrm{op}}$. Also $f(a)g(b) = g(b)f(a)$, since $(ax)b = a(xb)$. So @lem:csa-commuting gives the map $h$. Its domain is simple by @thm:csa-tensor, and $\ker h$ is an ideal without $1$, so $h$ is injective. Both sides have dimension $N^2$.
:::

For $A = \mathbb{H}$ the conjugation $x \mapsto \bar x$ is an isomorphism $\mathbb{H} \to \mathbb{H}^{\mathrm{op}}$, since $\overline{xy} = \bar y \bar x$ (@prop:csa-quaternion-norm). So $\mathbb{H} \otimes_{\mathbb{R}} \mathbb{H} \cong \operatorname{End}_{\mathbb{R}}(\mathbb{H}) \cong M_4(\mathbb{R})$, with $p \otimes q \mapsto (x \mapsto px\bar q)$. @sec:csa-brauer writes out the matrices.

## The dimension is a square

::: proposition prop:csa-dimension-square (The dimension is a square)
Let $A$ be central simple over $k$. Then $\dim_k A = n^2$ for an integer $n \geq 1$. If $\bar k$ is an algebraic closure of $k$, then $A \otimes \bar k \cong M_n(\bar k)$.
:::

::: proof
An algebraic closure $\bar k$ exists by @thm:aclo-existence. The algebra $A_{\bar k}$ is central simple over $\bar k$, with $\dim_{\bar k} A_{\bar k} = \dim_k A$. It is $M_n(D)$ for a division ring $D$, and so semisimple by @thm:artw-matrix-simple. By @cor:artw-closed, $A_{\bar k} \cong M_{n_1}(\bar k) \times \dots \times M_{n_r}(\bar k)$. A product of $r \geq 2$ rings has the ideal $M_{n_1}(\bar k) \times 0 \times \dots \times 0$, so $r = 1$ and $\dim_k A = n_1^2$.
:::

The integer $n = \sqrt{\dim_k A}$ is the degree of $A$. A quaternion algebra has degree $2$. By @eq:csa-dim-mnd, a central division algebra $D$ also has a square dimension $d^2$, and $A = M_n(D)$ has degree $nd$.

::: check chk:csa-central-simple
1. Is the algebra of upper triangular $2 \times 2$ matrices central simple over $k$?
2. What is the dimension of $(a, b)_k \otimes (c, d)_k$, and is it central simple?
3. Why is $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{H}$ simple?
:::
