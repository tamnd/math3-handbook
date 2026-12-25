---
title: Families, independence and bases
---

In A1 a basis was a finite list. The space $F[x]$ has no finite basis: $n$ polynomials have degrees at most some $d$, and their combinations miss $x^{d + 1}$. Its natural basis is the infinite list $1, x, x^2, \dots$. To speak about such bases we replace lists by families indexed by any set, and we keep the sums finite.

## Families and finite combinations

A family $(v_i)_{i \in I}$ of vectors is a function from an index set $I$ to $V$, an [[indexed-family>|indexed family]] in the sense of F1, Section 4.5. The set $I$ can be finite, as $\{1, \dots, n\}$ for a list, or infinite, as $\mathbb{N}$ or $\mathbb{R}$. A family can repeat a vector: $v_1 = v_2$ is allowed, and it matters, as we will see.

A space has no infinite sums, since it has no notion of a limit. A combination of a family must therefore use only finitely many of its vectors. A family of scalars $(c_i)_{i \in I}$ has [finite support]{.idx} when $c_i \neq 0$ for only finitely many $i$. For such a family the sum
$$ \sum_{i \in I} c_i v_i $$
means the finite sum over the $i$ with $c_i \neq 0$, and it is a [linear combination]{.idx} of the family. The span of the family is the set of all its linear combinations. It is the smallest subspace that contains every $v_i$, by the proof of A1 with a finite set of indices at a time.

::: definition def:fld-family-independent (Independent family)
A family $(v_i)_{i \in I}$ in $V$ is an **independent family** when the only family $(c_i)_{i \in I}$ of finite support with $\sum_{i \in I} c_i v_i = 0$ is the zero family, $c_i = 0$ for all $i$. Otherwise the family is dependent.
:::

::: lean def:fld-family-independent
:::

So a family is independent exactly when each of its finite parts is independent in the sense of @def:linearly-independent. A family with $v_1 = v_2$ is dependent, since $1 \cdot v_1 + (-1) v_2 = 0$, while the set $\{v_1, v_2\}$ has only one element. This is why we work with families: a list of vectors counts its vectors with their repeats, and so does a family. A set of vectors is independent when the family indexed by the set itself, $(v)_{v \in S}$, is independent.

::: definition def:fld-basis-family (Basis)
A basis of $V$ is an independent family $(v_i)_{i \in I}$ whose span is $V$.
:::

::: lean def:fld-basis-family
:::

For a finite $I$ this is @def:basis of A1. As there, each vector $v$ is a combination of a basis in exactly one way: if $\sum c_i v_i = \sum d_i v_i$, then the finite combination $\sum (c_i - d_i) v_i$ is zero, so $c_i = d_i$ for all $i$. The family $(c_i)$ is the family of coordinates of $v$, and it has finite support.

## The basis of the polynomials and its limits

The monomials $(x^k)_{k \in \mathbb{N}}$ form a basis of $F[x]$. They span it, since each polynomial is a finite combination $a_0 + a_1x + \dots + a_nx^n$. They are independent, since a combination of finite support is a polynomial, and it is the zero polynomial only when all its coefficients are zero. @fig:fld-polynomial-basis (a) draws the coordinates of one polynomial: only finitely many bars are not zero.

::: figure fig:fld-polynomial-basis {fig=a2-fld-polynomial-basis width=0.95}
Finite support. (a) The polynomial $3 - x + 2x^4$ has the coordinates $3, -1, 0, 0, 2, 0, \dots$ in the basis $1, x, x^2, \dots$; only three of them are not zero. (b) The sequence $(1, 1, 1, \dots)$ has the value 1 at every place. It is not a finite combination of the sequences $e_k$, which have a single 1 at the place $k$.
:::

The sequences $F^{\mathbb{N}}$ look much like $F[x]$, but the analogy breaks. Let $e_k$ be the sequence with $1$ at the place $k$ and 0 elsewhere. The family $(e_k)_{k \in \mathbb{N}}$ is independent. A finite combination of the $e_k$ is zero from some place on. So the sequence $(1, 1, 1, \dots)$ of @fig:fld-polynomial-basis (b) is not in the span, and the $e_k$ are no basis of $F^{\mathbb{N}}$. In fact $F^{\mathbb{N}}$ has no countable basis at all. For a countable field we can prove this now with the counting of F1.

::: proposition prop:fld-sequences-no-countable-basis (The sequences have no countable basis)
Let $F$ be a countable field, as $\mathbb{Q}$ or $\mathbb{F}_p$. Then the space $F^{\mathbb{N}}$ has no finite or countable basis.
:::

::: proof
Suppose that $(v_k)_{k \in \mathbb{N}}$ spans $F^{\mathbb{N}}$; a finite family is the case where only finitely many $v_k$ are nonzero. For each $n$, the combinations $c_0v_0 + \dots + c_nv_n$ are the image of $F^{n + 1}$, a countable set by @prop:card-product-countable. The span is the union over $n$ of these countable sets, so it is countable, again by @prop:card-countable-union. But $F^{\mathbb{N}}$ is uncountable: it contains the sequences of 0s and 1s, which are uncountable by Cantor's diagonal argument (@thm:cantor-diagonal). So the $v_k$ do not span.
:::

::: lean prop:fld-sequences-no-countable-basis
:::

The result holds over every field. The general proof, due to Erdős and Kaplansky, shows that the dimension of $F^{\mathbb{N}}$ is the cardinality of $F^{\mathbb{N}}$ itself. Chapter 3 meets this space again, as the dual of $F[x]$, and the gap between $F[x]$ and $F^{\mathbb{N}}$ is the gap between a space and its dual.

## Coordinates

A basis $(v_i)_{i \in I}$ gives each vector its family of coordinates. Let $F^{(I)}$ be the set of the families $(c_i)_{i \in I}$ of finite support. It is a subspace of $F^I$. The map that sends $(c_i)$ to $\sum c_i v_i$ is linear from $F^{(I)}$ to $V$. It is onto because the family spans, and one to one because it is independent. So it is an isomorphism (@def:isomorphism), and every space with a basis indexed by $I$ is a copy of $F^{(I)}$. For $I = \{1, \dots, n\}$, $F^{(I)}$ is $F^n$, and this is the coordinate map of A1.

::: example ex:fld-polynomials-as-sequences (Polynomials as sequences of finite support)
For $I = \mathbb{N}$, the space $F^{(\mathbb{N})}$ is the set of sequences that are zero from some place on. The coordinate map of the basis $(x^k)$ sends $a_0 + a_1x + \dots + a_nx^n$ to $(a_0, a_1, \dots, a_n, 0, 0, \dots)$. So $F[x]$ is $F^{(\mathbb{N})}$, a proper subspace of $F^{\mathbb{N}}$.
:::

::: check chk:fld-families
1. Is the family $(v_1, v_2, v_3) = ((1, 0), (0, 1), (1, 0))$ in $\mathbb{R}^2$ independent? Is the set $\{v_1, v_2, v_3\}$?
2. Show that the polynomials $1$, $1 + x$, $1 + x + x^2$, $\dots$, $1 + x + \dots + x^k$, $\dots$ form a basis of $F[x]$.
3. Is the sequence $(1, 0, 1, 0, 1, 0, \dots)$ in the span of the $e_k$?
:::
