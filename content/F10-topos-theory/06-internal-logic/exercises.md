---
title: Exercises
---

::: exercise exr:intl-injective-graphs {level=1}
Let $f \colon P \to P'$ be a map of graphs. Show that $\forall x \, \forall x' \, (f(x) = f(x') \Rightarrow x = x')$ is valid exactly when $f$ is injective on vertices and on edges. Use the clauses for presheaves, without @prop:intl-mono-epi.
:::

::: exercise exr:intl-two-vertices {level=1}
Let $P$ be a graph. At which stages does $\exists x \, \exists x' \, \neg (x = x')$ hold? Express the answer at $V$ and at $E$ in terms of the vertices and edges of $P$.
:::

::: exercise exr:intl-chain-sentence {level=1}
Let $\mathbb{N}$ be the poset with an arrow $m \to n$ when $m \geq n$, and take presheaves on it.

1. Find $\Omega(n)$, and show that $\neg \forall p \colon \Omega \, (p \vee \neg p)$ is valid.
2. On the finite chain of @ex:intl-chain-double-negation, show that the same sentence holds at no stage.
:::

::: exercise exr:intl-two-quantifiers {level=1}
Write the clause of @cor:intl-site-forcing for $\forall x \colon A \; \exists y \colon B \; \phi$ at an open set $U$ of a space. Then write it for presheaves, where only maximal sieves cover.
:::

::: exercise exr:intl-double-negation {level=2}
1. Derive $\neg \neg (\phi \wedge \psi) \vdash_{\vec{x}} \neg \neg \phi \wedge \neg \neg \psi$ and the converse.
2. On the poset $\mathbb{N}$ of @exr:intl-chain-sentence, let $A(m) = \{ k \in \mathbb{N} : k < m \}$ and $B(m) = \{ k : k + 1 < m \}$, with inclusions as restrictions. Show that $\forall x \colon A \; \neg \neg (x \in B)$ is valid and that $\neg \neg \forall x \colon A \; (x \in B)$ holds at no stage.
:::

::: exercise exr:intl-de-morgan {level=2}
In $\mathsf{Sh}(\mathbb{R})$, let the sentences $\alpha$ and $\beta$ have the truth values $(0, \infty)$ and $(-\infty, 0)$. Show that $\neg (\alpha \wedge \beta)$ is valid and that $\neg \alpha \vee \neg \beta$ is not. Which law of De Morgan fails?
:::

::: exercise exr:intl-decidable-connected {level=2}
Let $X$ be a connected space, and let $\phi$ be a sentence in $\mathsf{Sh}(X)$ for which $\phi \vee \neg \phi$ is valid. Show that $\phi$ or $\neg \phi$ is valid.
:::

::: exercise exr:intl-real-equality {level=2}
In $\mathsf{Sh}(\mathbb{R})$, let $x \in R_D(\mathbb{R})$ be the function $\max(t, 0)$. Find the largest open sets on which $x = 0$, $\neg (x = 0)$ and $\neg \neg (x = 0)$ hold. On which open set does $x = 0 \vee \neg (x = 0)$ hold?
:::

::: exercise exr:intl-apart {level=2}
In $\mathsf{Sh}(X)$, let $x \in R_D(V)$ be the function $f$. Show that $\mathrm{inv}(x)$, that is, $\exists y \, (x y = 1)$, and $x < 0 \vee 0 < x$ both hold exactly on the open set $\{ f \neq 0 \}$. Conclude that $\mathrm{inv}(x) \dashv \vdash_x x < 0 \vee 0 < x$ holds in $\mathsf{Sh}(X)$.
:::

::: exercise exr:intl-epi-composite {level=2}
Prove in the internal language, with @prop:intl-mono-epi, that the composite of two epis is an epi, and that $g f$ an epi makes $g$ an epi. Do not use Chapter 5.
:::

::: exercise exr:intl-least-number {level=2}
Suppose that in a topos with a natural numbers object the sentence
$$ \forall S \colon PN \; \big( \exists n \, (n \in S) \Rightarrow \exists m \, ( m \in S \wedge \forall k \, (k \in S \Rightarrow m \leq k) ) \big) $$
is valid. Show that the topos is Boolean. You may use the valid sequents $\top \vdash_n n = 0 \vee \neg (n = 0)$, $m \leq 0 \vdash_m m = 0$ and $0 = 1 \vdash \bot$. Hint: take $S = \{ n \mid n = 1 \vee p \}$.
:::

::: exercise exr:intl-units {level=2}
In $\mathsf{Sh}(\mathbb{R})$, let $G \subseteq R_D$ be the subsheaf of invertible elements, so that $G(V) = C(V, \mathbb{R} \setminus \{ 0 \})$. Find the open set on which $\exists y \colon G \; (y y = x)$ holds for $x \in G(V)$. Show that $\forall x \colon G \; (\exists y \, (y y = x) \vee \exists y \, (y y = - x))$ is valid. Compare with @ex:intl-square-roots.
:::

::: exercise exr:intl-inhabited {level=2}
Derive $\exists y \, (y \in u) \vdash_{u \colon PB} \neg \forall y \, \neg (y \in u)$. In $\mathsf{Sh}(\mathbb{R})$ with $B = 1$, find an element $u$ of $P1$ at the stage $\mathbb{R}$ at which the converse fails.
:::

::: exercise exr:intl-unique-choice-top {level=3}
The category $\mathsf{Top}$ of spaces has products and subspaces, so we can speak of relations. Let $\mathbb{R}_d$ be $\mathbb{R}$ with the discrete topology, and let $R \subseteq \mathbb{R} \times \mathbb{R}_d$ be the diagonal, with the subspace topology.

1. Show that $R$ is discrete and that the projection $R \to \mathbb{R}$ is a continuous bijection.
2. Show that this projection is a mono and an epi in $\mathsf{Top}$ and not an isomorphism.
3. Show that no continuous $f \colon \mathbb{R} \to \mathbb{R}_d$ has the graph $R$, though each $x$ has exactly one partner. Which step of the proof of @thm:intl-unique-choice fails?
:::

::: exercise exr:intl-tree-functions {level=3}
Let $\mathcal{C}$ be a small category, and in $\mathsf{PSh}(\mathcal{C})$ let $N = \Delta \mathbb{N}$ and $2 = \Delta \{ 0, 1 \}$.

1. Show that $2^N$ is the constant presheaf with the value $\{ 0, 1 \}^{\mathbb{N}}$.
2. Show that the sentence $\forall \alpha \colon 2^N \; ( \exists n \, (\alpha(n) = 1) \vee \forall n \, (\alpha(n) = 0) )$ is valid.
3. For the tree of @ex:intl-tree, conclude that this sentence is valid in a topos that is not Boolean.
:::

::: exercise exr:intl-countable-choice {level=3}
Let $\mathcal{C}$ be a small category, and let $N = \Delta \mathbb{N}$ in $\mathsf{PSh}(\mathcal{C})$. Show that $X^N(c) \cong X(c)^{\mathbb{N}}$, naturally in $c$. Conclude that $e^N$ is an epi for each epi $e$, so that countable choice holds in $\mathsf{PSh}(\mathcal{C})$. Compare with @ex:intl-countable-choice.
:::

::: exercise exr:intl-lean-diaconescu {level=3 lean=true}
In Lean, without Mathlib, prove `theorem em_of_choice (p : Prop) : p ∨ ¬p` from `Classical.choose`, by the proof of @thm:intl-diaconescu. Use the predicates `fun b => b = false ∨ p` and `fun b => b = true ∨ p` on `Bool`. Then run `#print axioms em_of_choice`.
:::

::: exercise exr:intl-group-iac {level=4 source=barrwells1985}
Let $G$ be a group, and take $G$-sets as presheaves on $G$.

1. Show that $Y^A$ is the set of all functions $A \to Y$, with an action of $G$ by conjugation.
2. Show that $e^A$ is composition with $e$, and that it is surjective when $e$ is surjective. Use the axiom of choice in $\mathsf{Set}$.
3. Conclude that $G$-sets satisfy the internal axiom of choice, and that the external axiom fails for $G \neq 1$.
:::

## Talk about it

1. *Teach it.* Explain to a friend why "$x = 0$ or $x$ is invertible" fails for the function $x$ on the line, though it holds at each point.
2. A proof in the internal language is shorter than the same proof by stages. What does the proof by stages show that the short proof hides?
3. Which theorems of your first course in analysis use excluded middle? Pick one and test it in $\mathsf{Sh}(\mathbb{R})$.
4. In sets, is choice a law of logic or an axiom about sets? How does the theorem of Diaconescu change your answer?
5. Project: extend `examples/F10/forcing` with a sheaf of functions on a finite space, and test the three forms of the field axiom.
