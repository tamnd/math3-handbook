---
title: Exercises
---

::: exercise exr:henk-closed-terms {level=1}
Count the closed terms of depth at most $2$ in each language, and list those of depth at most $1$.

1. $\{c, f\}$ with a constant symbol $c$ and a unary function symbol $f$.
2. $\{a, b, g\}$ with two constant symbols and a binary function symbol $g$.
3. $\{f, P\}$ with a unary function symbol and a unary relation symbol. What is the witness of $\exists x \, P(x)$ in the stage $\mathcal{L}_1$, and which closed terms does $\mathcal{L}_1$ have?
:::

::: exercise exr:henk-two-constants {level=1}
Let $\mathcal{L}' = \{a, b, f\}$ with constant symbols $a$ and $b$ and a unary function symbol $f$, and let $T = \{f(a) = b\}$. Describe the classes of $\sim_T$ and the function $f^{\mathfrak{A}_T}$. Is $\mathfrak{A}_T$ a model of $T$? Use a model of $T$ and soundness to show that $T \nvdash a = b$.
:::

::: exercise exr:henk-two-derivations {level=1}
Give derivations of $\neg (\alpha \to \beta) \vdash \alpha$ and $\neg (\alpha \to \beta), \beta \vdash \bot$ in the rules of Chapter 3. Which of them uses RAA?
:::

::: exercise exr:henk-not-model {level=1}
In the language $\{c, P\}$, find the term model of $T = \{\exists x \, P(x), \neg P(c)\}$. Show that it is not a model of $T$. Which step of the plan of @sec:henk-statement was skipped?
:::

::: exercise exr:henk-witness-tree {level=2}
Write out the derivation of $\chi \vdash \bot$ in the proof of @lem:henk-one-witness for $\varphi = P(x)$ and $\chi = \forall y \, \neg (\exists x \, P(x) \to P(y))$, as a tree. Mark the step of ${\exists}\mathrm{E}$ and check its condition.
:::

::: exercise exr:henk-numerals {level=2}
Let $\mathcal{L}' = \{0, S\}$ with a constant symbol $0$ and a unary function symbol $S$. Show that the term model of the empty theory is isomorphic to $(\mathbb{N}, 0, n \mapsto n + 1)$. Then find a sentence of $\mathcal{L}'$ that is true in $\mathbb{N}$ and false in the term model of the theory $\{S(S(0)) = 0\}$.
:::

::: exercise exr:henk-witness-semantic {level=2}
Let $\mathfrak{B}$ be a model of a theory $T$ in $\mathcal{L}$. Show that $\mathfrak{B}$ can be expanded to a structure $\mathfrak{B}^{+}$ for $\mathcal{L}^{+}$ that is a model of $T \cup W$. Define the interpretations of the witnesses stage by stage. Where does the proof make choices? Why does this argument not prove @thm:henk-witness-conservative for a theory of which we do not yet know a model?
:::

::: exercise exr:henk-no-witness {level=2}
In the language $\{c, P\}$, let $\mathfrak{B}$ have the universe $\{0, 1\}$ with $c^{\mathfrak{B}} = 0$ and $P^{\mathfrak{B}} = \{1\}$, and let $T^{*}$ be the set of sentences true in $\mathfrak{B}$. Show that $T^{*}$ is a maximal consistent theory, that $\exists x \, P(x) \in T^{*}$, and that $P(t) \notin T^{*}$ for each closed term $t$. So $T^{*}$ is not a Henkin theory.
:::

::: exercise exr:henk-equational {level=2}
Let $E$ be a set of closed equations in a language with at least one constant symbol and no relation symbols. Show that the term model $\mathfrak{A}_E$ is a model of $E$. Conclude, without the completeness theorem, that $E \models t = u$ implies $E \vdash t = u$ for closed terms $t$ and $u$. Why does this argument fail for the sentence $\forall x \, (f(x) = x)$ in place of a closed equation?
:::

::: exercise exr:henk-compute {level=2 compute=true}
With `Closure` of examples/F2/termmodel, compute the classes for $E = \{f^3(c) = c, f^5(c) = c\}$ at depth $5$, and for $E = \{g(a, b) = a, g(a, a) = b\}$ with a binary $g$ at the depths $1$ and $3$. Why does the first call fail at depth $3$? Then write a function that takes $E$ and two closed terms $t$ and $u$, takes $d$ as the largest depth of these terms, and decides whether $E \vdash t = u$ by @prop:henk-closure-correct. For a negative answer, let it return the structure of `Structure` and check with `Value` of examples/F2/fol that the structure is a model of $E$ in which $t = u$ is false.
:::

::: exercise exr:henk-truth-lemma-fails {level=3}
Let $T^{*}$ be the theory of @exr:henk-no-witness. Describe the term model $\mathfrak{A}_{T^{*}}$, and find the case of the proof of @thm:henk-truth-lemma that fails for it. Find a sentence $\sigma$ with $\sigma \in T^{*}$ and $\mathfrak{A}_{T^{*}} \not\models \sigma$, and a sentence $\tau$ with $\tau \notin T^{*}$ and $\mathfrak{A}_{T^{*}} \models \tau$.
:::

::: exercise exr:henk-compactness {level=3}
Let $\mathcal{L}$ be countable.

1. Prove that a theory is consistent if each of its finite subsets is consistent.
2. Use @cor:henk-strong-completeness to prove the compactness theorem: if each finite subset of a theory $T$ has a model, then $T$ has a model.
3. A theory $T$ has a model with at least $n$ elements for each $n$. Show that $T$ has an infinite model. Use the sentences $\lambda_n$ of @prop:fol-at-least-n.
:::

::: exercise exr:henk-no-equality {level=3}
Let the formulas have no equality symbol, and let the rules be those of Chapter 6 without ${=}\mathrm{I}$ and ${=}\mathrm{E}$. Prove the model existence theorem for this calculus with a term model whose universe is the set of closed terms itself, with no quotient. Which steps of this chapter become shorter? Show that the universe of this term model is always infinite, even for the theory $\{\forall x \, \forall y \, (P(x) \leftrightarrow P(y))\}$ in $\{P\}$, which has a model with one element. Why can no sentence without equality say that a structure has at most one element?
:::

::: exercise exr:henk-free-variables {level=3}
For a set $\Gamma$ of formulas, $\Gamma \models \varphi$ means that each structure and assignment that satisfy each formula of $\Gamma$ satisfy $\varphi$. Prove that $\Gamma \models \varphi$ implies $\Gamma \vdash \varphi$, for a countable language. Replace each variable $x$ that is free in $\Gamma$ or $\varphi$ by a new constant $c_x$, apply @thm:henk-completeness, and return with @cor:henk-new-constant.
:::

::: exercise exr:henk-henkin {level=4 source=henkin1949}
Read the proof of [@henkin1949] and compare its construction of witnesses with @def:henk-witness. Then prove the following variant. Add to $\mathcal{L}$ a list $d_0, d_1, d_2, \dots$ of new constants, and list the sentences $\sigma_0, \sigma_1, \dots$ of the larger language. Build $T_{n + 1}$ from $T_n$ as in @thm:henk-lindenbaum. In addition, when $\sigma_n = \exists x \, \varphi$ is added, also add $\varphi[d_k/x]$ for the first $d_k$ that occurs neither in $T_n$ nor in $\varphi$. Show that such a $d_k$ exists when $T_0$ is in $\mathcal{L}$, that each $T_n$ is consistent, and that the union is a maximal consistent Henkin theory.
:::

::: exercise exr:henk-godel {level=4 source=godel1930}
The proof of [@godel1930] works with formulas in prenex form. Prove the following case in that style. Let $\sigma = \forall x \, \exists y \, \varphi(x, y)$, where $\varphi$ has no quantifiers, no function symbols and no equality symbol, in a language with relation symbols and one constant $c$, and write $t_0 = c$. Suppose that for each $n$ the quantifier-free sentence $\varphi(t_0, t_1) \wedge \varphi(t_1, t_2) \wedge \cdots \wedge \varphi(t_{n - 1}, t_n)$ is satisfiable, where $t_1, t_2, \dots$ are new constants. Show that $\sigma$ has a model, with the compactness theorem of Chapter 4 (@thm:psc-compactness), with the atomic sentences read as propositional variables, and with the universe $\{t_0, t_1, t_2, \dots\}$. Read the paper for the general case.
:::

::: exercise exr:henk-hintikka {level=4 source=smullyan1968}
Let $\mathcal{L}'$ be a language with at least one constant symbol and no equality symbol. A set $H$ of sentences of $\mathcal{L}'$ is a *Hintikka set* if it has the following properties. $\bot \notin H$, and no atomic sentence lies in $H$ together with its negation. If $\neg \neg \sigma \in H$, then $\sigma \in H$. If $\sigma \wedge \tau \in H$, then $\sigma \in H$ and $\tau \in H$, and if $\neg (\sigma \wedge \tau) \in H$, then $\neg \sigma \in H$ or $\neg \tau \in H$. If $\sigma \vee \tau \in H$, then $\sigma \in H$ or $\tau \in H$, and if $\neg (\sigma \vee \tau) \in H$, then $\neg \sigma \in H$ and $\neg \tau \in H$. If $\sigma \to \tau \in H$, then $\neg \sigma \in H$ or $\tau \in H$, and if $\neg (\sigma \to \tau) \in H$, then $\sigma \in H$ and $\neg \tau \in H$. If $\exists x \, \varphi \in H$, then $\varphi[t/x] \in H$ for some closed term $t$, and if $\neg \forall x \, \varphi \in H$, then $\neg \varphi[t/x] \in H$ for some closed term $t$. If $\forall x \, \varphi \in H$, then $\varphi[t/x] \in H$ for each closed term $t$, and if $\neg \exists x \, \varphi \in H$, then $\neg \varphi[t/x] \in H$ for each closed term $t$. Prove Hintikka's lemma, as in [@smullyan1968]: each Hintikka set has a model whose universe is the set of closed terms. Compare with @thm:henk-truth-lemma: which properties of a maximal consistent Henkin theory does the proof of the truth lemma use, and which of them does a Hintikka set lack?
:::
