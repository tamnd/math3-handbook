---
title: The completeness theorem
---

We now read an assignment off a maximal consistent set, and we prove that it makes exactly the formulas of the set true. With Lindenbaum's lemma this proves that each consistent set is satisfiable, and completeness follows by @prop:psc-completeness-form.

## The truth lemma

Let $\Gamma^*$ be a maximal consistent set. Define the assignment $v$ on all variables by
$$ v(p) = \begin{cases} 1 & \text{if } p \in \Gamma^*, \\ 0 & \text{if } p \notin \Gamma^*. \end{cases} $$
The definition looks only at the variables. The next lemma says that the formulas follow.

::: lemma lem:psc-truth-lemma (Truth lemma)
Let $\Gamma^*$ be a maximal consistent set and $v$ the assignment above. For each formula $\varphi$: $\overline{v}(\varphi) = 1$ if and only if $\varphi \in \Gamma^*$.
:::

::: proof
By induction on formulas (@thm:plf-induction-formulas). As in @sec:psc-soundness, $\neg \psi$ stands for $\psi \to \bot$ and $\psi \leftrightarrow \chi$ for a conjunction of two implications, so we treat variables, $\bot$, $\wedge$, $\vee$ and $\to$. We use the parts of @prop:psc-maximal-properties.

1. For a variable $p$, the claim is the definition of $v$.
2. $\overline{v}(\bot) = 0$, and $\bot \notin \Gamma^*$ by part 2.
3. $\overline{v}(\psi \wedge \chi) = 1$ if and only if $\overline{v}(\psi) = 1$ and $\overline{v}(\chi) = 1$. By the hypothesis of the induction this holds if and only if $\psi \in \Gamma^*$ and $\chi \in \Gamma^*$, which by part 4 holds if and only if $\psi \wedge \chi \in \Gamma^*$.
4. $\overline{v}(\psi \vee \chi) = 1$ if and only if $\overline{v}(\psi) = 1$ or $\overline{v}(\chi) = 1$, if and only if $\psi \in \Gamma^*$ or $\chi \in \Gamma^*$, if and only if $\psi \vee \chi \in \Gamma^*$ by part 5.
5. $\overline{v}(\psi \to \chi) = 1$ if and only if $\overline{v}(\psi) = 0$ or $\overline{v}(\chi) = 1$, if and only if $\psi \notin \Gamma^*$ or $\chi \in \Gamma^*$, if and only if $\psi \to \chi \in \Gamma^*$ by part 6.
:::

::: lean lem:psc-truth-lemma
:::

The truth lemma is the place where derivations and truth meet. Each part of @prop:psc-maximal-properties was proved with the rules of one connective, and each case of the induction uses the truth table of the same connective. @fig:psc-truth-lemma follows the induction on one formula.

::: figure fig:psc-truth-lemma {fig=f2-psc-truth-lemma width=0.8}
The truth lemma on the formation tree of $(p \wedge \neg q) \to (q \vee r)$, for a maximal consistent set $\Gamma^*$ with $p \in \Gamma^*$, $q \notin \Gamma^*$ and $r \notin \Gamma^*$. The leaves get their values from $v$. Each node above them is in $\Gamma^*$ (marked) exactly when its value is $1$, by the part of @prop:psc-maximal-properties for its connective. The root is not in $\Gamma^*$, and its value is $0$.
:::

## Completeness

::: theorem thm:psc-completeness (Completeness)
1. Each consistent set of formulas is satisfiable.
2. For each set $\Gamma$ of formulas and each formula $\varphi$: if $\Gamma \models \varphi$, then $\Gamma \vdash \varphi$.
:::

::: proof
1. Let $\Gamma$ be consistent. By Lindenbaum's lemma (@thm:psc-lindenbaum), $\Gamma \subseteq \Gamma^*$ for a maximal consistent set $\Gamma^*$. Let $v$ be the assignment defined from $\Gamma^*$. By @lem:psc-truth-lemma, $\overline{v}(\varphi) = 1$ for each $\varphi \in \Gamma^*$, and in particular for each $\varphi \in \Gamma$. So $v$ satisfies $\Gamma$.
2. This follows from part 1 by @prop:psc-consistent-iff and @prop:psc-completeness-form.
:::

::: lean thm:psc-completeness
:::

The **completeness theorem** and the soundness theorem together give the agreement that this chapter set out to prove.

::: corollary cor:psc-strong-completeness (Soundness and completeness)
For each set $\Gamma$ of formulas and each formula $\varphi$, $\Gamma \vdash \varphi$ if and only if $\Gamma \models \varphi$. A set of formulas is consistent if and only if it is satisfiable. In particular, $\vdash \varphi$ if and only if $\varphi$ is a tautology.
:::

::: proof
The first claim is @thm:psc-soundness with part 2 of @thm:psc-completeness. The second is @cor:psc-satisfiable-consistent with part 1 of @thm:psc-completeness. The last claim is the case $\Gamma = \varnothing$, since $\models \varphi$ says that $\varphi$ is a tautology.
:::

::: lean cor:psc-strong-completeness
:::

The case $\Gamma = \varnothing$ is called *weak completeness*. The form for each set $\Gamma$, even an infinite one, is *strong completeness*, and it is the form that gives compactness in @sec:psc-compactness. E. Post proved in 1921 that the provable formulas of a system of axioms for propositional logic are exactly the tautologies [@post1921].

The proof of completeness does not produce a derivation. It shows that if no derivation of $\varphi$ from $\Gamma$ exists, then a countermodel exists, and so it shows that a derivation exists without finding it. For a tautology $\varphi$ with $n$ variables, a derivation can be found by a direct construction that follows the $2^n$ rows of the table (@exr:psc-rows). There is also a crude method that always works for a finite $\Gamma$. List all derivations in order of size, and check each one with @alg:pnd-check until one derives $\varphi$ from $\Gamma$. By completeness the search ends when $\Gamma \models \varphi$.

## Deciding derivability

::: corollary cor:psc-decidable (Derivability is decidable)
There is an algorithm that decides, for a finite set $\Gamma$ of formulas and a formula $\varphi$, whether $\Gamma \vdash \varphi$.
:::

::: proof
By @cor:psc-strong-completeness, $\Gamma \vdash \varphi$ holds exactly when $\Gamma \models \varphi$. The truth table of the formulas of $\Gamma$ and $\varphi$ decides $\Gamma \models \varphi$ (@alg:plf-truth-table): check the finitely many rows on the variables of $\Gamma$ and $\varphi$.
:::

::: lean cor:psc-decidable
:::

This answers a question that Chapter 3 could not answer from the rules. A search for a derivation can run forever when no derivation exists. A search for a countermodel stops after $2^n$ rows. The two searches together decide the question, and so does the table by itself. The program `Countermodel` of @sec:psc-soundness gives the same answer faster on many inputs. In the same way, consistency of a finite set is decidable: $\Gamma$ is consistent exactly when the conjunction of its formulas is satisfiable.

The time of the table is exponential in the number of variables. No algorithm is known that decides derivability in polynomial time. The question $\vdash \varphi$ asks whether $\varphi$ is a tautology, that is, whether $\neg \varphi$ is unsatisfiable. This is the SAT problem of Chapter 2 with the answer reversed.

::: check chk:psc-completeness
1. Let $\Gamma^*$ contain $p$, $\neg q$ and $r$. Does it contain $(p \to q) \vee r$? Answer with the truth lemma and with no derivation.
2. Which part of @prop:psc-maximal-properties does the case $\to$ of the truth lemma use? Which rules of natural deduction did that part use?
3. By @cor:psc-strong-completeness, is $p \to (q \to p)$ derivable? Is $(p \to q) \to p$?
:::
