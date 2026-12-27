---
title: The true sentences of arithmetic
---

The opening looked at the models of all true sentences on the natural numbers. This section writes the picture with types, finds a type that each model realizes and a type that some model omits, and states the questions of the chapter.

## What each model contains

Let $T = \operatorname{Th}(\mathfrak{N})$ be true arithmetic, the set of the $\mathcal{L}_A$-sentences that hold in the standard model $\mathfrak{N}$ (@def:pa-standard-model). Since $\mathfrak{N} \models \mathsf{PA}$, each model $\mathfrak{M}$ of $T$ is a model of $\mathsf{PA}$. By @prop:pa-standard-initial the values $\bar{n}^{\mathfrak{M}}$ of the numerals are pairwise different, and they form an initial segment of $\mathfrak{M}$. Each other element lies above all of them.

Look at the element $5$. The formula $x = \bar{5}$ holds of exactly one element in each model of $T$, the value of the numeral. This value has the same type over $\emptyset$ in each model, because a formula $\psi(x)$ holds of it exactly when the sentence $\psi(\bar{5})$ is in $T$. So the formula $x = \bar{5}$ decides all of the type $\operatorname{tp}(5)$: for each $\psi \in \operatorname{tp}(5)$,
$$ T \models \forall x \, (x = \bar{5} \to \psi(x)) . $$
Since $T \models \exists x \, (x = \bar{5})$, each model of $T$ realizes the type $\operatorname{tp}(5)$.

## A type that a model can omit

Let
$$ \Sigma(x) = \{\bar{n} < x : n \in \mathbb{N}\} . $$
Each finite part of $\Sigma$ has a solution in $\mathfrak{N}$, a number above the largest $n$ in it. So $\Sigma$ is a partial type of $T$. A nonstandard model of $T$ realizes it with each of its nonstandard elements, and such models exist (@thm:pa-nonstandard-exists). The model $\mathfrak{N}$ omits it, since no natural number lies above all natural numbers.

No formula decides $\Sigma$ in the way that $x = \bar{5}$ decides $\operatorname{tp}(5)$. Suppose that $\varphi(x)$ is an $\mathcal{L}_A$-formula with $T \models \exists x \, \varphi$ and $T \models \forall x \, (\varphi \to \sigma)$ for each $\sigma \in \Sigma$. Then $\mathfrak{N} \models \varphi(n)$ for some $n \in \mathbb{N}$. Since $\overline{n+1} < x$ is in $\Sigma$, we get $\mathfrak{N} \models n + 1 < n$, which is false.

So the type $\operatorname{tp}(5)$ has a formula that implies all of it, and each model realizes it. The type $\Sigma$ has no such formula, and some model omits it. Sections 8.2 and 8.3 prove that this is the whole story in a countable language.

## The questions

The theory $T$ has many countable models: the standard one, and nonstandard ones of the order type $\mathbb{N} + \mathbb{Q} \times \mathbb{Z}$ (@thm:pa-order-type). Among them $\mathfrak{N}$ is the smallest one, in the sense that it embeds elementarily into each model. Indeed the map $n \mapsto \bar{n}^{\mathfrak{M}}$ keeps each formula, since $\mathfrak{N} \models \psi(n)$ if and only if $\psi(\bar{n}) \in T$. This leads to the questions of the chapter.

1. Which types can a countable model omit? Sections 8.2 and 8.3 answer this.
2. Has each complete theory a smallest model of this kind? See Section 8.4. A largest countable model is a saturated one, and Section 8.5 says when it exists.
3. When has a theory exactly one countable model up to isomorphism? Section 8.6 answers this.
4. How many countable models can a complete theory have? Sections 8.7 and 8.8 give partial answers.
5. Can we add elements to a model of arithmetic above all its elements, and keep the theory of the model with its elements? Section 8.9 says yes.

::: check chk:omty-opening

1. Find a formula $\varphi(x)$ with exactly one solution in each model of $T$, and with $\varphi(x) \to \bar{2} < x$ true in each model.
2. Show that $\{x \neq \bar{n} : n \in \mathbb{N}\}$ is a partial type of $T$ and that $\mathfrak{N}$ omits it.
3. Explain why the map $n \mapsto \bar{n}^{\mathfrak{M}}$ is an elementary embedding of $\mathfrak{N}$ into each model $\mathfrak{M}$ of $T$, and not only an embedding.
:::
