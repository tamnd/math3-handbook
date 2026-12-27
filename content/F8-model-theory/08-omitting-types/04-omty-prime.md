---
title: Prime models
---

The standard model of arithmetic embeds elementarily into each model of true arithmetic. This section asks which complete theories have such a smallest model. The answer uses the two halves of the omitting types theorem. A smallest model realizes only isolated types, and a countable model with this property is smallest.

## Prime and atomic models

::: definition def:omty-prime (Prime model, atomic model)
Let $T$ be a complete $\mathcal{L}$-theory and let $\mathfrak{M} \models T$.

1. $\mathfrak{M}$ is a **prime model** of $T$ if it embeds elementarily into each model of $T$.
2. $\mathfrak{M}$ is an **atomic model** of $T$ if for each $n \geq 1$ and each $a \in M^n$ the type $\operatorname{tp}^{\mathfrak{M}}(a) \in S_n(T)$ is isolated.
:::

The word "atomic" comes from Boolean algebras, and it has no link with atomic formulas. If $\theta(x)$ isolates $\operatorname{tp}(a)$, then $\theta \in \operatorname{tp}(a)$, as Section 8.2 showed. By Section 8.1, $\mathfrak{N}$ is a prime model of true arithmetic, and it is atomic, since $x = \bar{n}$ isolates the type of $n$.

The proofs below extend partial elementary maps (@def:mstr-partial-elementary) one element at a time. The next step is the core of all of them. We allow $n = 0$, and then both types of the empty tuple are $T$. Let $\mathfrak{M}$ and $\mathfrak{N}$ be models of a complete $T$, let $a \in M^n$ and $a' \in N^n$ with $\operatorname{tp}(a) = \operatorname{tp}(a')$, and let $b \in M$. Suppose that $\theta(x, y)$ isolates $\operatorname{tp}(a, b)$. Then $\exists y \, \theta(a, y)$ holds in $\mathfrak{M}$, so $\exists y \, \theta(x, y) \in \operatorname{tp}(a) = \operatorname{tp}(a')$, and some $b' \in N$ has $\mathfrak{N} \models \theta(a', b')$. Since $\theta$ implies each formula of $\operatorname{tp}(a, b)$ modulo $T$, the tuple $(a', b')$ realizes this type, and so $\operatorname{tp}(a', b') = \operatorname{tp}(a, b)$. We call this the *forth step*.

::: theorem thm:omty-prime-atomic (Prime is countable and atomic)
Let $\mathcal{L}$ be a countable language and let $T$ be a complete $\mathcal{L}$-theory.

1. Each prime model of $T$ is countable and atomic.
2. Each countable atomic model of $T$ is prime.
3. Let $\mathfrak{M}$ and $\mathfrak{N}$ be countable atomic models of $T$. Then each partial elementary map from a finite subset of $M$ to $N$ extends to an isomorphism. In particular $\mathfrak{M} \cong \mathfrak{N}$, and any two prime models of $T$ are isomorphic.
:::

::: proof
1. Let $\mathfrak{M}$ be prime. The theory $T$ has a countable model $\mathfrak{K}_0$: a finite model, or a countable elementary substructure of an infinite model by @thm:mstr-downward. Then $\mathfrak{M}$ embeds elementarily into $\mathfrak{K}_0$, so $\mathfrak{M}$ is countable. Let $a \in M^n$, and suppose that $p = \operatorname{tp}(a)$ is not isolated. By @thm:omty-omitting-types some model $\mathfrak{K}$ of $T$ omits $p$. An elementary embedding $h \colon \mathfrak{M} \to \mathfrak{K}$ maps $a$ to a realization $h(a)$ of $p$. This is a contradiction, so $\mathfrak{M}$ is atomic.

2. Let $\mathfrak{M}$ be countable and atomic, list $M$ as $m_0, m_1, m_2, \dots$, and let $\mathfrak{N} \models T$. Let $f_0$ be the empty map. It is partial elementary, since $\mathfrak{M} \equiv \mathfrak{N}$ by the completeness of $T$. Given a partial elementary $f_k$ with domain $\{m_0, \dots, m_{k-1}\}$, the type of $(m_0, \dots, m_k)$ is isolated. The forth step gives $b' \in N$ such that $f_{k+1} = f_k \cup \{(m_k, b')\}$ is partial elementary. The union of the maps $f_k$ is a partial elementary map with domain $M$, that is, an elementary embedding. If $M$ is finite, the list stops, and the last map is the embedding.

3. Let $f_0$ be a partial elementary map from a finite subset of $M$ to $N$, and list $M$ and $N$ as above. At step $2k$ extend the map to the first element of $M$ that is not yet in its domain, by the forth step in $\mathfrak{M}$. At step $2k+1$ extend it to the first element of $N$ that is not yet in its range, by the forth step for the inverse map, which uses that $\mathfrak{N}$ is atomic. The union is partial elementary, its domain is $M$ and its range is $N$. So it is an isomorphism. For the last sentence use part 1 and the empty map.
:::

## When a prime model exists

::: theorem thm:omty-prime-exists (Existence of prime models)
Let $\mathcal{L}$ be a countable language and let $T$ be a complete $\mathcal{L}$-theory. Then $T$ has a prime model if and only if for each $n \geq 1$ the isolated types are dense in $S_n(T)$, that is, each nonempty basic set $[\varphi]$ contains an isolated type.
:::

::: proof
Let $\mathfrak{M}$ be prime and let $[\varphi] \neq \emptyset$. Then $T \cup \{\exists x \, \varphi\}$ has a model, so $\exists x \, \varphi \in T$, and $\mathfrak{M} \models \varphi(a)$ for some $a$. By part 1 of @thm:omty-prime-atomic, $\operatorname{tp}(a)$ is isolated, and it lies in $[\varphi]$.

Conversely, suppose that the isolated types are dense. For each $n$ let $\Sigma_n(x_1, \dots, x_n)$ be the set of the formulas $\neg \theta$, where $\theta$ isolates some type in $S_n(T)$. A tuple $a$ of a model of $T$ realizes $\Sigma_n$ if and only if $\operatorname{tp}(a)$ is not isolated. Indeed, if $\theta$ isolates $\operatorname{tp}(a)$, then $\theta \in \operatorname{tp}(a)$, and $a$ fails $\neg \theta$. If $a$ satisfies some $\theta$ that isolates a type $p$, then $a$ realizes $p$, and $\operatorname{tp}(a) = p$, since both types are complete.

Suppose that $\Sigma_n$ is a partial type and that $\varphi$ isolates it over $T$. Then $[\varphi] \neq \emptyset$, so it contains a type $p$ that some $\theta$ isolates. Each model of $T$ realizes $p$ by @prop:omty-isolated-realized, and a realization satisfies $\varphi \wedge \theta$. But $T \models \forall x \, (\varphi \to \neg \theta)$, since $\neg \theta \in \Sigma_n$. This is a contradiction. So each $\Sigma_n$ that is a partial type is not isolated. By @thm:omty-omitting-types, $T$ has a countable model $\mathfrak{M}$ that omits these $\Sigma_n$, and the other $\Sigma_n$ are omitted by each model. Each tuple of $\mathfrak{M}$ then has an isolated type, so $\mathfrak{M}$ is atomic, and it is prime by part 2 of @thm:omty-prime-atomic.
:::

When the density fails, the space of types is large. The next lemma counts the branches of a tree of formulas, and Section 8.8 uses it again.

::: lemma lem:omty-binary-tree (A binary tree of formulas)
Let $\mathcal{L}$ be a countable language, let $T$ be a set of $\mathcal{L}$-sentences with a model, and let $n \geq 1$. Suppose that for each finite sequence $s$ of zeros and ones there is a formula $\varphi_s(x)$ such that:

1. $T \cup \{\exists x \, \varphi_s\}$ has a model;
2. $T \models \forall x \, (\varphi_{s0} \to \varphi_s)$ and $T \models \forall x \, (\varphi_{s1} \to \varphi_s)$;
3. $T \models \neg \exists x \, (\varphi_{s0} \wedge \varphi_{s1})$.

Then $|S_n(T)| = 2^{\aleph_0}$.
:::

::: proof
For an infinite sequence $g = (g_0, g_1, \dots)$ of zeros and ones let $g|k = (g_0, \dots, g_{k-1})$. A finite part of $\{\varphi_{g|k} : k \in \mathbb{N}\}$ is implied by $\varphi_{g|k}$ for the largest $k$ in it, by condition 2. So it has a solution in a model of $T$, by condition 1. By compactness some model of $T$ realizes the whole set, and the type $p_g \in S_n(T)$ of a realization contains each $\varphi_{g|k}$. Let $g \neq h$, and let $k$ be the first place where they differ, say $g_k = 0$ and $h_k = 1$. With $s = g|k = h|k$, the type $p_g$ contains $\varphi_{s0}$ and $p_h$ contains $\varphi_{s1}$. By condition 3 these formulas have no common solution, so $p_g \neq p_h$. This gives $2^{\aleph_0}$ different types. Conversely, $\mathcal{L}$ has countably many formulas, and a type is a set of formulas, so $|S_n(T)| \leq 2^{\aleph_0}$.
:::

@fig:omty-tree shows the tree.

::: figure fig:omty-tree {fig=f8-omty-tree width=0.8}
A binary tree of formulas. Each node $\varphi_s$ has two children that imply it and contradict each other. Each infinite branch gives a type $p_g$, and two branches that part at a node give different types. The picture shows four levels.
:::

::: corollary cor:omty-no-prime-many (No prime model, many types)
Let $\mathcal{L}$ be a countable language and let $T$ be a complete $\mathcal{L}$-theory without a prime model. Then $|S_n(T)| = 2^{\aleph_0}$ for some $n$.
:::

::: proof
By @thm:omty-prime-exists some nonempty basic set $[\varphi]$ of some $S_n(T)$ contains no isolated type. Let $\varphi_{\emptyset} = \varphi$. Given $\varphi_s$ with $[\varphi_s] \neq \emptyset$ and no isolated type in $[\varphi_s]$, the set $[\varphi_s]$ is not one point, by @prop:omty-isolated-point. Take two types $p \neq q$ in it and a formula $\psi \in p \setminus q$, and let $\varphi_{s0} = \varphi_s \wedge \psi$ and $\varphi_{s1} = \varphi_s \wedge \neg \psi$. The sets $[\varphi_{s0}] \ni p$ and $[\varphi_{s1}] \ni q$ are not empty, and they contain no isolated type. The conditions of @lem:omty-binary-tree hold.
:::

So a complete theory in a countable language with countably many $n$-types for each $n$ has a prime model.

## Examples

::: example ex:omty-prime-fields (Prime models of fields)
*Algebraically closed fields.* Let $\overline{\mathbb{Q}}$ be the field of the complex numbers that are algebraic over $\mathbb{Q}$. It is a model of $\operatorname{ACF}_0$, which is complete by @cor:acfm-complete. Let $K \models \operatorname{ACF}_0$. Its prime field is a copy of $\mathbb{Q}$. Since $\overline{\mathbb{Q}}$ is algebraic over $\mathbb{Q}$, part 1 of @thm:aclo-uniqueness extends the embedding of $\mathbb{Q}$ into $K$ to an embedding of $\overline{\mathbb{Q}}$ into $K$. An inclusion of algebraically closed fields is elementary, by part 2 of @cor:acfm-complete. So $\overline{\mathbb{Q}}$ is the prime model of $\operatorname{ACF}_0$.

*Real closed fields.* Let $\mathbb{R}_{\mathrm{alg}}$ be the ordered field of the real numbers that are algebraic over $\mathbb{Q}$. It is a real closure of $\mathbb{Q}$ by @cor:rcfm-algebraic-part, and $\operatorname{RCF}$ is complete by @cor:rcfm-decidable. Let $K \models \operatorname{RCF}$. It contains $\mathbb{Q}$ with its order, and the elements of $K$ that are algebraic over $\mathbb{Q}$ form a real closure of $\mathbb{Q}$ by the same corollary. Real closures are unique up to an isomorphism that keeps the order (@thm:rcfm-real-closure). So $\mathbb{R}_{\mathrm{alg}}$ embeds into $K$, and the embedding is elementary, since an inclusion of real closed fields is elementary (@cor:rcfm-decidable). So $\mathbb{R}_{\mathrm{alg}}$ is the prime model of $\operatorname{RCF}$.
:::

@fig:omty-prime shows the first case.

::: figure fig:omty-prime {fig=f8-omty-prime width=0.8}
The prime model $\overline{\mathbb{Q}}$ of $\operatorname{ACF}_0$ inside three other models: the algebraic closure of $\mathbb{Q}(t)$, the field $\mathbb{C}$, and the algebraic closure of a field with two independent transcendental elements. Each arrow is an elementary embedding.
:::

The embedding of a prime model need not be unique. Complex conjugation maps $\overline{\mathbb{Q}}$ onto itself and is not the identity on it, so it gives a second embedding of $\overline{\mathbb{Q}}$ into $\mathbb{C}$.

::: example ex:omty-independent (Independent predicates)
Let $\mathcal{L} = \{P_0, P_1, P_2, \dots\}$ with unary relation symbols. For disjoint finite sets $I, J \subseteq \mathbb{N}$ let $\gamma_{I, J}(x)$ be $\bigwedge_{i \in I} P_i(x) \wedge \bigwedge_{j \in J} \neg P_j(x)$. Let $T$ say, for all such $I, J$ and each $k \geq 1$, that at least $k$ elements satisfy $\gamma_{I, J}$.

*$T$ is complete.* Fix $m$, and let $T_m$ be the set of the axioms of $T$ with $I \cup J \subseteq \{0, \dots, m-1\}$. A countable model of $T_m$ in the language $\{P_0, \dots, P_{m-1}\}$ is split into the $2^m$ sets defined by $\gamma_{I, J}$ with $I \cup J = \{0, \dots, m-1\}$, and each of them is countably infinite. Two such models are isomorphic by a map that matches these parts. So $T_m$ is categorical in $\aleph_0$ and has no finite model, and it is complete by Vaught's test (@thm:mstr-vaught). A sentence of $\mathcal{L}$ mentions only $P_0, \dots, P_{m-1}$ for some $m$, so $T_m \subseteq T$ decides it.

*No $1$-type is isolated.* Let $\varphi(x)$ be a formula with a solution $b$ in a countable model $\mathfrak{M}$ of $T$, and let $P_0, \dots, P_{m-1}$ contain the symbols of $\varphi$. The part $D$ of $M$ defined by $\gamma_{I, J}$ with $I \cup J = \{0, \dots, m-1\}$ that contains $b$ is infinite, and it contains elements in $P_m$ and elements outside $P_m$. A bijection of $M$ that maps each such part onto itself is an automorphism of the reduct to $\{P_0, \dots, P_{m-1}\}$, so it keeps $\varphi$. One of them maps $b$ to an element $b'$ with $P_m(b) \leftrightarrow \neg P_m(b')$. So $\varphi$ implies neither $P_m(x)$ nor $\neg P_m(x)$ modulo $T$, and $\varphi$ isolates no type in $S_1(T)$.

So $[x = x]$ contains no isolated type, and $T$ has no prime model by @thm:omty-prime-exists. Indeed $S_1(T)$ has $2^{\aleph_0}$ points, one for each set $X \subseteq \mathbb{N}$ of indices $i$ with $P_i(x)$.
:::

::: check chk:omty-prime

1. Show that $(\mathbb{Q}, <)$ is a prime model of the theory of dense orders without endpoints.
2. Is $\mathbb{R}$ a prime model of $\operatorname{RCF}$? Is $\mathbb{C}$ a prime model of $\operatorname{ACF}_0$?
3. In @ex:omty-independent, why does the theory have a countable model at all, although it has no prime model?
:::
