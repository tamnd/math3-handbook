---
title: One model of one size
---

A theory with an infinite model has models of all sizes from $\lvert \mathcal{L} \rvert$ on. So it never determines its model up to isomorphism. The best that we can hope for is one model of one given size. This section shows what follows from that, and it counts the models in the standard examples.

## Vaught's test

Recall from @def:dfn-categorical that $T$ is categorical in the size $\kappa$, or *$\kappa$-categorical*, if it has a model of size $\kappa$ and all models of size $\kappa$ are isomorphic. F2 proves the next theorem for countable languages. With @cor:mstr-each-size the same argument works for all.

::: theorem thm:mstr-vaught (Vaught's test)
Let $T$ be a set of $\mathcal{L}$-sentences that has a model and has no finite models. Suppose that $T$ is $\kappa$-categorical for one cardinal $\kappa \geq \lvert \mathcal{L} \rvert$. Then $T$ is complete.
:::

::: proof
Suppose that $T$ is not complete. Then there is a sentence $\sigma$ such that neither $T \models \sigma$ nor $T \models \neg \sigma$. So $T \cup \{\neg \sigma\}$ has a model, and $T \cup \{\sigma\}$ has a model. Both models are infinite, since $T$ has no finite models. By @cor:mstr-each-size both sets have models $\mathfrak{M}$ and $\mathfrak{N}$ of size $\kappa$. These are models of $T$, so they are isomorphic. But $\sigma$ is false in $\mathfrak{M}$ and true in $\mathfrak{N}$, a contradiction.
:::

The condition on finite models is necessary (@exr:mstr-finite-models).

## Counting models

Let $I(T, \kappa)$ be the number of models of $T$ of size $\kappa$, where isomorphic models count as one. We count for four examples that come back in the whole volume. In each case the theory has infinite models only.

- $T_\infty$ is the theory of infinite sets in the language without symbols. Its axioms say for each $n$ that there are at least $n$ elements.
- For a field $K$, $T_K$ is the theory of infinite vector spaces over $K$ in the language $\mathcal{L}_K$ of Section 1.1. For infinite $K$ this means the spaces different from $0$. We have $\lvert \mathcal{L}_K \rvert = \max(\aleph_0, \lvert K \rvert)$.
- $\operatorname{DLO}$ is the theory of dense linear orders without endpoints.
- $\operatorname{ACF}_p$ is the theory of algebraically closed fields of characteristic $p$, where $p$ is a prime number or $0$.

::: proposition prop:mstr-spectra (Models of the running examples)
Let $\kappa$ be an infinite cardinal.

1. $I(T_\infty, \kappa) = 1$ for all $\kappa$.
2. If $K$ is a finite field, then $I(T_K, \kappa) = 1$ for all $\kappa$.
3. If $K$ is a field of size $\aleph_\alpha$, then $I(T_K, \kappa)$ is $0$ for $\kappa < \aleph_\alpha$, it is $\aleph_0 + \lvert \alpha \rvert$ for $\kappa = \aleph_\alpha$, and it is $1$ for $\kappa > \aleph_\alpha$.
4. $I(\operatorname{DLO}, \aleph_0) = 1$, and $I(\operatorname{DLO}, \kappa) \geq 2$ for $\kappa > \aleph_0$.
5. $I(\operatorname{ACF}_p, \aleph_0) = \aleph_0$, and $I(\operatorname{ACF}_p, \kappa) = 1$ for $\kappa > \aleph_0$.

All these theories are complete.
:::

::: proof
*Part 1.* Any bijection between two sets of size $\kappa$ is an isomorphism.

*Parts 2 and 3.* A vector space over $K$ is determined up to isomorphism by the size $\delta$ of a basis (@thm:fld-basis-exists, @thm:fld-free-on-basis), and different $\delta$ give spaces that are not isomorphic (@thm:fld-dimension-invariant). Each cardinal $\delta$ occurs. If $\delta$ is finite, the space has $\lvert K \rvert^\delta$ elements. If $\delta$ is infinite, a vector is given by a finite set of basis vectors with a nonzero coefficient for each, so the space has $\max(\lvert K \rvert, \delta)$ elements.

Let $K$ be finite. An infinite space has an infinite $\delta$, and its size is $\delta$. So there is one space of size $\kappa$, the one with $\delta = \kappa$. Let $\lvert K \rvert = \aleph_\alpha$. For finite $\delta \geq 1$ the size is $\aleph_\alpha$, and for infinite $\delta$ it is $\max(\aleph_\alpha, \delta)$. No size is below $\aleph_\alpha$. The size $\kappa > \aleph_\alpha$ needs $\delta = \kappa$. The size $\aleph_\alpha$ is reached by $\delta = 1, 2, 3, \dots$ and by $\delta = \aleph_\beta$ for $\beta \leq \alpha$. These are $\aleph_0 + \lvert \alpha \rvert$ possibilities.

*Part 4.* The countable case is Cantor's theorem (@thm:dfn-cantor). Let $\kappa$ be uncountable. Let $P = \kappa \times \mathbb{Q}$ with the lexicographic order: $(\alpha, q) < (\beta, r)$ if $\alpha < \beta$, or if $\alpha = \beta$ and $q < r$. It is dense, because each set $\{\alpha\} \times \mathbb{Q}$ is dense and $(\alpha, q) < (\alpha, q + 1) < (\beta, r)$ for $\alpha < \beta$. It has no endpoints, because no set $\{\alpha\} \times \mathbb{Q}$ has any. Its size is $\kappa \cdot \aleph_0 = \kappa$. The points below $(\alpha, q)$ lie in $(\alpha + 1) \times \mathbb{Q}$. This set has size at most $\lvert \alpha \rvert + \aleph_0 < \kappa$. Let $P^*$ be the same set with the reversed order. It is also a dense linear order without endpoints. The points below $(\alpha, q)$ in $P^*$ are the points above it in $P$. They contain $\{\beta\} \times \mathbb{Q}$ for all $\beta > \alpha$, so there are $\kappa$ of them. An isomorphism from $P$ to $P^*$ would map the points below a point to the points below its image, and these sets have different sizes. So $P$ and $P^*$ are not isomorphic.

*Part 5.* Let $k$ be the prime field, $\mathbb{Q}$ or $\mathbb{F}_p$. An algebraically closed field $F$ of characteristic $p$ is determined up to isomorphism by the size $\delta$ of a transcendence basis $B$ over $k$ (@prop:aclo-closed-isomorphic), and $\delta$ does not depend on $B$ (@thm:aclo-degree-invariant). Each cardinal $\delta$ occurs: take an algebraic closure (@thm:aclo-existence) of a field of rational functions over $k$ in $\delta$ variables. The field $k(B)$ has size at most $\aleph_0 + \delta$. So there are at most $\aleph_0 + \delta$ polynomials over $k(B)$, and each element of $F$ is one of the finitely many roots of one of them. Since $F$ is infinite and contains $B$, its size is $\max(\aleph_0, \delta)$. So the size $\aleph_0$ is reached by $\delta = 0, 1, 2, \dots$ and by $\delta = \aleph_0$, and an uncountable size $\kappa$ by $\delta = \kappa$ only.

*Complete.* The theories have models and no finite models. By @thm:mstr-vaught it is enough to find a size that is at least the size of the language, with one model. Take $\aleph_0$ for $T_\infty$, for $T_K$ with $K$ finite, and for $\operatorname{DLO}$. Take the next cardinal after $\lvert K \rvert$ for $T_K$ with $K$ infinite, and $\aleph_1$ for $\operatorname{ACF}_p$.
:::

So a sentence of $\mathcal{L}_K$ cannot distinguish a line from a plane over $\mathbb{Q}$, as Section 1.1 claimed.

## Four patterns

For a countable language, the sizes $\aleph_0$ and $\aleph_1$ can each have one model or many. The examples above show three of the four combinations. The fourth needs a theory with some freedom at each size.

::: example ex:mstr-many-many (Many models of both sizes)
Let $\mathcal{L}$ have a unary predicate $P$ and constants $c_0, c_1, c_2, \dots$. Let $T_P$ say that the $c_n$ are different and lie in $P$, and that infinitely many elements lie outside $P$. A model is given, up to isomorphism, by the number $u$ of the points in $P$ without a name and the number $w \geq \aleph_0$ of the points outside $P$. Its size is $\aleph_0 + u + w$.

- Size $\aleph_0$: $w = \aleph_0$ and $u \in \{0, 1, 2, \dots, \aleph_0\}$. These are $\aleph_0$ models.
- Size $\aleph_1$: either $w = \aleph_1$ and $u \in \{0, 1, 2, \dots, \aleph_0, \aleph_1\}$, or $w = \aleph_0$ and $u = \aleph_1$. These are again $\aleph_0$ models.

No size has one model, so we cannot apply Vaught's test to $T_P$ itself. But a sentence $\sigma$ contains only finitely many constants, say some of $c_0, \dots, c_{k - 1}$. In the language with $P$ and these $k$ constants, let $T_{P,k}$ say that the $k$ constants are different and lie in $P$, and that infinitely many elements lie in $P$ and infinitely many outside. $T_{P,k}$ follows from $T_P$. It has no finite models and exactly one countable model. So it is complete and decides $\sigma$. Hence $T_P$ is complete.
:::

::: example ex:mstr-spectra-table (The spectra in a table)
The function $\kappa \mapsto I(T, \kappa)$ is the *spectrum* of $T$. For the two smallest infinite sizes the proposition and the last example give this table.

| Theory | $\aleph_0$ | $\aleph_1$ | What determines a model |
|---|---|---|---|
| infinite sets | $1$ | $1$ | its size |
| infinite vector spaces over $\mathbb{F}_q$ | $1$ | $1$ | its dimension |
| vector spaces over $\mathbb{Q}$, not $0$ | $\aleph_0$ | $1$ | its dimension |
| vector spaces over $K$ with $\lvert K \rvert = \aleph_1$, not $0$ | $0$ | $\aleph_0$ | its dimension |
| $\operatorname{ACF}_p$ | $\aleph_0$ | $1$ | its transcendence degree |
| $\operatorname{DLO}$ | $1$ | $2^{\aleph_1}$ | no invariant as simple |
| $T_P$ | $\aleph_0$ | $\aleph_0$ | the two numbers $u$ and $w$ |

The entry $2^{\aleph_1}$ is @exr:mstr-many-orders. It is the largest possible value for a countable language (@exr:mstr-many-orders again). @fig:mstr-spectra sorts the theories in a countable language by the two columns.
:::

::: figure fig:mstr-spectra {fig=f8-mstr-spectra width=0.95}
The four patterns for complete theories in a countable language. Columns: one or many models of size $\aleph_0$. Rows: one or many models of size $\aleph_1$. Each field has an example with the two numbers of models. The picture says nothing about the larger sizes.
:::

## The milestone

In the table each theory with one model of size $\aleph_1$ has one model of each larger size too. Łoś gave examples of this kind in 1954. He asked if a theory with one model of one uncountable size has one model of each larger size, and also one of each smaller uncountable size [@los1954]. Morley answered in 1965 [@morley1965].

*Morley's theorem.* Let $T$ be a complete theory in a countable language. If $T$ is $\kappa$-categorical for one uncountable $\kappa$, then it is $\kappa$-categorical for each uncountable $\kappa$.

Chapter 11 proves this. Until then nothing uses it. The proof finds in each model a part that behaves like a vector space or a field: it has a dimension, and the dimension determines the model.

::: check chk:mstr-vaught
1. How many models of size $\aleph_2$ does $T_{\mathbb{Q}}$ have? And $T_{\mathbb{R}}$, if $\lvert \mathbb{R} \rvert = \aleph_2$?
2. The theory of infinite groups in which $x + x = 0$ for all $x$ is complete. Which part of @prop:mstr-spectra shows this?
3. Why does @thm:mstr-vaught not apply to $T_K$ with $\lvert K \rvert = \aleph_1$ and $\kappa = \aleph_0$?
:::
