---
title: Exercises
---

::: exercise exr:morr-first-ranks {level=1}
Let $M$ be an infinite set in the empty language. Find the rank and the degree of a subset with $5$ points, of $M$ without $5$ points, and of the empty set.
:::

::: exercise exr:morr-square {level=1}
Let $M$ be an infinite set in the empty language. Show that $\operatorname{MR}(M^2) = 2$, and find a definable subset of $M^2$ of rank $1$ and degree $3$.
:::

::: exercise exr:morr-cross {level=1}
Find the rank and the degree of $X = \{(x, y) \in \mathbb{C}^2 : xy = 0\}$ and of $\mathbb{C}^2 \setminus X$.
:::

::: exercise exr:morr-three-vectors {level=1}
In $\mathbb{R}^3$ with the span let $u = (1, 2, 0)$, $v = (0, 1, 1)$ and $w = (1, 0, -2)$. Find the dimension of $\{u, v, w\}$ and all its bases. Then find the dimension of $\{u, w\}$ over $\{v\}$, and check that the dimensions add.
:::

::: exercise exr:morr-orders {level=2}
Let $\mathfrak{M}$ be a structure and $\varphi(x, y)$ a formula that defines a strict linear order on an infinite definable subset of $M$. Show that $\operatorname{Th}(\mathfrak{M})$ is not ω-stable. So a dense order is not ω-stable, and neither is an infinite ordered field.
:::

::: exercise exr:morr-integers {level=2}
Consider $(\mathbb{Z}, +)$.

1. Use the cosets of the subgroups $2^n \mathbb{Z}$ to find a binary tree of formulas with the parameter $1$, and $2^{\aleph_0}$ types in $S_1(\{1\})$.
2. Show with the degree, and without types, that $\operatorname{MR}(\mathbb{Z}) = \infty$. Hint: compare $\mathbb{Z}$ and $2\mathbb{Z}$.
:::

::: exercise exr:morr-predicates {level=2}
Let $\mathfrak{M}$ be a structure whose language consists of the unary relations $P_0, P_1, P_2, \dots$, such that for all disjoint finite sets $I, J \subseteq \mathbb{N}$ some element lies in each $P_i$ with $i \in I$ and in no $P_j$ with $j \in J$. Show that $\operatorname{MR}(M) = \infty$ and that $S_1(\emptyset)$ has $2^{\aleph_0}$ elements.
:::

::: exercise exr:morr-rank-omega {level=2}
Let $M$ be the set of the sequences $x = (x_0, x_1, \dots)$ in $\mathbb{N}$ with finitely many nonzero entries. For $i \geq 0$ let $x \, E_i \, y$ say that $x_j = y_j$ for all $j \geq i$. So $E_0$ is equality.

1. Show that each class of $E_{i+1}$ is the union of infinitely many classes of $E_i$. Conclude that $\operatorname{MR}(M) \geq \omega$.
2. Show that $\operatorname{MR}(M) = \omega$ and $\operatorname{MD}(M) = 1$. Hint: a formula uses finitely many relations and parameters. Let $k$ be larger than all indices in it. What can it say about the elements that are not in relation $E_k$ to a parameter?
:::

::: exercise exr:morr-product {level=2}
Let $T$ be strongly minimal, and let $X \subseteq M^m$ and $Y \subseteq M^n$ be nonempty definable sets in a model. Show that $\operatorname{MR}(X \times Y) = \operatorname{MR}(X) + \operatorname{MR}(Y)$.
:::

::: exercise exr:morr-separably-closed {level=2}
A field is *separably closed* if it has no proper finite separable extension. Let $K$ be a separably closed field that is not algebraically closed. Show without @thm:morr-macintyre that $K$ is not ω-stable. Hint: look at the fields $K \supseteq K^p \supseteq K^{p^2} \supseteq \cdots$.
:::

::: exercise exr:morr-additive-group {level=2}
Show that $0$ and $\mathbb{C}$ are the only definable subgroups of $(\mathbb{C}, +)$ in the field $\mathbb{C}$. Conclude that a definable endomorphism of $(\mathbb{C}, +)$ is $0$ or bijective.
:::

::: exercise exr:morr-divisible {level=2}
Let $T$ be the theory of the nonzero torsion-free divisible abelian groups in the language with $+$ and $0$. Show that $T$ is complete and strongly minimal. Describe $\operatorname{acl}(A)$, and count the countable models.
:::

::: exercise exr:morr-domain {level=2}
Let $R$ be an infinite commutative ring with $1$ and without zero divisors that is ω-stable. Show that $R$ is a field. Why is $R$ then algebraically closed?
:::

::: exercise exr:morr-centralizers {level=2}
Let $G$ be a group that is definable in a model of an ω-stable theory. For $S \subseteq G$ let $C(S)$ be the group of the elements that commute with each element of $S$.

1. Show that $C(S) = C(S_0)$ for a finite set $S_0 \subseteq S$. So $C(S)$ is definable.
2. Let $S$ be an abelian subgroup. Show that $C(C(S))$ is a definable abelian subgroup that contains $S$.
:::

::: exercise exr:morr-reineke {level=3 source=reineke1975}
Let $G$ be a connected group of rank $1$ that is definable in a model of an ω-stable theory. Show that $G$ is abelian. Hint: assume that it is not, and show in this order:

1. The center $Z$ and the group $C(a)$ for each $a \in G \setminus Z$ are finite.
2. All elements of $G \setminus Z$ are conjugate.
3. No $a \in G \setminus Z$ has $a^2 \in Z$.
4. There is a $b$ with $b^{-1} a b = a^{-1}$, and this contradicts $\lvert C(b) \rvert = \lvert C(b^2) \rvert$.
:::

::: exercise exr:morr-fiber-rank {level=3}
Let $T$ be strongly minimal, and let $f \colon X \to Y$ be a definable map onto $Y$ in a model of $T$ such that each fiber has rank $k$. Show that $\operatorname{MR}(X) = \operatorname{MR}(Y) + k$. Use this to find the rank of $\operatorname{SL}_2(\mathbb{C}) = \{(a, b, c, d) : ad - bc = 1\}$.
:::

::: exercise exr:morr-abelian-subgroup {level=4}
Let $G$ be an infinite group that is definable in a model of an ω-stable theory. Show in these steps that $G$ has an infinite definable abelian subgroup.

1. Among the infinite definable subgroups choose $H$ of least rank, and of least degree for this rank. Show that each proper definable subgroup of $H$ is finite, and that $H$ is connected.
2. Assume that $H$ is not abelian, with center $Z$. Show that for $a \in H \setminus Z$ the set of the conjugates of $a$ in $H$ has the rank of $H$.
3. Use the degree of $H$ to show that $H \setminus Z$ is one class of conjugate elements.
4. Finish as in @exr:morr-reineke.
:::

::: exercise exr:morr-lean {level=2 lean=true}
Write a structure `Pregeometry X` in Lean with a field for each of the four properties of @def:morr-pregeometry. Then prove that the span of a set of vectors over a field is a pregeometry. *Hint.* Mathlib has the exchange property as `mem_span_insert_exchange`.
:::

## Talk about it

- Your friend says: "The rank counts coordinates, so each definable set has a finite rank." Which sets of this chapter answer this?
- *Teach it.* Explain with rows of coins why an infinite set of infinite classes has rank $2$ and not $1$.
- Compare the proof of @thm:morr-bases with the proof for vector spaces that you know. Which property of a field is not used?
