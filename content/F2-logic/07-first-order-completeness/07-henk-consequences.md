---
title: What completeness gives and does not give
---

The completeness theorem says that each consequence has a derivation. This section draws two conclusions about programs, one positive and one negative, and then compares the theorem with the incompleteness theorem of Chapter 11.

## Listing the valid sentences

Let $\mathcal{L}$ be a finite language. A derivation is a finite tree of formulas, so it can be written as a string of symbols. The checker of Chapter 6 (@alg:fnd-eigenvariable) decides whether a given tree is a derivation, and it returns its open assumptions.

::: proposition prop:henk-listable (The valid sentences can be listed)
Let $\mathcal{L}$ be a finite language. There is a program that runs forever and prints sentences of $\mathcal{L}$, such that the sentences it prints are exactly the valid sentences of $\mathcal{L}$.
:::

::: proof
The program (@fig:henk-listing) goes through all strings over the symbols of $\mathcal{L}$, the logical symbols and the symbols that write trees, in order of length, and the strings of one length in a fixed order. The variables are $v_0, v_1, \dots$, and we write $v_i$ with the digits of $i$, so that the set of symbols is finite. For each string, the program tests whether it writes a tree of formulas, and then runs the checker on the tree. When the tree is a derivation with no open assumptions and its conclusion is a sentence, the program prints the conclusion. Each printed sentence $\sigma$ has $\vdash \sigma$, so it is valid by soundness. Conversely, let $\sigma$ be valid. By @cor:henk-strong-completeness, $\vdash \sigma$, so a derivation $D$ of $\sigma$ with no open assumptions exists. The string of $D$ comes at some point of the order, and then the program prints $\sigma$.
:::

::: figure fig:henk-listing {fig=f2-henk-listing width=0.95}
The program of @prop:henk-listable. Strings come in from the left in a fixed order. The checker of Chapter 6 rejects each string that is not a derivation with no open assumptions, and the program prints the conclusion of each one that is. A valid sentence is printed after a finite time, which no bound fixes in advance. For a sentence that is not valid, the program never says so.
:::

The same proof works for a theory $T$ whose axioms a program can list: at stage $n$, check the first $n$ strings, with the first $n$ axioms as allowed open assumptions. The program prints exactly the sentences $\sigma$ with $T \models \sigma$. In the words of computability theory, the set of consequences of $T$ is *computably enumerable*. F5 Computability gives this notion its exact form.

## Validity is not decidable

To decide validity, a program must stop on each sentence with the answer yes or no. The program of @prop:henk-listable stops with yes on the valid sentences, but it gives no answer on the others. A second program could search for a countermodel among the finite structures, which can be listed and checked with @alg:fol-eval. But some sentences that are not valid are true in each finite structure. Let
$$ \sigma = \forall x \, \forall y \, (f(x) = f(y) \to x = y) \to \forall y \, \exists x \, (f(x) = y) . $$
In a finite structure, an injective function from the universe to itself is surjective, so $\sigma$ is true. In $\mathbb{N}$ with $f$ the map $n \mapsto n + 1$, $\sigma$ is false, since $0$ is not a value. So $\sigma$ is not valid, but no derivation of $\sigma$ and no finite countermodel exists. Both searches run forever on $\sigma$.

This is not a defect of the two searches. Alonzo Church proved that no program decides the validity of first-order sentences [@church1936], and Alan Turing proved it independently with his machines [@turing1937]. The result holds for suitable finite languages, and we state it here without proof.

::: theorem thm:henk-church (Church's theorem, stated)
There is a finite language $\mathcal{L}$ such that no program decides, for each sentence $\sigma$ of $\mathcal{L}$, whether $\sigma$ is valid.
:::

The proof needs an exact definition of a program, and F5 Computability gives it with the proof. With @prop:henk-listable the theorem shows that the sentences that are *not* valid cannot be listed by a program. If they could, we would run both lists side by side until $\sigma$ appears in one of them, and this would decide validity. So the completeness theorem gives a proof for each valid sentence, but it gives no procedure for showing that a sentence is not valid. Propositional logic is different. There a truth table decides each formula, and the search for a derivation can always stop.

## Completeness and incompleteness

Chapter 11 proves Gödel's incompleteness theorem: for each consistent theory $T$ that a program can list and that contains a small part of arithmetic, there is a sentence $\sigma$ with $T \nvdash \sigma$ and $T \nvdash \neg \sigma$. The two theorems have the same author and similar names, and they do not conflict.

The completeness theorem is about the logic. It says that $\vdash$ and $\models$ are the same relation, for each theory. The incompleteness theorem is about certain theories. It says that such a theory does not decide each sentence. With completeness, $T \nvdash \sigma$ means that $T \cup \{\neg \sigma\}$ has a model, and $T \nvdash \neg \sigma$ means that $T \cup \{\sigma\}$ has a model. So $\sigma$ is true in some models of $T$ and false in others. The structure $\mathbb{N}$ is one of the models, and it makes $\sigma$ or $\neg \sigma$ true. So one of the two is a sentence that is true in $\mathbb{N}$ and not derivable from $T$. The other models are the nonstandard models of Chapter 10, and completeness is what forces them to exist.

Compactness is the other main consequence of the completeness theorem. A derivation has finitely many open assumptions. So if a theory is inconsistent, some finite part of it is inconsistent. By @cor:henk-strong-completeness, if each finite part of a theory has a model, then the theory has a model. Chapter 8 proves this compactness theorem and draws its consequences for the sizes of models.

::: check chk:henk-consequences
1. Why does the program of @prop:henk-listable need the order "by length, then in a fixed order", and not the order "all strings that start with $\forall$ first"?
2. Is the sentence $\forall x \, \forall y \, (f(x) = f(y) \to x = y) \to \exists x \, (x = x)$ valid? Would the program of @prop:henk-listable print it?
3. A theory $T$ that a program can list decides each sentence: for each $\sigma$, $T \vdash \sigma$ or $T \vdash \neg \sigma$. Describe a program that decides, for each sentence $\sigma$, whether $T \vdash \sigma$, when $T$ is consistent.
:::
