---
title: Exercises
---

::: exercise exr:mcat-which-pairs {level=1}
Which of these theories have a Vaughtian pair? Give a pair or a reason.

1. Infinite sets.
2. Dense linear orders without endpoints.
3. An equivalence relation with infinitely many classes, all infinite.
4. $\operatorname{ACF}_0$.
5. The theory of the group $(\mathbb{Z}/4)^{(\omega)}$.
:::

::: exercise exr:mcat-two-classes-count {level=1}
1. Let $T$ be the theory of an equivalence relation with exactly two classes, both infinite. List the models of size $\aleph_1$ and of size $\aleph_3$ up to isomorphism.
2. Do the same for size $\aleph_1$ and exactly three classes, all infinite.
:::

::: exercise exr:mcat-two-sides {level=1}
Give a complete theory in a countable language that is $\aleph_0$-categorical and is not $\kappa$-categorical for any uncountable $\kappa$. Give one that is $\kappa$-categorical exactly for the uncountable $\kappa$. Which theorem of this chapter says that no complete theory is $\aleph_1$-categorical and not $\aleph_2$-categorical?
:::

::: exercise exr:mcat-vector-prime {level=1}
Let $T$ be the theory of the vector spaces $V \neq 0$ over $\mathbb{Q}$, and let $A \subseteq V$. Find the prime model over $A$. What changes for infinite vector spaces over $\mathbb{F}_2$?
:::

::: exercise exr:mcat-skolem-rationals {level=2}
In a Skolem expansion of $(\mathbb{Q}, <)$ let $f$ be the function for the formula $x < y$, so that $x < f(x)$ for all $x$.

1. Show that $f(x) = x + 1$ is an allowed choice, and that its graph is not definable without parameters in $(\mathbb{Q}, <)$.
2. Let $S \subseteq \mathbb{Q}$ be any set. Choose a Skolem function for the formula $y = y$ in the variables $x, y$ such that $S$ becomes definable with parameters. Conclude that a Skolem expansion of $(\mathbb{Q}, <)$ can define every given subset of $\mathbb{Q}$.
:::

::: exercise exr:mcat-continuum-types {level=2}
Let $\mathfrak{M}$ be the Ehrenfeucht-Mostowski model for the theory of dense linear orders without endpoints over the ordered set $(\mathbb{R}, <)$, from an indiscernible sequence with $b_0 < b_1 < b_2 < \cdots$. Find a countable set $A \subseteq M$ such that $\mathfrak{M}$ realizes $2^{\aleph_0}$ types over $A$. Why does this not contradict @thm:mcat-few-types?
:::

::: exercise exr:mcat-definable-size {level=2}
Let $T$ be uncountably categorical.

1. Show that each infinite definable set in an uncountable model $\mathfrak{M}$ of $T$ has size $\lvert M \rvert$.
2. Conversely, let $T$ be an ω-stable theory in a countable language such that in each uncountable model each infinite definable set has the size of the model. Show that $T$ is uncountably categorical.
:::

::: exercise exr:mcat-indiscernible-prime {level=2}
Let $(a_i)_{i \in \mathbb{N}}$ be an indiscernible sequence of different elements in an algebraically closed field $K$ of characteristic $0$. Show that the $a_i$ are algebraically independent. Describe the prime model over $\{a_i : i \in \mathbb{N}\}$, and find the transcendence degree of this field.
:::

::: exercise exr:mcat-successor {level=2}
Let $T = \operatorname{Th}(\mathbb{Z}, S)$, where $S$ is the successor function.

1. Describe the models of $T$. How many countable ones are there, and how many of size $\aleph_1$?
2. Which model is the prime model? Find the prime model over a set $A$ of elements of a model.
:::

::: exercise exr:mcat-chain-classes {level=2}
Let $\mathcal{L}$ contain a binary relation $E$ and a unary function $S$. Let $T$ say: $E$ is an equivalence relation with infinitely many classes, $S$ is a bijection without finite cycles, and $S(x) \mathrel{E} x$ for all $x$.

1. Describe the models of $T$. Show that $T$ is complete and ω-stable.
2. Show that $T$ has $2^{\aleph_0}$ countable models up to isomorphism.
3. Find a Vaughtian pair for $T$.

*Hint.* For the completeness extend a countable model to one with $\aleph_0$ classes that each have $\aleph_0$ chains.
:::

::: exercise exr:mcat-finite-classes {level=2}
Let $\mathfrak{M}$ be a set with an equivalence relation $E$ that has exactly one class of size $n$ for each $n \geq 1$ and no other classes, and let $T = \operatorname{Th}(\mathfrak{M})$.

1. Show that no formula $\chi(y)$ says "the class of $y$ is infinite" in all models of $T$.
2. Find a Vaughtian pair for $T$.
:::

::: exercise exr:mcat-one-predicate {level=2}
Let $\mathcal{L}$ have one unary predicate $P$ and no other symbols. Find all complete $\mathcal{L}$-theories with infinite models, and for each the infinite sizes in which it is categorical. How many models of size $\aleph_1$ does each have?
:::

::: exercise exr:mcat-not-complete {level=2}
Let $T$ be a theory in a countable language with an infinite model, not necessarily complete. Suppose that $T$ is $\kappa$-categorical for some uncountable $\kappa$.

1. Show that $T$ is $\lambda$-categorical for each uncountable $\lambda$.
2. Give an example that has finite models. Is $T$ complete?
:::

::: exercise exr:mcat-atomic {level=3}
Let $T$ be an ω-stable theory in a countable language, and let $\mathfrak{M}$ be any prime model over $A$, not necessarily constructed.

1. Show that $\operatorname{tp}(b / A)$ is isolated for each finite tuple $b$ in $M$.
2. Let $A$ be countable, and let $\mathfrak{N}$ be a second prime model over $A$, such that the identity of $A$ is a partial elementary map from $\mathfrak{M}$ to $\mathfrak{N}$. Show that there is an isomorphism from $\mathfrak{M}$ to $\mathfrak{N}$ that fixes each element of $A$.
:::

::: exercise exr:mcat-rank-two {level=3}
Let $\mathfrak{N}$ be a model of the theory of $(\mathbb{Z}/4)^{(\omega)}$ and $N_2 = \{x : 2x = 0\}$. By @ex:morr-components the group has rank $2$ and degree $1$. Show that the strongly minimal subsets of $N$ are exactly the sets that differ from a coset of $N_2$ by finitely many elements.
:::

::: exercise exr:mcat-lindstrom {level=3 source=lindstrom1964}
Let $T$ be a theory in a language $\mathcal{L}$, such that all axioms have the form $\forall x \, \exists y \, \chi(x, y)$ with $\chi$ quantifier-free and $x, y$ tuples. Let $T$ have no finite models, and let $T$ be $\kappa$-categorical for some $\kappa \geq \lvert \mathcal{L} \rvert$. Prove that $T$ is model complete.

*Hint.* First show that the model of size $\kappa$ is existentially closed. If some model $\mathfrak{K}$ is not existentially closed in a larger one, make a pair like this whose smaller model has size $\kappa$.
:::

::: exercise exr:mcat-infinitely-many {level=4}
Let $T$ be uncountably categorical and not $\aleph_0$-categorical. Suppose that there is a strongly minimal formula $\varphi(x)$ in one variable without parameters. We write $D(\mathfrak{M}) = \varphi(\mathfrak{M})$ and $\dim \mathfrak{M}$ for the size of a basis over $\emptyset$. Show in steps that $T$ has infinitely many countable models.

1. Show that two countable models are isomorphic if and only if they have the same dimension.
2. Show that some countable model has the dimension $\aleph_0$, and that some countable model has a finite dimension. Let $m$ be the least dimension of a model.
3. Let $\mathfrak{M}$ have the dimension $m$. Show that $D(\mathfrak{M})$ is the closure in $D(\mathfrak{M})$ of a basis of $m$ elements, and that it is infinite.
4. Let $n \geq m$, and let $B$ be an independent set of $n$ elements in $D(\mathfrak{N})$ for some model $\mathfrak{N}$. Let $q$ be the type over $B$ of the solutions of $\varphi$, in elementary extensions of $\mathfrak{N}$, that are not algebraic over $B$. Show that $q$ is not isolated.
5. Conclude that the prime model over $B$ has the dimension $n$.
:::

::: exercise exr:mcat-lean {level=2 lean=true}
Work in Lean with Mathlib. Let `b : Module.Basis ι K V` and `b' : Module.Basis ι' K V'` be bases of two vector spaces over a field `K`. Let `e : ι ≃ ι'` be a bijection of the index types. Prove that there is a linear equivalence `f : V ≃ₗ[K] V'` with `f (b i) = b' (e i)` for all `i`. Which step of the proof of @lem:mcat-dimension-decides is this?

*Hint.* Look for `Module.Basis.equiv`.
:::

## Talk about it

- *Teach it.* Explain to a friend why two uncountable algebraically closed fields of characteristic $0$ with the same size are isomorphic. Then explain which part of this argument Morley's theorem keeps for every uncountably categorical theory.
- The theorem looks like a statement about counting. What does its proof tell you that the count does not?
- A classmate says: "An ω-stable theory has few types, so it has few models." Which theories of this chapter would you show to her?
