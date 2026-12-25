---
title: Right modules and bimodules
---

The matrices $M_n(k)$ act on columns from the left. They act on rows from the right (@fig:lmod-rows-columns): a row $u$ times a matrix $A$ is the row $uA$, and $u(AB) = (uA)B$. This section names the second kind of module and the objects that carry both.

::: figure fig:lmod-rows-columns {fig=a6-lmod-rows-columns width=0.9}
One matrix $A$, two actions. Left: $A$ acts on a column $v$ from the left, and the entries of $Av$ are the rows of $A$ times $v$. Right: $A$ acts on a row $u$ from the right, and the entries of $uA$ are $u$ times the columns of $A$. Doing $A$ and then $B$ gives $BAv$ on columns and $uAB$ on rows.
:::

## Right modules and the opposite ring

::: definition def:lmod-right-module (Right module)
Let $R$ be a ring. A **right module** over $R$ is an abelian group $M$ with a product $M \times R \to M$, written $(m, r) \mapsto mr$, such that $(m + n)r = mr + nr$, $m(r + s) = mr + ms$, $m(rs) = (mr)s$ and $m1 = m$ for all $r, s \in R$ and $m, n \in M$. We write $M_R$ for a right $R$-module.
:::

::: lean def:lmod-right-module
:::

The rows $k^n$ form a right $M_n(k)$-module, and the ring $R$ is a right module over itself by right multiplication; its submodules are its right ideals. In the matrix ring the right ideals are made of rows in the way the left ideals of @sec:lmod-left are made of columns. The set of matrices that are zero outside row $i$ is a right ideal of $M_n(k)$, and a copy of the rows $k^n$.

A right module is a left module over another ring. The only problem is the order of the product, and we fix it by reversing the product of $R$.

::: definition def:lmod-opposite-ring (Opposite ring)
The **opposite ring** $R^{\mathrm{op}}$ of a ring $R$ is the abelian group $R$ with the product $r * s = sr$.
:::

::: lean def:lmod-opposite-ring
:::

The product $*$ is associative, it distributes over the sum, and $1$ is its identity, so $R^{\mathrm{op}}$ is a ring. If $R$ is commutative, then $R^{\mathrm{op}} = R$.

::: proposition prop:lmod-right-is-left (Right modules are left modules over the opposite ring)
Let $M$ be a right $R$-module. Then $M$ is a left $R^{\mathrm{op}}$-module with $r \cdot m = mr$, and every left $R^{\mathrm{op}}$-module arises in this way.
:::

::: proof
Only axiom 3 needs a check: $(r * s) \cdot m = m(sr) = (ms)r = r \cdot (s \cdot m)$. The other axioms are the same in both forms. The converse reverses the steps.
:::

::: lean prop:lmod-right-is-left
:::

So every theorem about left modules has a twin for right modules, and we prove only one of the two. For some rings the opposite is nothing new.

::: example ex:lmod-opposites (Opposite rings)
1. For a group algebra, $g \mapsto g^{-1}$ extends to an isomorphism $k[G] \to k[G]^{\mathrm{op}}$, since $(gh)^{-1} = h^{-1}g^{-1}$.
2. For the upper triangular matrices $T_2(k)$, the map $A \mapsto JA^{\mathsf{T}}J$ with $J = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ is an isomorphism $T_2(k) \to T_2(k)^{\mathrm{op}}$. It reflects a matrix in its anti-diagonal (@fig:lmod-opposite).
3. For $M_n(k)$, the transpose is an isomorphism $M_n(k) \to M_n(k)^{\mathrm{op}}$ (@exr:lmod-transpose-op). Under it, a row $u$ with the right action $uA$ becomes the column $u^{\mathsf{T}}$ with the left action $A^{\mathsf{T}}u^{\mathsf{T}}$ (@fig:lmod-rows-columns).
:::

::: figure fig:lmod-opposite {fig=a6-lmod-opposite width=0.9}
The ring $T_2(k)$ and its opposite ring. Left: the product of $T_2(k)$ on its basis $e_{11}$, $e_{12}$, $e_{22}$, as a table with the row factor first. Right: the table of $T_2(k)^{\mathrm{op}}$, the transpose of the first table. Reflecting each matrix in the anti-diagonal swaps $e_{11}$ and $e_{22}$ and fixes $e_{12}$, and it carries the first table to the second.
:::

Conjugation $q \mapsto \bar q$ does the same for the quaternions (@exr:lmod-quaternion-op). Some rings are not isomorphic to their opposite ring, and for such a ring the left modules and the right modules can behave in different ways.

## Bimodules

Often a group carries a left action of one ring and a right action of another, and the two do not disturb each other.

::: definition def:lmod-bimodule (Bimodule)
Let $R$ and $S$ be rings. A **bimodule** over $R$ and $S$, or an $(R, S)$-bimodule, is an abelian group $M$ that is a left $R$-module and a right $S$-module, with $(rm)s = r(ms)$ for all $r \in R$, $m \in M$ and $s \in S$. We write ${}_R M_S$.
:::

::: lean def:lmod-bimodule
:::

::: example ex:lmod-bimodules (Bimodules)
1. Every ring $R$ is an $(R, R)$-bimodule, by multiplication on both sides. The associative law is the condition $(rm)s = r(ms)$. Its sub-bimodules are its two-sided [[ideal|ideals]].
2. The $m \times n$ matrices over $k$ form an $(M_m(k), M_n(k))$-bimodule, with $A X B$ the matrix products.
3. If $R \subseteq S$ is a subring, then $S$ is an $(S, R)$-bimodule and an $(R, S)$-bimodule. For example $\mathbb{H}$ is an $(\mathbb{H}, \mathbb{C})$-bimodule, with $\mathbb{C} = \mathbb{R} + \mathbb{R}i$ acting on the right. The subring $\mathbb{C}$ is not an $(\mathbb{H}, \mathbb{C})$-bimodule, since $j \cdot 1 = j$ is not in $\mathbb{C}$.
:::

The last example shows a use of bimodules. The left $\mathbb{H}$-module $\mathbb{H}$ is a vector space over $\mathbb{C}$ through the right action, with the basis $1$ and $j$, since every quaternion is $z + ju$ with $z, u \in \mathbb{C}$. The quaternion $z + wj$ of @sec:lmod-left is $z + j\bar w$, because $jz = \bar z j$ gives $wj = j\bar w$. Left multiplication by a quaternion is $\mathbb{C}$-linear for the right action, by the condition $(rm)s = r(ms)$, so it has a $2 \times 2$ complex matrix. This gives the quaternions as $2 \times 2$ complex matrices, much like those of @sec:lmod-left (@exr:lmod-hamilton), and Chapter 13 returns to them.

The center of a ring, $Z(R) = \{z : zr = rz \text{ for all } r \in R\}$ (A4, @def:rng-center), is a commutative subring. Every left $R$-module is a module over $Z(R)$, and since central elements commute with all of $R$, the map $m \mapsto zm$ is a homomorphism of left $R$-modules for each $z \in Z(R)$. For $M_n(k)$ the center is the scalar matrices, and for $\mathbb{H}$ it is $\mathbb{R}$.

::: check chk:lmod-right
1. Show that the set of $2 \times 2$ matrices with second row $0$ is a right ideal of $M_2(k)$ and not a left ideal.
2. Write the product $i * j$ in $\mathbb{H}^{\mathrm{op}}$.
3. Over which matrix ring are the $2 \times 3$ matrices a left module by matrix multiplication, and over which a right module?
:::
