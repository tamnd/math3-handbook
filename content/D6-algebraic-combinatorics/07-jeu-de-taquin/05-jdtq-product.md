---
title: The product of tableaux
---

By @thm:jdtq-plactic-classes, the elements of the plactic monoid match the tableaux. So the product of the monoid gives a product of tableaux. This section computes it in three ways: by insertion, by slides and by reading words.

## Three ways to multiply

Let $\operatorname{Tab}$ be the set of all tableaux, with the empty tableau $\varnothing$. For $m \ge 1$, let $\operatorname{Tab}_m$ be the set of tableaux with entries at most $m$. For tableaux $T$ and $U$, the **product of tableaux** is the tableau

$$ T \cdot U = P\bigl( w(T)\, w(U) \bigr) . $$

For the skew form of the product, let $T$ have the shape $\lambda$ and let $U$ have the shape $\mu$, with $k = \ell(\mu)$ rows. Let $T \ast U$ be the skew tableau that has $U$ in the rows $1, \dots, k$, moved right by $\lambda_1$ columns, and $T$ in the rows $k + 1, \dots, k + \ell(\lambda)$. Its outer shape is $(\lambda_1 + \mu_1, \dots, \lambda_1 + \mu_k, \lambda_1, \lambda_2, \dots)$, and its inner shape is the rectangle with $k$ rows of length $\lambda_1$. So $U$ stands above and to the right of $T$, and no column meets both.

::: proposition prop:jdtq-product (The product of tableaux) {lean="none: Mathlib has no row insertion"}
Let $T$ and $U$ be tableaux, and let $w(U) = u_1 u_2 \cdots u_n$.

1. $T \cdot U = \bigl( \cdots \bigl( (T \leftarrow u_1) \leftarrow u_2 \bigr) \cdots \bigr) \leftarrow u_n$.
2. $T \ast U$ is a skew tableau with the reading word $w(T)\, w(U)$, and $T \cdot U = \operatorname{Rect}(T \ast U)$.
3. The product is associative, and $\varnothing$ is its unit. The map $T \mapsto [w(T)]$ is an isomorphism of monoids from $\operatorname{Tab}$ onto $\operatorname{Pl}$, and from $\operatorname{Tab}_m$ onto $\operatorname{Pl}_m$.
:::

::: proof
Part 1. By @def:rskc-pq, the tableau $P(w(T)\, w(U))$ comes from the empty tableau by inserting the letters of $w(T)$ and then the letters of $w(U)$. After the letters of $w(T)$ we have $P(w(T))$, which is $T$ by part 3 of @prop:rskc-knuth-word. Then we insert $u_1, \dots, u_n$.

Part 2. The outer shape is a partition, since $\lambda_1 + \mu_k \ge \lambda_1 \ge \lambda_2$. The inner shape is inside it. The rows of $T \ast U$ are the rows of $U$ and of $T$, so they weakly increase. Each column of $T \ast U$ meets only $U$ or only $T$, and in each case it strictly increases. So $T \ast U$ is a skew tableau. Its reading word first reads the rows of $T$ from the bottom to the top, which gives $w(T)$. Then it reads the rows of $U$, which gives $w(U)$. By @thm:jdtq-rectification, $\operatorname{Rect}(T \ast U) = P(w(T)\, w(U)) = T \cdot U$.

Part 3. By part 2 of @prop:rskc-knuth-word, $w(T \cdot U) \equiv w(T)\, w(U)$. So $[w(T \cdot U)] = [w(T)][w(U)]$. Let $\Phi(T) = [w(T)]$. Then $\Phi(T \cdot U) = \Phi(T) \Phi(U)$ and $\Phi(\varnothing) = [\varnothing]$. By part 3 of @thm:jdtq-plactic-classes, $\Phi$ is a bijection from $\operatorname{Tab}$ onto $\operatorname{Pl}$, and from $\operatorname{Tab}_m$ onto $\operatorname{Pl}_m$. A bijection that respects the products carries the laws of $\operatorname{Pl}$ back to $\operatorname{Tab}$. For example,

$$ \Phi\bigl( (T \cdot U) \cdot V \bigr) = \bigl( \Phi(T) \Phi(U) \bigr) \Phi(V) = \Phi(T) \bigl( \Phi(U) \Phi(V) \bigr) = \Phi\bigl( T \cdot (U \cdot V) \bigr) , $$

so $(T \cdot U) \cdot V = T \cdot (U \cdot V)$. In the same way $\varnothing \cdot T = T \cdot \varnothing = T$.
:::

Part 1 says that multiplying by $U$ on the right is the same as inserting the reading word of $U$. For a tableau $x$ with one cell, $T \cdot x = T \leftarrow x$. Multiplying by $x$ on the left is column insertion (@exr:jdtq-column-insertion). The product is not commutative: $1 \cdot 2 = 1\,2$, but $2 \cdot 1 = 1 \mid 2$.

## A product in three ways

Let $T = 1\,2\,2 \mid 3$ and $U = 1\,3 \mid 2$. Then $w(T) = 3\,1\,2\,2$ and $w(U) = 2\,1\,3$.

- By insertion: $T \leftarrow 2 = 1\,2\,2\,2 \mid 3$. Then $1$ bumps the first $2$, which bumps $3$, and we get $1\,1\,2\,2 \mid 2 \mid 3$. Last, $3$ goes to the end of the first row. So $T \cdot U = 1\,1\,2\,2\,3 \mid 2 \mid 3$.
- By slides: $T \ast U = \cdot\,\cdot\,\cdot\,1\,3 \mid \cdot\,\cdot\,\cdot\,2 \mid 1\,2\,2 \mid 3$, with the shape $(5, 4, 3, 1)/(3, 3)$. Its rectification takes six slides.
- By the word: $P(3\,1\,2\,2\,2\,1\,3) = 1\,1\,2\,2\,3 \mid 2 \mid 3$.

@fig:jdtq-product shows the three ways. The product has the shape $(5, 1, 1)$. The shape of $T \cdot U$ depends on the entries, and not only on the shapes of $T$ and $U$. For example, $1 \cdot 2$ and $2 \cdot 1$ have different shapes. @sec:jdtq-ring counts how often each shape occurs.

::: figure fig:jdtq-product {fig=d6-jdtq-product width=0.97}
The product of $T = 1\,2\,2 \mid 3$ and $U = 1\,3 \mid 2$. Top: the skew tableau $T \ast U$, with $U$ above and to the right of $T$, and its rectification. Bottom: the insertion of the letters $2, 1, 3$ of $w(U)$ into $T$, one after another. The cells that the insertion adds are shaded. Both rows end in $1\,1\,2\,2\,3 \mid 2 \mid 3$, which is $P(3\,1\,2\,2\,2\,1\,3)$.
:::

Our test program took all pairs of tableaux with at most $4$ cells and entries at most $3$. For each pair it computed the product by insertion, by the rectification of $T \ast U$ and by the word, and the three results agreed. It checked that the reading word of $T \ast U$ is $w(T)\, w(U)$, and that $\varnothing$ is a unit. It checked the associative law for all triples of such tableaux with at most $3$ cells.

::: check chk:jdtq-product
1. Compute $1\,2 \cdot 1$ and $1 \cdot 1\,2$.
2. Write down $T \ast U$ for $T = 1\,1 \mid 2$ and $U = 2 \mid 3$, and find $T \cdot U$ by its reading word.
3. Show that $T \cdot U = \varnothing$ only if $T = U = \varnothing$.
:::
