---
title: The rank-nullity theorem
---

A linear map can lose information, and it can miss part of its target. The kernel measures the loss, and the image measures what the map reaches. When the domain has finite dimension, the sizes of the two are tied together by one equation. It is the most used theorem about linear maps.

::: definition def:rank-of-map (Rank of a linear map)
Let $T \colon V \to W$ be linear, with $\operatorname{im} T$ of finite dimension. The **rank of a linear map** $T$ is the dimension of its image, $\operatorname{rank} T = \dim \operatorname{im} T$.
:::

::: lean def:rank-of-map
:::

::: definition def:nullity (Nullity)
Let $T \colon V \to W$ be linear, with $\ker T$ of finite dimension. The **nullity** of $T$ is the dimension of its kernel, $\dim \ker T$.
:::

::: lean def:nullity
:::

For the map of a matrix $A$, the image is the column space, and its dimension is the number of pivots by @alg:pivot-columns-basis. So the rank of the map is the rank of the matrix of @def:rank, and the notation $\operatorname{rank} A$ means the same thing in both senses. The kernel is the null space, and by @thm:rank-nullity of Chapter 2 its dimension is the number $n - r$ of special solutions.

## The theorem

In Chapter 2 we counted for a matrix: $r$ pivot columns and $n - r$ free columns, so $r + (n - r) = n$. The same count holds for each linear map, with a proof that uses bases in place of pivots.

::: theorem thm:rank-nullity-maps (Rank-nullity theorem)
Let $V$ be a vector space of finite dimension, and let $T \colon V \to W$ be linear. Then the image of $T$ has finite dimension, and
$$ \dim V = \dim \ker T + \dim \operatorname{im} T . $$ {#eq:rank-nullity-maps}
:::

::: proof
The kernel is a subspace of $V$, so it has a basis $\mathbf{k}_1, \dots, \mathbf{k}_q$ by @prop:subspace-dimension, with $q = \dim \ker T$. By @thm:basis-exists we can extend this independent list to a basis $\mathbf{k}_1, \dots, \mathbf{k}_q, \mathbf{v}_1, \dots, \mathbf{v}_r$ of $V$, so $\dim V = q + r$. We show that $T\mathbf{v}_1, \dots, T\mathbf{v}_r$ is a basis of $\operatorname{im} T$. Then $\dim \operatorname{im} T = r$, and the theorem follows.

They span the image. Each $\mathbf{v}$ in $V$ is $\sum a_i\mathbf{k}_i + \sum b_j\mathbf{v}_j$, so by @eq:linear-combination-map $T\mathbf{v} = \sum a_i\,T\mathbf{k}_i + \sum b_j\,T\mathbf{v}_j = \sum b_j\,T\mathbf{v}_j$, since $T\mathbf{k}_i = \mathbf{0}$.

They are independent. Suppose that $\sum b_j\,T\mathbf{v}_j = \mathbf{0}$. Then $T(\sum b_j\mathbf{v}_j) = \mathbf{0}$, so $\sum b_j\mathbf{v}_j$ lies in the kernel, and it is a combination $\sum a_i\mathbf{k}_i$. This gives $\sum a_i\mathbf{k}_i - \sum b_j\mathbf{v}_j = \mathbf{0}$. The list of the $\mathbf{k}_i$ and $\mathbf{v}_j$ is a basis, so all $a_i$ and all $b_j$ are 0.
:::

The proof shows more than the count. The vectors $\mathbf{v}_1, \dots, \mathbf{v}_r$ that complete a basis of the kernel are sent by $T$ to a basis of the image. So $T$ throws away the $q$ directions of the kernel and keeps the other $r$ directions without loss.

In words: the dimension of the domain is the nullity plus the rank. Each dimension of $V$ is either lost in the kernel or kept in the image. The target $W$ plays no part in the count, and it can even have infinite dimension.

::: example ex:rank-nullity (Counting dimensions)
1. The derivative $D \colon \mathcal{P}_3 \to \mathcal{P}_3$ has the constants as its kernel and $\mathcal{P}_2$ as its image: $4 = 1 + 3$.
2. The trace $\mathbb{R}^{2 \times 2} \to \mathbb{R}$ is not the zero map, so its image is $\mathbb{R}$, of dimension 1. Its kernel has the dimension $4 - 1 = 3$, which agrees with the three free entries $a$, $b$, $c$ of @ex:kernel-image.
3. The map $A \mapsto A - A^{\mathsf T}$ on $\mathbb{R}^{3 \times 3}$ has the symmetric matrices as its kernel, of dimension 6. So its image has the dimension $9 - 6 = 3$. The image lies in the space of the matrices with $A^{\mathsf T} = -A$, which also has dimension 3, so the image is that whole space.
:::

The last example shows the typical use of the theorem: we find the kernel, which is often easy, and the theorem gives the dimension of the image, which is often harder to see. @fig:rank-nullity follows the powers of the derivative, where both numbers change step by step.

::: figure fig:rank-nullity {fig=a1-rank-nullity width=0.75}
Rank and nullity of the powers $D^k$ of the derivative on $\mathcal{P}_3$, for $k = 0, \dots, 4$. The kernel of $D^k$ is $\mathcal{P}_{k-1}$, the polynomials of degree less than $k$, and the image is $\mathcal{P}_{3-k}$. Each bar has the length $\dim \mathcal{P}_3 = 4$: as $k$ grows, the nullity takes over one dimension at each step from the rank.
:::

## What the count forbids

The rank-nullity theorem rules out many maps before we look at them. The image of $T$ is a subspace of $W$, so its dimension is at most $\dim W$. The kernel is $\{\mathbf{0}\}$ exactly when its dimension is 0.

::: corollary cor:dimension-bounds (Dimension bounds)
Let $V$ and $W$ have finite dimension, and let $T \colon V \to W$ be linear. If $T$ is injective, then $\dim V \le \dim W$. If $T$ is surjective, then $\dim V \ge \dim W$.
:::

::: proof
If $T$ is injective, the kernel is $\{\mathbf{0}\}$ by @prop:kernel-injective, so $\dim V = \dim \operatorname{im} T \le \dim W$ by @prop:subspace-dimension. If $T$ is surjective, the image is $W$, so $\dim V = \dim \ker T + \dim W \ge \dim W$.
:::

::: lean cor:dimension-bounds
:::

So a linear map cannot send $\mathbb{R}^3$ into $\mathbb{R}^2$ without loss, and it cannot fill $\mathbb{R}^3$ from $\mathbb{R}^2$. For matrices, the first statement is @cor:more-unknowns of Chapter 2: an $m \times n$ matrix with $n > m$ has a kernel other than $\{\mathbf{0}\}$, so $A\mathbf{x} = \mathbf{0}$ has a solution other than $\mathbf{0}$. The second statement says that a system $A\mathbf{x} = \mathbf{b}$ with more equations than unknowns has no solution for some $\mathbf{b}$.

When the two dimensions are equal, the two properties become one.

::: corollary cor:injective-iff-surjective (Injective is surjective)
Let $V$ and $W$ have the same finite dimension $n$, and let $T \colon V \to W$ be linear. Then $T$ is injective exactly when it is surjective. In particular this holds for each operator on a space of finite dimension.
:::

::: proof
By @prop:kernel-injective, $T$ is injective exactly when $\dim \ker T = 0$. By @eq:rank-nullity-maps this holds exactly when $\dim \operatorname{im} T = n$. A subspace of $W$ of dimension $n = \dim W$ is all of $W$ by @prop:subspace-dimension, so this holds exactly when $T$ is surjective.
:::

::: lean cor:injective-iff-surjective
:::

For a square matrix, this says that $A\mathbf{x} = \mathbf{b}$ has a solution for each $\mathbf{b}$ exactly when $A\mathbf{x} = \mathbf{0}$ has only the solution $\mathbf{0}$. Existence for all right sides and uniqueness are the same property. @thm:invertible-matrix collects this with the other forms of invertibility.

::: example ex:interpolation-map (Interpolation)
Let $a_0, a_1, \dots, a_n$ be $n + 1$ different numbers, and let $E \colon \mathcal{P}_n \to \mathbb{R}^{n+1}$ send $p$ to its values $(p(a_0), \dots, p(a_n))$. Each value is an evaluation, so $E$ is linear. If $Ep = \mathbf{0}$, then $p$ has $n + 1$ roots, and a polynomial of degree at most $n$ with more than $n$ roots is the zero polynomial. So $E$ is injective. Both spaces have dimension $n + 1$, so by @cor:injective-iff-surjective $E$ is also surjective. So for any values $b_0, \dots, b_n$ there is exactly one polynomial of degree at most $n$ with $p(a_i) = b_i$ for each $i$.
:::

We did not construct the polynomial. Uniqueness, which was easy to prove, gave existence for free. This pattern appears often: for an operator on a space of finite dimension, a proof that $T\mathbf{v} = \mathbf{0}$ forces $\mathbf{v} = \mathbf{0}$ shows that each equation $T\mathbf{v} = \mathbf{w}$ has a solution.

::: pitfall pit:infinite-dimension
@cor:injective-iff-surjective needs finite dimension. On the space of all sequences the right shift $R$ is injective but not surjective, since no image starts with a nonzero entry. The left shift $L$ is surjective but not injective, since $L(1, 0, 0, \dots) = \mathbf{0}$. The integral $J$ on the space $\mathcal{P}$ of all polynomials is injective, but not surjective.
:::

::: pitfall pit:rank-nullity-target
The rank-nullity theorem counts the dimension of the domain, not of the target. For $T \colon \mathbb{R}^2 \to \mathbb{R}^5$ the rank is at most 2, and $\dim \ker T + \dim \operatorname{im} T = 2$, not 5.
:::

In the Lean library of this book, the rank-nullity theorem of Chapter 2 for a matrix is the theorem `Math3.A1.rank_add_finrank_ker`, and the theorem of this section for a linear map comes from Mathlib's `LinearMap.finrank_range_add_finrank_ker`. Each of the two Lean theorems names the other in its docstring.

::: lean thm:rank-nullity-maps
:::

::: check chk:rank-nullity
1. A linear map $T \colon \mathbb{R}^5 \to \mathbb{R}^3$ is surjective. What is the dimension of its kernel?
2. Can a linear map of $\mathcal{P}_4$ to $\mathbb{R}^{2 \times 2}$ be injective?
3. Find the rank and the nullity of the map $p \mapsto p(1)$ of $\mathcal{P}_3$ to $\mathbb{R}$.
:::
