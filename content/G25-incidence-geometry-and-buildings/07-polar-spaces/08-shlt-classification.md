---
title: Which polar spaces are there?
---

Chapter 3 ends with a complete answer for projective spaces: each one of dimension at least $3$ is $\mathbf{P}(V)$ for a vector space $V$ over a division ring (@thm:vebl-veblen-young). For polar spaces there is an answer of the same kind in rank at least $3$, due to Tits. This book does not prove it. This section states it in the form that Cameron gives [@cameronpps, Sections 7.3 and 7.6], and it says which parts of it the chapter has proved. As in Chapter 5, a result that is marked as *stated* comes from a source that we name and is not proved here. Each other result of the chapter has its proof in this book. No proof in this book uses the stated results of this section.

## Classical polar spaces

Cameron calls a polar space classical if it comes from a vector space with a form [@cameronpps, Section 6.4]. There are three types of forms: alternating bilinear forms, Hermitian forms and quadratic forms. He calls the polar spaces symplectic, unitary and orthogonal, with the names of the groups of the forms. The points and the lines are the totally singular subspaces of dimension $1$ and $2$, as in @thm:shlt-forms. Cameron allows vector spaces over division rings. Then the forms are sesquilinear for an anti-automorphism $\sigma$ of the division ring, that is, for a bijection that keeps sums and reverses products [@cameronpps, Section 6.1]. The cases (a), (b) and (c) of @sec:shlt-forms are the classical polar spaces over fields, and over a finite field they are the six families of @sec:shlt-counts.

There is one more type of form. Cameron gives a short description of a pseudoquadratic form, and he calls it a "definition" in quotation marks [@cameronpps, Section 7.6]. Let $D$ be a division ring of characteristic $2$ with an anti-automorphism $\sigma$ with $\sigma^2 = 1$. Let $K_0$ be the set of the elements $x + \sigma(x)$. A pseudoquadratic form takes values in the group $D / K_0$. It is $g(v, v)$ modulo $K_0$ for a $\sigma$-sesquilinear form $g$, and its polar space consists of the subspaces on which it vanishes modulo $K_0$. For a field $D$ with $\sigma = 1$ we have $K_0 = 0$, and this is a quadratic form.

## The theorem of Tits

Cameron works with two systems of axioms. The axioms of Tits speak about subspaces of all dimensions, and he calls a geometry that satisfies them a polar space of type T. The axioms of Buekenhout and Shult speak only about points and lines, and he states, and proves in part, that the two systems give the same spaces [@cameronpps, Theorem 7.7]. As @sec:shlt-axioms explains, an axiomatic polar space of finite rank satisfies the axioms of Buekenhout and Shult. So the following statement applies to it.

::: theorem thm:shlt-tits (Tits, rank at least four) {lean="none: stated, not proved in this book"}
A polar space of type T having finite rank $n \ge 4$ is either classical, or defined by a pseudoquadratic form on a vector space over a division ring of characteristic $2$.
:::

This result is stated here and not proved. The statement is Theorem 7.13 of [@cameronpps], in Cameron's words. He calls it a weak form of the classification by Veldkamp and Tits, and he does not give a proof. He writes that the result of Tits is better: all polar spaces of rank $n \ge 3$ are classified. In rank $3$ there are two types that the theorem does not cover [@cameronpps, Section 7.6].

1. The line space of @prop:shlt-line-space for a division ring $D$ that is not commutative. @sec:shlt-klein proves that it is a polar space of rank $3$. For a field, it is the Klein quadric, a classical polar space.
2. A type that Tits constructs from the algebraic groups of type $E_6$. Cameron says that these are the only polar spaces whose planes are not Desarguesian. The planes satisfy the Moufang condition, and their coordinates are alternative division rings that generalise the octonions. Chapter 6 studies such planes.

Tits also proved an analogue of the fundamental theorem of projective geometry of Chapter 4. We state it for rank at least $3$.

::: theorem thm:shlt-tits-isomorphism (Isomorphisms of classical polar spaces) {lean="none: stated, not proved in this book"}
Any isomorphism between classical polar spaces of rank at least $3$, which are not of symplectic or orthogonal type in characteristic $2$, is induced by a semilinear transformation of the underlying vector spaces.
:::

This is Theorem 7.14 of [@cameronpps], with rank at least $3$ in the place of his rank at least $2$. It is stated here and not proved. Cameron gives no proof, and we did not open the lecture notes of Tits. So the form for rank at least $3$ rests on the statement of Cameron and on the restriction that the next paragraph explains. The exception in characteristic $2$ is necessary. @exr:shlt-perfect shows that over a perfect field of characteristic $2$ a symplectic polar space and an orthogonal one are isomorphic, although their vector spaces have different dimensions.

Cameron states the theorem for rank at least $2$, but the grid of @ex:shlt-grid shows that rank $2$ needs more conditions. Take the grid over $\mathbb{F}_5$, with six rows and six columns. It is the polar space of the quadratic form $x_1 y_1 + x_2 y_2$ in characteristic $5$, so the exception of the theorem does not exclude it. Each permutation of the rows is an automorphism of the grid. Let $g$ exchange two rows and fix the other four rows and all columns. Suppose that a semilinear map induces $g$. The field $\mathbb{F}_5$ has no automorphism other than the identity, so the map is linear. It maps each column to itself and fixes four points of it. A linear map of a space of dimension $2$ that fixes three points of its projective line is a multiple of the identity. So the map fixes each point of the column. But $g$ exchanges the two points of the column on the two exchanged rows, a contradiction.

## What this chapter proved

The chapter proved the parts of the theory that need no classification.

- Each polar space of a form in the cases (a), (b) and (c) with $r \ge 2$ is an axiomatic polar space (@thm:shlt-forms).
- In each axiomatic polar space, the singular subspaces are projective spaces (@thm:shlt-singular). In finite rank $n$ all maximal ones have the dimension $n - 1$, and there are two disjoint ones (@thm:shlt-maximal). The residue of a point is a polar space of rank $n - 1$ (@prop:shlt-residue).
- Over a finite field the numbers of points and of maximal subspaces depend only on $q$, $n$ and $e$ (@thm:shlt-counts).
- The hyperbolic quadric has two families of maximal subspaces (@thm:shlt-two-families). For $n = 3$ it is the space of the lines of $\mathbf{P}^3(F)$ (@thm:shlt-klein), and the same construction over a division ring gives a polar space of rank $3$ (@prop:shlt-line-space).

In rank $n \ge 4$, @thm:shlt-tits, which is stated here and not proved, shows that the axioms P1, P2 and P3 with finite rank give nothing new beyond forms and pseudoquadratic forms. One consequence has a short proof here. Let $n \ge 4$. Each singular plane lies in a maximal singular subspace of dimension $n - 1 \ge 3$, and this is a projective space by @thm:shlt-singular. So the figure of Desargues closes in each singular plane, by @thm:vebl-desargues. In rank $3$ the singular planes are maximal, and this argument fails. The second exception in rank $3$ shows that it must fail. The first exception shows that the planes can be planes over a division ring that is not commutative, with no form behind them.

## Rank two

Cameron writes that the determination of the polar spaces of rank $2$ is a hopeless task [@cameronpps, Section 7.6]. A polar space of rank $2$ is a generalized quadrangle, by @prop:shlt-rank-two: each point off a line is collinear with exactly one point of it. Cameron adds that the generalized quadrangles with the Moufang condition have been determined, by Fong and Seitz in the finite case and by Tits and Weiss in general. On 2027-01-01 we opened no source that gives a list of all finite generalized quadrangles, and Cameron's words above are the state of knowledge that this book reports. Chapter 8 begins the study of generalized quadrangles and of the other generalized polygons.

::: check chk:shlt-classification
1. Which of the six finite families of @sec:shlt-counts are symplectic, which are unitary, and which are orthogonal?
2. Why does @thm:shlt-tits not apply to the grid of @sec:shlt-opening?
3. Over a field $D$ with $\sigma = 1$ and characteristic $2$, what is the set $K_0$?
:::
