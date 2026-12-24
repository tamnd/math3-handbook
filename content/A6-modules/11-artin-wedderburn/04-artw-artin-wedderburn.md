---
title: The Artin-Wedderburn theorem
---

## Semisimple rings are products of matrix rings

A semisimple ring has finitely many simple modules (@cor:ssm-ring-finite). Each of them gives one matrix ring, and the ring is the product.

::: theorem thm:artw-artin-wedderburn (Artin-Wedderburn theorem)
Let $R$ be a semisimple ring. Then
$$ R \cong M_{n_1}(D_1) \times \dots \times M_{n_r}(D_r) $$ {#eq:artw-product}
for division rings $D_1, \dots, D_r$ and integers $n_i \geq 1$. Here $r$ is the number of simple left $R$-modules up to isomorphism, and the pairs $(n_i, D_i)$ are unique up to order and isomorphism of the $D_i$. Conversely, each such product is a semisimple ring.
:::

::: lean thm:artw-artin-wedderburn
:::

This is the **Artin-Wedderburn theorem**. In the picture of @fig:artw-blocks, an element of $R$ is a block diagonal matrix, and the $i$-th block has entries in $D_i$.

::: figure fig:artw-blocks {fig=a6-artw-blocks width=0.75}
The ring $M_2(D_1) \times D_2 \times M_3(D_3)$ as block diagonal $6 \times 6$ matrices. The cells outside the blocks are $0$. The identity of block $i$ is the central idempotent $e_i$, and $e_1 + e_2 + e_3 = 1$.
:::

::: proof
Let $S_1, \dots, S_r$ be the simple left $R$-modules up to isomorphism. By @cor:ssm-ring-finite, ${}_R R$ is a finite direct sum of simple left ideals, and each $S_i$ occurs. Group the summands by type: ${}_R R \cong S_1^{n_1} \oplus \dots \oplus S_r^{n_r}$ with all $n_i \geq 1$. Let $E_i = \operatorname{End}_R(S_i)$, a division ring by @thm:ssm-schur. By @thm:lmod-end-of-r and @thm:ssm-end-isotypic,
$$ R^{\mathrm{op}} \cong \operatorname{End}_R({}_R R) \cong M_{n_1}(E_1) \times \dots \times M_{n_r}(E_r) . $$
Take opposites, and use the transpose in each factor as in the proof of @thm:artw-wedderburn. This gives @eq:artw-product with $D_i = E_i^{\mathrm{op}}$. The converse is @prop:ssm-matrix-ring.

Uniqueness. Let $R = R_1 \times \dots \times R_s$ with $R_j = M_{m_j}(D'_j)$, and let $e_j$ be the identity of $R_j$. The $e_j$ are central idempotents with $e_1 + \dots + e_s = 1$. Let $S$ be a simple $R$-module. Then $S = e_1 S \oplus \dots \oplus e_s S$, and each $e_j S$ is a submodule, since $e_j$ is central. So exactly one $e_j S$ is nonzero, and $R$ acts on $S$ through $R_j$. By @thm:artw-matrix-simple, $S \cong D_j'^{m_j}$ with $R_j$ acting on columns. Modules for different $j$ are not isomorphic, since $e_j$ acts on them as $1$ and as $0$. So $s = r$, and after a change of order $S_j \cong D_j'^{m_j}$. Then $\operatorname{End}_R(S_j) \cong D_j'^{\mathrm{op}}$, so $D'_j \cong D_j$. The factor $R_j$ is the sum of its $m_j$ columns, each isomorphic to $S_j$, and the other factors contain no copy of $S_j$. So $m_j$ is the multiplicity $n_j$ of $S_j$ in ${}_R R$, which is unique by @prop:ssm-multiplicity.
:::

The proof shows how to read the product. The number $r$ of factors is the number of simple modules. The size $n_i$ is the number of copies of $S_i$ in ${}_R R$, and $D_i$ is the opposite of $\operatorname{End}_R(S_i)$. In the other direction, the simple modules of $M_{n_1}(D_1) \times \dots \times M_{n_r}(D_r)$ are the column spaces $D_i^{n_i}$, with the factor $i$ acting and the other factors acting as $0$.

For example, $\mathbb{Q} \times M_2(\mathbb{Q})$ has two simple modules, $\mathbb{Q}$ and $\mathbb{Q}^2$. The ring $\mathbb{Q}(i) \times \mathbb{Q}(i)$ has two simple modules too. They are both $\mathbb{Q}(i)$ as abelian groups, and they are not isomorphic as modules, since $(1, 0)$ acts as $1$ on one and as $0$ on the other.

Finite rings show how much the theorem fixes. Let $R$ be a finite semisimple ring. Each $D_i$ is a finite division ring, so it is a field $\mathbb{F}_{q_i}$ by Wedderburn's theorem of 1905 (@exr:rng-wedderburn). Then $R \cong \prod M_{n_i}(\mathbb{F}_{q_i})$ and $|R| = \prod q_i^{n_i^2}$. For $|R| = 16$ write $q_i = 2^{f_i}$, so that $\sum f_i n_i^2 = 4$. A factor with $n_i = 2$ needs $f_i = 1$ and uses up the sum. So there are exactly six semisimple rings with $16$ elements:
$$ M_2(\mathbb{F}_2) , \quad \mathbb{F}_{16} , \quad \mathbb{F}_8 \times \mathbb{F}_2 , \quad \mathbb{F}_4 \times \mathbb{F}_4 , \quad \mathbb{F}_4 \times \mathbb{F}_2^2 , \quad \mathbb{F}_2^4 . $$
Only the first is not commutative. Rings such as $\mathbb{Z}/16$ or $\mathbb{F}_2[C_4]$ also have $16$ elements, and they are not on the list. They are commutative and have nonzero nilpotent elements ($4$ and $1 + x$), while each commutative ring on the list is a product of fields.

A semisimple ring is left Artinian and right Artinian, since each factor $M_{n_i}(D_i)$ is. A simple ring is semisimple exactly when it is left Artinian: one direction is @lem:artw-minimal-semisimple, and the other is the first sentence of this paragraph. Then $r = 1$ and @thm:artw-artin-wedderburn is @thm:artw-wedderburn.

## Semisimple algebras

Let $k$ be a field. A $k$-algebra $R$ of finite dimension over $k$ that is a semisimple ring is a **semisimple algebra**. In @thm:artw-artin-wedderburn the ring $E_i = \operatorname{End}_R(S_i)$ contains $k$ through the action of $k \subseteq R$. Also $E_i \subseteq \operatorname{End}_k(S_i)$, and $S_i$ has finite dimension over $k$, so each $D_i$ is a division algebra over $k$ of finite dimension. The isomorphism @eq:artw-product is $k$-linear, and counting dimensions gives
$$ \dim_k R = \sum_{i=1}^{r} n_i^2 \dim_k D_i . $$ {#eq:artw-dimension}

::: corollary cor:artw-closed (Semisimple algebras over an algebraically closed field)
Let $k$ be algebraically closed, and let $R$ be a semisimple $k$-algebra. Then $R \cong M_{n_1}(k) \times \dots \times M_{n_r}(k)$, and $\dim_k R = n_1^2 + \dots + n_r^2$.
:::

::: proof
Let $D$ be a division algebra of finite dimension over $k$, with $k$ in the center of $D$. For $d \in D$, the ring $k[d]$ is commutative, it has no zero divisors, and it has finite dimension over $k$. So it is a field of finite degree over $k$, and it equals $k$. Thus $d \in k$ and $D = k$. Apply this to each $D_i$ and use @eq:artw-dimension.
:::

::: lean cor:artw-closed
:::

Over $\mathbb{R}$ there is more room. The division algebras of finite dimension over $\mathbb{R}$ are $\mathbb{R}$, $\mathbb{C}$ and $\mathbb{H}$, by a theorem of Frobenius [@frobenius1878]. So a semisimple $\mathbb{R}$-algebra is a product of rings $M_n(\mathbb{R})$, $M_n(\mathbb{C})$ and $M_n(\mathbb{H})$. @sec:artw-group-algebras shows that all three kinds occur in group algebras.

::: check chk:artw-artin-wedderburn
1. List the simple modules of $\mathbb{C} \times M_3(\mathbb{C}) \times M_3(\mathbb{C})$, with their dimensions over $\mathbb{C}$.
2. A semisimple $\mathbb{C}$-algebra has dimension $5$. What can it be?
3. Which semisimple rings have exactly one simple module up to isomorphism?
:::
