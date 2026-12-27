---
title: The countable models, and beyond
---

Morley's theorem speaks about uncountable models. Its proof also says something about the countable ones. This section counts them and then looks at questions that came from the theorem.

## The countable models

::: corollary cor:mcat-countable-models (At most countably many countable models)
An uncountably categorical theory has at most $\aleph_0$ countable models up to isomorphism.
:::

::: proof
By @thm:mcat-baldwin-lachlan the theory is ω-stable without Vaughtian pairs. So @lem:mcat-dimension-decides applies. In each countable model $\mathfrak{M}$ choose a copy $a'$ of $a$. The dimension $\dim(\mathfrak{M}, a')$ is one of $0, 1, 2, \dots, \aleph_0$. By part 2 of the lemma two models with the same number are isomorphic.
:::

Vector spaces over $\mathbb{Q}$ show that $\aleph_0$ countable models can occur, and infinite sets show that there can be one. A more careful study of the dimension shows that nothing else is possible.

::: theorem thm:mcat-one-or-all (One or infinitely many)
An uncountably categorical theory has either exactly one countable model or exactly $\aleph_0$ countable models, up to isomorphism. [@baldwinlachlan1971; @kruckman2022]
:::

We do not prove this. The difficulty is in the parameters. A countable model can contain many copies $a'$ of $a$, and the numbers $\dim(\mathfrak{M}, a')$ for different copies could be different. So different dimensions do not at once give different models. If the strongly minimal formula has no parameters, this difficulty disappears, and @exr:mcat-infinitely-many proves this case.

Without categoricity in an uncountable cardinal there can be more countable models. In @exr:mcat-chain-classes there is an ω-stable theory with $2^{\aleph_0}$ countable models. It has a Vaughtian pair.

## Larger languages

The proof in this chapter counts formulas, and so the language had to be countable. Shelah removed this hypothesis.

::: theorem thm:mcat-shelah (Shelah's theorem for larger languages)
Let $T$ be a complete theory in a language $\mathcal{L}$, with infinite models. If $T$ is $\kappa$-categorical for some cardinal $\kappa > \lvert \mathcal{L} \rvert$, then $T$ is $\lambda$-categorical for each cardinal $\lambda > \lvert \mathcal{L} \rvert$. [@shelah1974a; @kruckman2022]
:::

For a countable language this is Morley's theorem. In general the proof cannot begin with "$T$ is ω-stable". Vector spaces over an uncountable field $K$ show this. Over $\emptyset$ there are few types. But over one vector $v \neq 0$ there are already the $\lvert K \rvert$ types of the vectors $rv$ with $r \in K$. Yet the theory is categorical in each size above $\lvert K \rvert$.

## Which strongly minimal sets are there?

Every uncountably categorical theory rests on a strongly minimal set. So we want to know the strongly minimal sets. The examples in this volume are of three kinds.

1. In an infinite set, or in $(\mathbb{Z}, S)$, the closure of a set $X$ is the union of the closures of its elements.
2. In a vector space the closure is the linear span.
3. In an algebraically closed field the closure is the field-theoretic algebraic closure.

Zilber conjectured that these are all, if we count affine and projective spaces over division rings to the second kind [@zilber1993; @kruckman2022]. Hrushovski found strongly minimal sets of a new kind [@hrushovski1993]. He built them with a modified form of the construction of Fraïssé from Chapter 9 [@kruckman2022].

The conjecture is true for sets with more structure. Hrushovski and Zilber proved it for Zariski geometries, in which there are closed sets as in algebraic geometry [@hrushovskizilber1996]. In 2023 Castle proved a version for structures that are interpretable in an algebraically closed field of characteristic $0$ [@castle2024].

## Without first-order logic

Many classes of structures are not the models of a first-order theory, but still have a good notion of substructure, closed under unions of chains. One can ask Morley's question for them. Is a class that is categorical in one large size categorical in all large sizes? The compactness theorem is not available there, and we used it in almost every section. Shelah's conjecture says that the answer is yes for a wide family of such classes. The notes at the end of the chapter say more about it.

In another direction one keeps first-order logic and asks for all theories with few types over sets, categorical or not. The next chapter does this, and the planned volume F19 goes on to the classification of theories by their models.

::: check chk:mcat-beyond

1. Let $T$ be an uncountably categorical theory with exactly one countable model. In which sizes is $T$ categorical?
2. A complete theory in a countable language has exactly three countable models. Can it be uncountably categorical?
3. Let $K$ be a field with $\aleph_1$ elements. How many vector spaces over $K$ of size $\aleph_1$ are there up to isomorphism? Does this contradict @thm:mcat-shelah?
:::
