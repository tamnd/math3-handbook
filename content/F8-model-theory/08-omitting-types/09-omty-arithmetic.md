---
title: Models of arithmetic
---

The chapter began with true arithmetic. This section comes back to models of $\mathsf{PA}$ (@def:pa-peano-arithmetic) and uses the omitting types theorem to build extensions with a fixed shape. Then it looks at a model in which the Gödel sentence is false.

## End extensions

Let $\mathfrak{M} \preccurlyeq \mathfrak{N}$ be models of $\mathsf{PA}$. Then $\mathfrak{N}$ is an **end extension** of $\mathfrak{M}$ if each element of $N \setminus M$ lies above each element of $M$. Equivalently, if $b \in N$, $a \in M$ and $b < a$, then $b \in M$. By part 2 of @prop:pa-standard-initial each model of true arithmetic is an end extension of the standard model, if we identify the standard model with the standard part as in Section 8.1.

The proof of the theorem needs a pigeonhole principle inside a model. In it, $\psi(x, y)$ is an $\mathcal{L}_A$-formula with parameters from $M$. Since the induction axioms of @def:pa-induction-schema begin with $\forall y_1 \cdots \forall y_m$, they hold in $\mathfrak{M}$ also for formulas with parameters.

::: lemma lem:omty-pigeonhole (Pigeonhole principle in a model)
Let $\mathfrak{M} \models \mathsf{PA}$, let $\psi(x, y)$ be an $\mathcal{L}_A$-formula with parameters from $M$, and let $z \in M$. Suppose that $\mathfrak{M} \models \forall b \, \exists y > b \, \exists x < z \, \psi(x, y)$. Then $\mathfrak{M} \models \exists x < z \, \forall b \, \exists y > b \, \psi(x, y)$.
:::

::: proof
Let $\theta(z)$ be the formula $\forall b \, \exists y > b \, \exists x < z \, \psi \to \exists x < z \, \forall b \, \exists y > b \, \psi$. We prove $\mathfrak{M} \models \theta(z)$ for all $z$ by induction in $\mathfrak{M}$. We use the parts of @prop:pa-order, which hold in $\mathfrak{M}$.

*Base.* No $x$ has $x < 0$: by part 4, $0 \leq x$, and with $x < 0$ part 1 gives $x < x$. So the hypothesis of $\theta(0)$ is false, and $\theta(0)$ holds.

*Step.* Suppose $\theta(z)$ and the hypothesis of $\theta(S(z))$. By part 3, $x < S(z)$ means $x < z$ or $x = z$. If $\forall b \, \exists y > b \, \psi(z, y)$ holds, then $x = z$ works, since $z < S(z)$ by part 3. If it fails, take $b_0$ with $\neg \psi(z, y)$ for all $y > b_0$. Given $b$, let $b' = \max(b, b_0)$, which exists by part 2. The hypothesis gives $y > b'$ and $x < S(z)$ with $\psi(x, y)$. Here $x \neq z$, since $y > b_0$, so $x < z$, and $y > b$ by part 1. So the hypothesis of $\theta(z)$ holds, and $\theta(z)$ gives some $x < z$, with $x < S(z)$ by part 1.
:::

::: theorem thm:omty-end-extension (MacDowell and Specker)
Each countable model $\mathfrak{M}$ of $\mathsf{PA}$ has a proper elementary end extension that is countable [@macdowellspecker1961].
:::

::: proof
Let $c$ be a new constant, and let $T = \operatorname{Th}(\mathfrak{M}_M) \cup \{m < c : m \in M\}$ in the countable language $\mathcal{L}_A(M) \cup \{c\}$. A finite part of $T$ holds in $\mathfrak{M}_M$ with $c$ above the finitely many $m$ that it mentions, so $T$ has a model by @thm:lsk-compactness. For $a \in M$ let
$$ \Sigma_a(x) = \{x < a\} \cup \{x \neq m : m \in M\} . $$
If $\Sigma_a$ is not a partial type of $T$, then each model of $T$ omits it. We show that no $\Sigma_a$ is isolated over $T$. Suppose that $\varphi(x, c)$ isolates $\Sigma_a$, where $\varphi(x, y)$ is an $\mathcal{L}_A$-formula with parameters from $M$.

*Step 1.* Let $Y$ be the set of the $y \in M$ with $\mathfrak{M} \models \exists x < a \, \varphi(x, y)$. Suppose that for some $b \in M$ no element of $Y$ lies above $b$. Then the sentence $\forall y > b \, \neg \exists x < a \, \varphi(x, y)$ is in $\operatorname{Th}(\mathfrak{M}_M)$, and $b < c$ is in $T$. So $T \models \neg \exists x < a \, \varphi(x, c)$. With $T \models \forall x \, (\varphi(x, c) \to x < a)$ this gives $T \models \neg \exists x \, \varphi(x, c)$. But $T \cup \{\exists x \, \varphi(x, c)\}$ has a model. So $\mathfrak{M} \models \forall b \, \exists y > b \, \exists x < a \, \varphi(x, y)$.

*Step 2.* By @lem:omty-pigeonhole with $z = a$, some $m < a$ in $M$ has $\mathfrak{M} \models \forall b \, \exists y > b \, \varphi(m, y)$.

*Step 3.* Take a finite part of $T \cup \{\varphi(m, c)\}$. It mentions finitely many sentences $m_i < c$, and by Step 2 some $y \in M$ lies above all $m_i$ and has $\mathfrak{M} \models \varphi(m, y)$. With $c$ interpreted as $y$, the structure $\mathfrak{M}_M$ satisfies this finite part. So $T \cup \{\varphi(m, c)\}$ has a model by @thm:lsk-compactness. But $T \models \forall x \, (\varphi(x, c) \to x \neq m)$, so $T \models \neg \varphi(m, c)$. This is a contradiction.

There are countably many $a \in M$. By @thm:omty-omitting-types, applied to the $\Sigma_a$ that are partial types of $T$, the theory $T$ has a countable model $\mathfrak{N}'$ that omits each $\Sigma_a$. Its reduct to $\mathcal{L}_A(M)$ is a model of $\operatorname{Th}(\mathfrak{M}_M)$, so by @prop:mstr-diagram we can take $\mathfrak{N}$, the reduct to $\mathcal{L}_A$, with $\mathfrak{M} \preccurlyeq \mathfrak{N}$. The element $c^{\mathfrak{N}'}$ lies above $M$, so the extension is proper. If $b \in N$ and $b < a \in M$, then $b$ does not realize $\Sigma_a$, so $b \in M$.
:::

Compare @ex:omty-arithmetic-omit. There the type of a new element below the new constant $c$ is isolated, by $S(x) = c$. Here the bound $a$ is an old element, and no formula can isolate the type. @fig:omty-end-extension shows the extension.

::: figure fig:omty-end-extension {fig=f8-omty-end-extension width=0.85}
A proper elementary end extension. The old model $\mathfrak{M}$ is an initial segment of $\mathfrak{N}$. The new elements, among them the value of $c$, all lie above $M$. No new element falls into a gap below an old element $a$, because $\mathfrak{N}$ omits each type $\Sigma_a$.
:::

The theorem can be used again and again along the countable ordinals.

::: corollary cor:omty-omega-one-like (A model of size aleph one)
There is a model of $\mathsf{PA}$ of size $\aleph_1$ in which each element has countably many elements below it.
:::

::: proof
Let $\mathfrak{M}_0 = \mathfrak{N}$. For a countable ordinal $\alpha$, let $\mathfrak{M}_{\alpha+1}$ be a countable proper elementary end extension of $\mathfrak{M}_\alpha$ (@thm:omty-end-extension). For a limit $\lambda < \omega_1$, let $\mathfrak{M}_\lambda$ be the union of the $\mathfrak{M}_\alpha$ with $\alpha < \lambda$. It is countable by @thm:crd-union-bound. By induction on $\beta$, $\mathfrak{M}_\beta$ is an elementary end extension of $\mathfrak{M}_\alpha$ for all $\alpha < \beta$. At limits, @thm:mstr-elementary-chain gives the elementary part. An element of $\mathfrak{M}_\lambda$ below $a \in M_\alpha$ lies in some $M_\gamma$ with $\alpha \leq \gamma < \lambda$, so in $M_\alpha$ by the induction hypothesis.

Let $\mathfrak{M}$ be the union of all $\mathfrak{M}_\alpha$, $\alpha < \omega_1$. It is a model of $\mathsf{PA}$ by @thm:mstr-elementary-chain. Each step adds a new element, so $|M| \geq \aleph_1$. By @thm:crd-union-bound and @thm:crd-hessenberg, $|M| \leq \aleph_1 \cdot \aleph_0 = \aleph_1$. Each $a \in M$ lies in some $M_\alpha$, and the same argument as above shows that all elements below $a$ lie in the countable set $M_\alpha$.
:::

The upward theorem of Löwenheim and Skolem gives models of size $\aleph_1$, but in such a model an element can have uncountably many elements below it. The corollary gives a long thin model instead.

## A model in which the Gödel sentence is false

Let $G$ be the Gödel sentence $G_{\mathsf{PA}}$ of Chapter 11 of F2, with $\mathsf{Q} \vdash G \leftrightarrow \neg \mathrm{Prov}_{\mathsf{PA}}(\overline{\ulcorner G \urcorner})$ (@def:inc-provability-predicate).

::: proposition prop:omty-not-godel (A model of the negation of the Gödel sentence)
1. The theory $\mathsf{PA} \cup \{\neg G\}$ has a countable model.
2. Each model of $\mathsf{PA} \cup \{\neg G\}$ is nonstandard.
3. In each model $\mathfrak{M}$ of $\mathsf{PA} \cup \{\neg G\}$ some $c$ has $\mathfrak{M} \models \mathrm{Prf}_{\mathsf{PA}}[c, \ulcorner G \urcorner]$, and each such $c$ is nonstandard.
:::

::: proof
1. The structure $\mathfrak{N}$ is a model of $\mathsf{PA}$, so $\mathsf{PA}$ is consistent by @cor:fnd-consistent-if-model. By part 1 of @thm:inc-first, $\mathsf{PA} \nvdash G$. So $\mathsf{PA} \cup \{\neg G\}$ is consistent, and it has a model by @cor:henk-strong-completeness. Its models are infinite, so @thm:mstr-downward gives a countable one.
2. By part 1 of @thm:inc-first, $\mathfrak{N} \models G$. So a model of $\neg G$ is not isomorphic to $\mathfrak{N}$, and it is nonstandard by part 3 of @prop:pa-standard-initial.
3. The theory $\mathsf{PA}$ proves the axioms of $\mathsf{Q}$, so $\mathfrak{M}$ satisfies them and $\neg G$, so $\mathfrak{M} \models \exists x \, \mathrm{Prf}_{\mathsf{PA}}(x, \overline{\ulcorner G \urcorner})$. Let $c$ be a witness. Since $\mathsf{PA} \nvdash G$, the second fact after @def:inc-provability-predicate gives $\mathsf{Q} \vdash \neg \mathrm{Prf}_{\mathsf{PA}}(\bar{n}, \overline{\ulcorner G \urcorner})$ for each $n \in \mathbb{N}$. So $c$ is not the value of a numeral.
:::

Part 3 answers item 2 of @chk:inc-road. The element $c$ "codes a proof of $G$" only inside $\mathfrak{M}$. It satisfies the formula that, in $\mathfrak{N}$, says "is the code of a derivation". But $c$ is nonstandard, so it does not code a finite derivation, and $\mathsf{PA}$ does not prove $G$.

In the words of this chapter, let $T = \mathsf{PA} \cup \{\neg G\}$ and $\Sigma(x) = \{x \neq \bar{n} : n \in \mathbb{N}\}$. The formula $\mathrm{Prf}_{\mathsf{PA}}(x, \overline{\ulcorner G \urcorner})$ isolates $\Sigma$ over $T$. Each model of $T$ has an element that satisfies this formula, and this element realizes $\Sigma$. This is part 2 again.

::: check chk:omty-arithmetic

1. Is a proper elementary end extension of $\mathfrak{N}$ the same thing as a nonstandard model of true arithmetic?
2. In the proof of @thm:omty-end-extension, why is $\Sigma_a$ not a partial type of $T$ when $a$ is standard?
3. Is the model of @cor:omty-omega-one-like an end extension of each $\mathfrak{M}_\alpha$?
:::
