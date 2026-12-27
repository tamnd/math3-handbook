---
title: Isolated types
---

In Section 8.1 the formula $x = \bar{5}$ implied the whole type of $5$, and no formula implied the set $\Sigma$. This section makes the difference into a definition and proves the easy half of the answer: a type of this kind is realized in each model of a complete theory.

## The definition

In this chapter $T$ is a set of $\mathcal{L}$-sentences with a model, and $x = (x_1, \dots, x_n)$ is a tuple of variables with $n \geq 1$. We do not ask $T$ to be complete. Chapter 7 defined types over a set inside one structure. Here we need types of a theory, and we write $d = (d_1, \dots, d_n)$ for a tuple of new constants.

::: definition def:omty-isolated (Isolated type, omitted type)
Let $T$ be a set of $\mathcal{L}$-sentences with a model.

1. A *partial type of $T$* in $x$ is a set $\Sigma(x)$ of $\mathcal{L}$-formulas with free variables among $x$ such that $T \cup \Sigma(d)$ has a model.
2. An $\mathcal{L}$-formula $\varphi(x)$ *isolates* $\Sigma$ over $T$ if $T \cup \{\exists x \, \varphi\}$ has a model and $T \models \forall x \, (\varphi \to \sigma)$ for each $\sigma \in \Sigma$. The partial type $\Sigma$ is an **isolated type** of $T$ if some formula isolates it.
3. A structure $\mathfrak{M}$ *realizes* $\Sigma$ if some $b \in M^n$ satisfies each formula of $\Sigma$. Otherwise $\mathfrak{M}$ *omits* $\Sigma$, and $\Sigma$ is an **omitted type** of $\mathfrak{M}$.
:::

By compactness, $\Sigma$ is a partial type of $T$ if and only if $T \cup \Sigma_0(d)$ has a model for each finite $\Sigma_0 \subseteq \Sigma$. By part 2 of @lem:mstr-new-constants this says that $T \cup \{\exists x \, \bigwedge \Sigma_0\}$ has a model for each finite $\Sigma_0$. An isolating formula need not belong to $\Sigma$. For instance $x = \bar{5}$ isolates $\{\bar{4} < x, x < \bar{6}\}$ over true arithmetic. A formula that isolates $\Sigma$ also isolates each subset of $\Sigma$.

If $T$ is complete and $\mathfrak{M} \models T$, a partial type of $T$ is the same thing as a partial type over $\emptyset$ in $\mathfrak{M}$, as @def:mtyp-type defines it. Indeed both say that each finite part has a solution in some model of $T$, and a sentence $\exists x \, \bigwedge \Sigma_0$ that holds in one model of a complete theory holds in all.

Types over parameters fit in the same frame. Let $\mathfrak{M}$ be a structure and $A \subseteq M$. A type over $A$ in $\mathfrak{M}$ is a partial type of the complete theory $\operatorname{Th}(\mathfrak{M}_A)$ in the language $\mathcal{L}(A)$. We say that a formula $\varphi(x, a)$ with $a$ in $A$ *isolates* the type over $A$ if it isolates it over $\operatorname{Th}(\mathfrak{M}_A)$. This means that $\varphi(x, a)$ has a solution in $\mathfrak{M}$ and $\mathfrak{M} \models \forall x \, (\varphi(x, a) \to \sigma)$ for each $\sigma$ in the type.

## Agreement with the topology

Chapter 7 called a complete type $p \in S_n(T)$ isolated if $\{p\}$ is open in the space of types, and showed that this means $\{p\} = [\varphi]$ for some formula $\varphi$. The two meanings agree.

::: proposition prop:omty-isolated-point (Isolated types are isolated points)
Let $T$ be a set of $\mathcal{L}$-sentences with a model, let $p \in S_n(T)$, and let $\varphi(x)$ be an $\mathcal{L}$-formula. Then $\varphi$ isolates $p$ over $T$ if and only if $\{p\} = [\varphi]$.
:::

::: proof
Let $\varphi$ isolate $p$. Some model $\mathfrak{M}$ of $T$ has a solution $b$ of $\varphi$, and $\operatorname{tp}^{\mathfrak{M}}(b) \in [\varphi]$. Let $q \in [\varphi]$, realized by $c$ in a model $\mathfrak{K}$ of $T$. Then $\mathfrak{K} \models \varphi(c)$, so $c$ satisfies each formula of $p$, and $p \subseteq q$. Both types are complete, so a formula outside $p$ has its negation in $p \subseteq q$, and it is not in $q$. Hence $p = q$, and $[\varphi] = \{p\}$.

Conversely, let $\{p\} = [\varphi]$. Then $[\varphi]$ is not empty, so $T \cup \{\exists x \, \varphi\}$ has a model. Let $\psi \in p$, and suppose that $T \not\models \forall x \, (\varphi \to \psi)$. Then some model of $T$ has a solution $c$ of $\varphi \wedge \neg \psi$. Its type lies in $[\varphi]$ and does not contain $\psi$, so it differs from $p$. This contradicts $[\varphi] = \{p\}$.
:::

So a complete type is isolated in the sense of @def:omty-isolated exactly when it is an isolated point of the space $S_n(T)$. If $T$ is complete, an isolating formula $\varphi$ of $p$ belongs to $p$, since $[\varphi] = \{p\}$.

## Isolated types are realized

::: proposition prop:omty-isolated-realized (Isolated types are realized)
Let $T$ be a complete $\mathcal{L}$-theory, and let $\Sigma(x)$ be a partial type of $T$ that is isolated over $T$. Then each model of $T$ realizes $\Sigma$.
:::

::: proof
Let $\varphi$ isolate $\Sigma$ over $T$, and let $\mathfrak{M} \models T$. Since $T \cup \{\exists x \, \varphi\}$ has a model and $T$ is complete, $\exists x \, \varphi \in T$. So $\mathfrak{M}$ has a tuple $b$ with $\mathfrak{M} \models \varphi(b)$. For each $\sigma \in \Sigma$ we have $T \models \forall x \, (\varphi \to \sigma)$, so $\mathfrak{M} \models \sigma(b)$. Hence $b$ realizes $\Sigma$.
:::

::: pitfall pit:omty-complete (Completeness is needed)
The proposition fails for theories that are not complete. Let $\mathcal{L} = \{P\}$ with a unary relation symbol $P$, let $T = \emptyset$ and let $\Sigma(x) = \{P(x)\}$. The formula $P(x)$ isolates $\Sigma$, since $T \cup \{\exists x \, P(x)\}$ has a model. The structure with one element and $P$ empty is a model of $T$ that omits $\Sigma$.
:::

A type over a set $A$ that contains a formula $x_1 = a$ with $a \in A$ is isolated by that formula when $n = 1$. In an algebraically closed field the $1$-types over the field are isolated in this way, except for the generic type, by @prop:mtyp-prime-ideals. The next example finds a type that no formula isolates.

::: example ex:omty-successor (The isolated types of the integers with successor)
Let $\mathfrak{Z} = (\mathbb{Z}, S)$ with $S(k) = k + 1$, and write $S^k(x)$ for the term $S(S(\cdots S(x)))$ with $k$ symbols $S$. By @exr:mtyp-successor, $S_1(\{0\})$ consists of the types $\operatorname{tp}(k/\{0\})$ with $k \in \mathbb{Z}$, which are pairwise different, and of one more type $p_\infty$. The type $p_\infty$ contains $x \neq S^k(0)$ and $S^k(x) \neq 0$ for all $k \geq 0$.

*Each $\operatorname{tp}(k/\{0\})$ is isolated.* For $k \geq 0$ the formula $x = S^k(0)$ has the one solution $k$ in $\mathbb{Z}$, so it isolates the type of $k$. For $k < 0$ the formula $S^{-k}(x) = 0$ does the same.

*The type $p_\infty$ is not isolated.* Let $\varphi(x, 0) \in p_\infty$, and let $D \subseteq \mathbb{Z}$ be the set that it defines. Suppose that $D$ is finite, so $D \subseteq \{-m, \dots, m\}$ for some $m$. Then $\mathfrak{Z}_{\{0\}}$ satisfies
$$ \forall x \, \Big( \varphi(x, 0) \to \bigvee_{k=0}^{m} x = S^k(0) \vee \bigvee_{k=1}^{m} S^k(x) = 0 \Big) , $$
so this disjunction lies in $p_\infty$. A complete type that contains a disjunction contains one of its parts, and $p_\infty$ contains none of them. So $D$ is infinite. For $k \in D$ the type $\operatorname{tp}(k/\{0\})$ lies in $[\varphi]$ and differs from $p_\infty$. So no basic set $[\varphi]$ is $\{p_\infty\}$. The model $\mathbb{Z}$ omits $p_\infty$, since each $k \in \mathbb{Z}$ realizes the type $\operatorname{tp}(k/\{0\})$.
:::

@fig:omty-isolated draws the space $S_1(\{0\})$ of this example.

::: figure fig:omty-isolated {fig=f8-omty-isolated width=0.85}
The space $S_1(\{0\})$ of $(\mathbb{Z}, S)$. The types of the integers $k$ are isolated points. They come closer to the one type $p_\infty$ that is not isolated, from both ends of $\mathbb{Z}$. Each basic open set that contains $p_\infty$ contains the types of all integers $k$ with $|k|$ large.
:::

Each proper elementary extension of $\mathfrak{Z}$ realizes $p_\infty$. Indeed a new element $b$ is not a solution of any formula $x = S^k(0)$ or $S^k(x) = 0$, since each of these formulas has exactly one solution in $\mathbb{Z}$ and so also in the extension. Hence the type of $b$ over $\{0\}$ is $p_\infty$. In Section 8.3 we show that a countable language always allows a model that omits a nonisolated type.

::: check chk:omty-isolated

1. In $(\mathbb{Q}, <)$, which types over $A = \{0\}$ are isolated?
2. Let $T$ be complete and let $\Sigma$ be a partial type of $T$ that each model of $T$ realizes. Does it follow that $\Sigma$ is isolated? Say what Section 8.3 adds to your answer.
3. Show that $\{x \neq \bar{n} : n \in \mathbb{N}\}$ is not isolated over true arithmetic.
:::
