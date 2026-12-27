---
title: Vaught's conjecture
---

So far $I(T, \aleph_0)$ can be $1$, $3$ or $\aleph_0$, and it is never $2$. This section proves that the number of types has no value strictly between $\aleph_0$ and $2^{\aleph_0}$. Then it states a theorem of Morley and an open question of Vaught.

## Countable or continuum many types

The theorem holds also for theories that are not complete. The proof uses @lem:omty-binary-tree, which allows them.

::: theorem thm:omty-number-of-types (Few types or continuum many)
Let $\mathcal{L}$ be a countable language, let $T$ be a set of $\mathcal{L}$-sentences with a model, and let $n \geq 1$. Then $S_n(T)$ is countable or $|S_n(T)| = 2^{\aleph_0}$.
:::

::: proof
There are $\aleph_0$ formulas, and a type is a set of formulas, so $|S_n(T)| \leq 2^{\aleph_0}$. Suppose that $S_n(T)$ is uncountable. Call a basic set $[\varphi]$ *large* if it is uncountable. Let $W$ be the union of the basic sets that are not large. There are countably many of them, so $W$ is countable by @thm:crd-union-bound.

Let $[\varphi]$ be large. Then $[\varphi] \setminus W$ contains two types $p \neq q$. Take $\psi \in p \setminus q$, so that $\neg\psi \in q$. The set $[\varphi \wedge \psi]$ contains $p \notin W$, so it is large, and $[\varphi \wedge \neg\psi] \ni q$ is large by the same argument.

Let $\varphi_\emptyset$ be the formula $x_1 = x_1$, so that $[\varphi_\emptyset] = S_n(T)$ is large. If $[\varphi_s]$ is large, take $\psi$ as above and let $\varphi_{s0} = \varphi_s \wedge \psi$ and $\varphi_{s1} = \varphi_s \wedge \neg\psi$. Each $[\varphi_s]$ is large and so not empty, and a type in it is realized in some model of $T$, so $T \cup \{\exists x \, \varphi_s\}$ has a model. The other two conditions of @lem:omty-binary-tree hold by the choice of $\varphi_{s0}$ and $\varphi_{s1}$. So $|S_n(T)| = 2^{\aleph_0}$.
:::

The word "large" is a tool of this proof only. For a theory that is not small, the theorem gives the number of countable models.

::: corollary cor:omty-not-small (Not small, continuum many models)
Let $\mathcal{L}$ be a countable language and let $T$ be a complete $\mathcal{L}$-theory with infinite models. If $T$ is not small, then $I(T, \aleph_0) = 2^{\aleph_0}$.
:::

::: proof
Some $S_n(T)$ is uncountable, so $|S_n(T)| = 2^{\aleph_0}$ by @thm:omty-number-of-types. Let $\kappa = I(T, \aleph_0)$, and let $\mathfrak{M}_i$ for $i \in I$, with $|I| = \kappa$, be one countable model from each isomorphism class.

*Lower bound.* Each $p \in S_n(T)$ is realized by a tuple $a$ in some model $\mathfrak{N}$, which is infinite because $T$ is complete. By @thm:mstr-downward the tuple $a$ lies in a countable elementary substructure of $\mathfrak{N}$, and that substructure is isomorphic to some $\mathfrak{M}_i$. So $\mathfrak{M}_i$ realizes $p$. Each $\mathfrak{M}_i$ realizes at most $\aleph_0$ types, one for each tuple in $M_i^n$. By @thm:crd-union-bound, $2^{\aleph_0} \leq \kappa \cdot \aleph_0$. If $\kappa$ were countable, then $\kappa \cdot \aleph_0 \leq \aleph_0$, which is false. So $\kappa$ is infinite, $\kappa \cdot \aleph_0 = \kappa$ by @thm:crd-hessenberg, and $\kappa \geq 2^{\aleph_0}$.

*Upper bound.* Each countable infinite model is isomorphic to a structure with universe $\mathbb{N}$. A relation symbol of arity $k$ has as its interpretation a subset of $\mathbb{N}^k$, and a function symbol of arity $k$ has its graph, a subset of $\mathbb{N}^{k+1}$. So each symbol has at most $2^{\aleph_0}$ interpretations. A structure on $\mathbb{N}$ is a function from the countable set $\mathcal{L}$ to these interpretations, so there are at most $(2^{\aleph_0})^{\aleph_0} = 2^{\aleph_0 \cdot \aleph_0} = 2^{\aleph_0}$ of them, by @prop:crd-power-laws parts 2 and 4. So $\kappa \leq 2^{\aleph_0}$.
:::

With @thm:omty-never-two, the corollary leaves the small theories. For them $\mathfrak{M}_{\mathrm{pr}}$ and $\mathfrak{M}_{\mathrm{sat}}$ exist, and each countable model lies between them, as in Section 8.5.

## Morley's theorem and the conjecture

Morley proved that if the number of countable models is not $2^{\aleph_0}$, then it is at most $\aleph_1$. We state his theorem without proof. The proof uses infinitary logic and descriptive set theory, which this book does not develop.

::: theorem thm:omty-morley-aleph-one (Morley)
Let $\mathcal{L}$ be a countable language and let $T$ be a complete $\mathcal{L}$-theory. Then $I(T, \aleph_0) \leq \aleph_1$ or $I(T, \aleph_0) = 2^{\aleph_0}$ [@morley1970].
:::

**Vaught's conjecture** is the statement that each complete theory $T$ in a countable language has $I(T, \aleph_0) \leq \aleph_0$ or $I(T, \aleph_0) = 2^{\aleph_0}$. Vaught asked this question in 1961 [@vaught1961]. If the continuum hypothesis holds, then $\aleph_1 = 2^{\aleph_0}$, and Morley's theorem gives the statement. So the question has content only when the continuum hypothesis fails.

Shelah, Harrington and Makkai proved the conjecture for the $\omega$-stable theories of Chapter 10 [@harringtonmakkaishelah1984]. In this book Vaught's conjecture stays a conjecture. Preprints of late 2026 claim that a stronger form of it is false. The notes of this chapter say which form, and they give the state of the claims.

::: check chk:omty-vaught

1. Give a set of sentences $T$ in a countable language with $|S_1(T)| = 2^{\aleph_0}$ and with $T$ not complete.
2. Where does the proof of @cor:omty-not-small use that $T$ is complete?
3. Why does @thm:omty-morley-aleph-one not answer Vaught's question?
:::
