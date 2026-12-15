---
title: Henkin witnesses
---

In a proof in F1, a statement "there is an $x$ with $P(x)$" is used by naming such an element: "let $c$ be such that $P(c)$". The rule ${\exists}\mathrm{E}$ of Chapter 6 is the formal form of this move inside one derivation. In this section we make the move once and for all, for the whole theory. Each sentence $\exists x \, \varphi$ gets its own new constant, and an axiom says that the constant is an example if there is one.

## The witness language

When we add constants for the sentences of $\mathcal{L}$, the new language has new sentences $\exists x \, \varphi$ that mention the new constants, and they need witnesses too. So the constants are added in stages, and @fig:henk-witness-chain shows the chain of languages.

::: definition def:henk-witness (Witness language and witness axioms)
Let $\mathcal{L}$ be a language. Define languages $\mathcal{L}_0 \subseteq \mathcal{L}_1 \subseteq \mathcal{L}_2 \subseteq \cdots$ by recursion. Let $\mathcal{L}_0 = \mathcal{L}$. For each sentence $\sigma$ of $\mathcal{L}_n$ of the form $\exists x \, \varphi$ that is not a sentence of $\mathcal{L}_{n - 1}$ (for $n \geq 1$), take a new constant symbol $c_\sigma$, and let $\mathcal{L}_{n + 1}$ be $\mathcal{L}_n$ with all these constants added. The *witness language* is the union $\mathcal{L}^{+} = \mathcal{L}_0 \cup \mathcal{L}_1 \cup \mathcal{L}_2 \cup \cdots$. For a sentence $\sigma = \exists x \, \varphi$ of $\mathcal{L}^{+}$, the constant $c_\sigma$ is the **Henkin witness** of $\sigma$, and the sentence
$$ \exists x \, \varphi \to \varphi[c_\sigma/x] $$
is the *witness axiom* of $\sigma$. The set of all witness axioms is $W$.
:::

Each sentence $\exists x \, \varphi$ of $\mathcal{L}^{+}$ is a string of finitely many symbols, so it is a sentence of some $\mathcal{L}_n$, and the first such $n$ gives it a witness in $\mathcal{L}_{n + 1}$. Since $\exists x \, \varphi$ is a sentence, $\varphi$ has no free variable other than $x$, and $\varphi[c_\sigma/x]$ is a sentence. A constant is substitutable for each variable, so no condition is needed.

::: figure fig:henk-witness-chain {fig=f2-henk-witness-chain width=0.95}
The chain of languages for $\mathcal{L} = \{P\}$ with one unary relation symbol. The sentences $\exists x \, P(x)$, $\exists x \, \neg P(x)$ and $\exists x \, (x = x)$ of $\mathcal{L}_0$ get the witnesses $c_1$, $c_2$ and $c_3$ in $\mathcal{L}_1$. The sentences $\exists x \, (x = c_1)$ and $\exists x \, (P(x) \wedge x \neq c_2)$ of $\mathcal{L}_1$ mention the new constants, and they get witnesses in $\mathcal{L}_2$. Each sentence of $\mathcal{L}^{+}$ gets its witness one stage after the stage of its constants.
:::

The witness axiom does not say that $\varphi[c_\sigma/x]$ is true. It says that if some element satisfies $\varphi$, then $c_\sigma$ does. In a structure in which $\exists x \, \varphi$ is true, we can interpret $c_\sigma$ by one such element, and then the axiom is true. In a structure in which $\exists x \, \varphi$ is false, the axiom is true for each value of $c_\sigma$. This gives a semantic reason for the next theorem: each model of $T$ becomes a model of $T \cup W$ when we interpret the witnesses well (@exr:henk-witness-semantic). But we cannot use models to prove the completeness theorem, since the existence of models is what we want to prove. The proof must be syntactic.

## A new constant acts as a variable

A constant that occurs nowhere in the assumptions carries no information, so it behaves like a variable. The next lemma makes this exact.

::: lemma lem:henk-new-constant (A new constant acts as a variable)
Let $D$ be a first-order derivation in a language with a constant symbol $c$, and let $y$ be a variable that does not occur in $D$. Replace each occurrence of $c$ in $D$ by $y$. The result $D'$ is a derivation, and its conclusion and open assumptions are those of $D$ with $c$ replaced by $y$.
:::

::: proof
Write $\psi'$ for $\psi$ with $c$ replaced by $y$, and $t'$ for the same operation on a term $t$. Each formula $\psi$ of $D$ has no occurrence of $y$. Each variable $x$ of $D$ is not $y$, so $(\psi[t/x])' = \psi'[t'/x]$, by induction on $\psi$. We use induction on derivations (@lem:pnd-induction-derivations) and check that each step of $D$ becomes a step of the same rule. The rules of Chapter 3 have no conditions on terms, and their discharges do not change. For ${\forall}\mathrm{E}$ and ${\exists}\mathrm{I}$ with a term $t$ substitutable for $x$ in $\varphi$, the step becomes the same rule with the term $t'$ in $\varphi'$. The new variable $y$ of $t'$ is substitutable, since no quantifier of $D$ binds $y$. The same holds for ${=}\mathrm{E}$. For ${\forall}\mathrm{I}$ and ${\exists}\mathrm{E}$ on $x$, the free variables of $\gamma'$ are those of $\gamma$, with $y$ added if $c$ occurs in $\gamma$. Since $x \neq y$, $x$ is free in $\gamma'$ only if it is free in $\gamma$, so the eigenvariable conditions still hold.
:::

::: corollary cor:henk-new-constant (Constants that the assumptions do not mention)
Let $\Gamma$ be a set of formulas and $\varphi$ a formula.

1. If $\Gamma \vdash \varphi$, the constant $c$ does not occur in $\Gamma$, and the variable $y$ does not occur in $\varphi$, then $\Gamma \vdash \varphi[y/c]$, where $\varphi[y/c]$ is $\varphi$ with each $c$ replaced by $y$.
2. Let $\mathcal{L}'$ be $\mathcal{L}$ with new constant symbols added. If $\Gamma$ and $\varphi$ are in $\mathcal{L}$ and a derivation in $\mathcal{L}'$ gives $\Gamma \vdash \varphi$, then a derivation in $\mathcal{L}$ gives $\Gamma \vdash \varphi$.
:::

::: proof
1. Let $D$ derive $\varphi$ from $\Gamma$, and let $z$ be a variable that occurs neither in $D$ nor in $\varphi$. By @lem:henk-new-constant, $D$ with $c$ replaced by $z$ derives $\varphi[z/c]$ from the same assumptions, since $c$ is not in them. The variable $z$ is not free in those assumptions, so ${\forall}\mathrm{I}$ gives $\forall z \, \varphi[z/c]$. Then ${\forall}\mathrm{E}$ with the term $y$ gives $\varphi[z/c][y/z] = \varphi[y/c]$. The term $y$ is substitutable, since $y$ does not occur in $\varphi$.
2. A derivation $D$ in $\mathcal{L}'$ uses finitely many new constants. Replace them one at a time by variables that do not occur in the current derivation. By @lem:henk-new-constant each result is a derivation. The open assumptions and the conclusion do not change, since they are in $\mathcal{L}$. The last result is a derivation in $\mathcal{L}$.
:::

By part 2, a theory $T$ in $\mathcal{L}$ derives the same sentences of $\mathcal{L}$ when we view it as a theory in a larger language with new constants. In particular, $T$ is consistent in $\mathcal{L}$ exactly when it is consistent in $\mathcal{L}^{+}$, and we need not say in which language a derivation of $\bot$ is.

## Witnesses keep consistency

The next lemma adds one witness axiom. Its proof is the formal form of the argument "if $\exists x \, \varphi$ holds, let $c$ be such that $\varphi(c)$; nothing about $c$ is known except this, so no contradiction can arise".

::: lemma lem:henk-one-witness (One witness axiom)
Let $S$ be a consistent set of sentences, let $\exists x \, \varphi$ be a sentence, and let $c$ be a constant symbol that occurs neither in $S$ nor in $\varphi$. Then $S \cup \{\exists x \, \varphi \to \varphi[c/x]\}$ is consistent.
:::

::: proof
Suppose that $S \cup \{\exists x \, \varphi \to \varphi[c/x]\} \vdash \bot$. By ${\to}\mathrm{I}$, $S \vdash \neg (\exists x \, \varphi \to \varphi[c/x])$. Let $y$ be a variable that does not occur in $\varphi$. By part 1 of @cor:henk-new-constant, $S \vdash \neg (\exists x \, \varphi \to \varphi[y/x])$, since $c$ is not in $\varphi$. The variable $y$ is not free in the sentences of $S$, so ${\forall}\mathrm{I}$ gives $S \vdash \chi$ for the sentence
$$ \chi = \forall y \, \neg (\exists x \, \varphi \to \varphi[y/x]) . $$
We show $\chi \vdash \bot$, so that $S \vdash \bot$, which is false. Two short derivations from Chapter 3 give $\neg (\alpha \to \beta) \vdash \alpha$ and $\neg (\alpha \to \beta), \beta \vdash \bot$ for all formulas $\alpha$ and $\beta$ (@exr:henk-two-derivations). From $\chi$, ${\forall}\mathrm{E}$ with the term $y$ gives $\neg (\exists x \, \varphi \to \varphi[y/x])$, and the first derivation gives $\exists x \, \varphi$. Now use ${\exists}\mathrm{E}$ on $\exists x \, \varphi$ with the assumption $[\varphi]^1$. From $\chi$, ${\forall}\mathrm{E}$ with the term $x$ gives $\neg (\exists x \, \varphi \to \varphi)$. The term $x$ is substitutable for $y$, since $y$ occurs only where $x$ was free in $\varphi$. With $[\varphi]^1$ the second derivation gives $\bot$. The step ${\exists}\mathrm{E}^1$ concludes $\bot$. Its condition holds, since $x$ is not free in $\bot$ or in the sentence $\chi$.
:::

::: theorem thm:henk-witness-conservative (Witnesses keep consistency)
Let $T$ be a consistent theory in $\mathcal{L}$. Then $T \cup W$ is a consistent theory in $\mathcal{L}^{+}$. Moreover, for each sentence $\sigma$ of $\mathcal{L}$, $T \cup W \vdash \sigma$ if and only if $T \vdash \sigma$.
:::

::: proof
If $T \cup W \vdash \bot$, then some finite set $T \cup \{w_1, \dots, w_k\}$ with $w_i \in W$ derives $\bot$. List the $w_i$ so that the stages of their constants do not decrease: if $w_i$ is the axiom of a sentence of $\mathcal{L}_n$ that is not in $\mathcal{L}_{n - 1}$, its constant $c_i$ is new in $\mathcal{L}_{n + 1}$. Then $c_j$ does not occur in $T$, which is in $\mathcal{L}$. It does not occur in $w_i$ for $i < j$, since $w_i$ is in $\mathcal{L}_{m + 1}$ for some $m \leq n$ and $c_i \neq c_j$. Nor does it occur in the formula $\varphi_j$ of $w_j$, which is in $\mathcal{L}_n$. By @lem:henk-one-witness and induction on $j$, each $T \cup \{w_1, \dots, w_j\}$ is consistent. The case $j = k$ contradicts the choice of the $w_i$. Here $T$ is consistent in $\mathcal{L}^{+}$ at the start by part 2 of @cor:henk-new-constant.

For the second claim, $T \vdash \sigma$ gives $T \cup W \vdash \sigma$ by weakening. Conversely, suppose $T \cup W \vdash \sigma$ and $T \nvdash \sigma$. Then $T \cup \{\neg \sigma\}$ is a consistent theory in $\mathcal{L}$, so $T \cup \{\neg \sigma\} \cup W$ is consistent by the first claim. But it derives $\sigma$ and $\neg \sigma$, which is a contradiction.
:::

The second claim says that the witness axioms are *conservative* over $T$: they let $T$ prove new things about the new constants, and nothing new about the old symbols.

::: check chk:henk-witnesses
1. In the language $\{P\}$, which stage first contains the witness of $\exists x \, (x = c_{\exists x \, P(x)})$? Which stage first contains the witness of $\exists x \, \exists y \, (x \neq y)$?
2. Why does @lem:henk-one-witness fail if $c$ occurs in $S$? Take $S = \{\neg P(c), \exists x \, P(x)\}$.
3. In the proof of @lem:henk-one-witness, why must $y$ not occur in $\varphi$? Try $\varphi = \exists y \, (x \neq y)$ with $y$ in place of a new variable.
:::
