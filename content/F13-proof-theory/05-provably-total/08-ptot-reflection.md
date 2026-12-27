---
title: Is a proof a guarantee?
---

Suppose that $\mathsf{PA}$ proves that a certain program stops. Does it stop? We answered this at the end of the last section: yes, because the axioms of $\mathsf{PA}$ are true. But this answer was given from outside, with the set $\mathbb{N}$ in our hands. Can a theory of arithmetic say it itself? And what does it get if it is allowed to say it?

## The principle

The sentence "the program $e$ stops on the input $x$" is $\exists s \, \mathrm{Run}(e, x, s)$. All $\Sigma_1$ sentences can be written in this form, since a program can search for a witness (@lem:ptot-search). So it is enough to speak about programs.

::: definition def:ptot-reflection (Reflection principle) {lean="none: Mathlib has no arithmetization of proofs"}
Let $T$ be a theory that contains $\mathsf{PRA}$, with a primitive recursive list of axioms. The **reflection principle for a theory** $T$, here for $\Sigma_1$ sentences, is the sentence
$$ \mathrm{Rfn}_T \; = \; \forall e \, \forall x \, \forall p \; \Bigl( \mathrm{Prf}_T \bigl( p, \ulcorner \exists s \, \mathrm{Run}^\circ(\dot{e}, \dot{x}, s) \urcorner \bigr) \rightarrow \exists s \, \mathrm{Run}(e, x, s) \Bigr) . $$ {#eq:ptot-reflection}
In words: if $T$ proves that a program stops on an input, then it stops on this input.
:::

The dots mean that the numerals of $e$ and $x$ stand in the sentence, as in Chapter 1. The circle is the translation into the language of $T$.

If $e$ stops on $x$, then the implication says nothing new, since $\mathsf{PRA}$ proves by a computation that $e$ stops. It says something when $e$ does not stop: then $T$ has no proof that it does. Already one input and one program that runs in a plain loop for ever give the consistency of $T$, as we will see. $\mathrm{Rfn}_T$ says this for all programs, inputs and proofs at once. In @exr:ptot-one-program you show: $\mathsf{PA}$ proves the implication for a given program and input only if the program stops on this input.

::: example ex:ptot-bad-reflection (A theory that must not trust itself)
Let $T$ be $\mathsf{PA}$ with the axiom $\neg \mathrm{Con}_{\mathsf{PA}}$, as in @ex:ptot-unsound. $T$ is consistent, so $\mathrm{Con}_T$ is true. But $T$ proves that the search for a contradiction in $\mathsf{PA}$ stops, and it does not stop. So $\mathrm{Rfn}_T$ is false. A theory can be consistent and still give false guarantees for programs.
:::

For $\mathsf{PA}$ the principle is true. But it is more than consistency, and the example shows the reason. Here is a proof.

::: proposition prop:ptot-beyond-consistency (More than consistency) {lean="none: Mathlib has no arithmetization of proofs"}

1. $\mathsf{PRA}$ with the axiom $\mathrm{Rfn}_{\mathsf{PA}}$ proves $\mathrm{Con}_{\mathsf{PA}}$. It also proves $\mathrm{Con}_S$, where $S$ is $\mathsf{PA}$ with the axiom $\mathrm{Con}_{\mathsf{PA}}$.
2. $\mathsf{PRA}$ with the axiom $\mathrm{Con}_{\mathsf{PA}}$ does not prove $\mathrm{Rfn}_{\mathsf{PA}}$.
3. $\mathsf{PA}$ does not prove $\mathrm{Rfn}_{\mathsf{PA}}$.
:::

::: proof

1. We work in $\mathsf{PRA}$ with the principle. Let $e$ be a program that runs in a loop for ever on each input. $\mathsf{PRA}$ proves that it has no halting run, by induction on the place in the run. Suppose that $\mathsf{PA}$ proves $0 = 1$. Then it proves every sentence, and also that $e$ stops on the input 0. By reflection $e$ stops, and this is false. So $\mathrm{Con}_{\mathsf{PA}}$ holds. Now suppose that $S$ proves $0 = 1$. Then $\mathsf{PA}$ proves $\neg \mathrm{Con}_{\mathsf{PA}}$, which says that the search for a proof of $0 = 1$ in $\mathsf{PA}$ stops. By reflection it stops. So $\mathsf{PA}$ proves $0 = 1$, and we have excluded this already.
2. The axioms of $S$ are true, so $S$ is consistent. Suppose that $\mathsf{PRA}$ with $\mathrm{Con}_{\mathsf{PA}}$ proves $\mathrm{Rfn}_{\mathsf{PA}}$. By part 1 it proves $\mathrm{Con}_S$. Everything that it proves is provable in $S$, so $S$ proves $\mathrm{Con}_S$. This contradicts @thm:hilp-second.
3. If $\mathsf{PA}$ proved the principle, then it would prove $\mathrm{Con}_{\mathsf{PA}}$ by part 1. This contradicts @thm:hilp-second again.
:::

## What the principle gives

@thm:ptot-fast-total has one proof for each $\alpha$, and no proof in $\mathsf{PA}$ covers all of them. But *we* know how these proofs look. A program can write them down, one for each $\alpha$. A theory that knows this and that trusts the proofs of $\mathsf{PA}$ can draw the conclusion that $\mathsf{PA}$ cannot draw. This is how reflection works.

::: proposition prop:ptot-reflection (Reflection and descent) {lean="none: Mathlib has no theory PRA"}

1. $\mathsf{PRA}$ with the axiom $\mathrm{Rfn}_{\mathsf{PA}}$ proves that $F_{\varepsilon_0}$ is total, in the form $\forall n \, \exists i \; \operatorname{cd}(\hat{\omega}^{e_n}, n, i) = 0$.
2. $\mathsf{PRA}$ with the axiom $\mathrm{Rfn}_{\mathsf{PA}}$ proves the descent principle for each function sign $f$ (@def:onot-descent).
3. There is one function sign $f$ such that $\mathsf{PRA}$ with the descent principle for $f$ proves $\mathrm{Rfn}_{\mathsf{PA}}$.
:::

::: proof

1. *The proofs as values of a function.* Let $e$ be the program of @lem:ptot-search that walks from $(\hat{\omega}^{e_n}, n)$ until the code is 0. We look for a function sign $\pi$ such that $\mathsf{PRA}$ proves
$$ \mathrm{Prf}_{\mathsf{PA}} \bigl( \pi(n), \ulcorner \exists s \, \mathrm{Run}^\circ(\bar{e}, \dot{n}, s) \urcorner \bigr) . $$ {#eq:ptot-proof-writer}
Then the principle gives $\exists s \, \mathrm{Run}(\bar{e}, n, s)$ for all $n$, and @lem:ptot-search gives the claim.

   Let $A_0 = D$ be the formula of @eq:ptot-ends, and let $A_{j + 1}$ be the jump $A_j'$ of @eq:gent-jump. The code of $A_j$ is a primitive recursive function of $j$. The proof of @lem:gent-jump is one text with a place for the formula $A$. So there is a primitive recursive function that takes the code of $A$ and gives a proof in $\mathsf{PA}$ of
$$ \forall a \; \bigl( \mathrm{TI}(a, A') \rightarrow \mathrm{TI}(\hat{\omega}^a, A) \bigr) . $$
   Another one gives a proof of $\mathrm{TI}(\omega, A)$. $\mathsf{PRA}$ proves that the values of these functions are proofs, since a finite pattern is filled in.

   Now fix $n$ and go down from $A_{n + 2}$ to $A_0$. We begin with the proof of $\mathrm{TI}(e_0, A_{n + 2})$. From a proof of $\mathrm{TI}(e_j, A_{n + 2 - j})$ and the jump we get one of $\mathrm{TI}(e_{j + 1}, A_{n + 1 - j})$. Here $e_j$ and $e_{j + 1}$ stand for their numerals, and the proof of $\hat{\omega}^{e_j} = e_{j + 1}$ comes from @thm:hilp-provable-completeness. After $n + 2$ rounds we have a proof of $\mathrm{TI}(e_{n + 2}, D)$. This is a primitive recursion, and $\mathsf{PRA}$ checks it by induction on $j$, for a formula without quantifiers. We add the proof of $\mathrm{Prog}(D)$ from @thm:ptot-fast-total and the computation of $e_{n + 1} \prec e_{n + 2}$. This gives a proof of $D(e_{n + 1})$, where $e_{n + 1} = \hat{\omega}^{e_n}$. With the numeral of $n$ and @lem:ptot-search we get the proof $\pi(n)$ of @eq:ptot-proof-writer.

2. For given numbers $\vec{z}$ let $b = f(\vec{z}, 0)$. If $b$ is no code, then $i = 0$ is a witness. Let $b$ be a code. It is below some $e_j$, and $j$ can be computed from $b$. As in part 1 a primitive recursive function writes a proof in $\mathsf{PA}$ of transfinite induction up to $e_j$, now for the formula of @lem:onot-ti-descent. That lemma (its proof needs only $f(\vec{z}, 0) \prec e_j$) turns it into a proof in $\mathsf{PA}$ of the descent principle for $f$ and the numerals of $\vec{z}$. This says that a certain search stops, so the principle applies to it.

3. We use the false path in $\mathsf{PRA}$. The formula $\mathrm{Run}$ is fixed. So as in the proof of @thm:ptot-classification there is one bounded formula $\theta(e, x, y)$ for all programs, and $\exists y \, \theta(e, x, y)$ is $\exists s \, \mathrm{Run}^\circ(e, x, s)$ up to equivalence in $\mathsf{PA}$. Let $p$ be a proof in $\mathsf{PA}$ that $e$ stops on $x$. From $p, e, x$ a primitive recursive function finds a name $h_0$ with $c(h_0) = 0$ and with $\exists y \, \theta(e, x, y)$ as its last sequent, as in @thm:gent-consistency. Let $h_{i + 1} = \operatorname{next}(h_i)$ as long as the false path goes on, and $h_{i + 1} = h_i$ after it has ended. Let $f(p, e, x, i) = o(h_i)$, and let $f = 0$ if $p$ is no such proof.

   By @thm:gent-names, $\mathsf{PRA}$ can carry out the proof of part 1 of @lem:ptot-false-path, apart from the claim that the path is finite. The induction is on $i$, and it shows that $h_i$ is good and that the ordinal falls as long as the path goes on. The descent principle for $f$ gives an $i$ at which the ordinal does not fall. So the path has ended with a true $\theta(e, x, k)$. Then a run of $e$ on $x$ exists.
:::

So over $\mathsf{PRA}$ the trust in the proofs of $\mathsf{PA}$ is the same as the trust in one descending sequence of codes. Compare this with Chapter 4. There $\mathsf{PRA}$ with the descent principle for a function $d$ proved $\mathrm{Con}_{\mathsf{PA}}$, and there the last sequent had only a false literal. Here the last sequent has a formula with $\exists$, and the walk through the name can find a true instance. A little more work with the same method gives a stronger result.

Is the totality of $F_{\varepsilon_0}$ as strong as the principle? It is. The first direction is part 1. For the other one it is not enough to say that the ordinals fall. One has to show that a falling sequence has an end *because* the value $F_{\varepsilon_0}(m)$ exists for a suitable $m$. The proof of @thm:ptot-controlled does this: the value of a function of Hardy pays for each step. But now the proof has to be done in a weak theory.

::: theorem thm:ptot-reflection-equivalent (Reflection and totality) {lean="none: Mathlib has no theory PRA"}
Let $T$ be $\mathsf{PRA}$ with induction for $\Sigma_1$ formulas. $T$ proves that the following three are equivalent:

1. $\mathrm{Rfn}_{\mathsf{PA}}$;
2. $F_{\varepsilon_0}$ is total;
3. the descent principle for the function $f$ of part 3 of @prop:ptot-reflection.
:::

We do not prove that 2 implies 1 in $T$. The rest is @prop:ptot-reflection. A. Freund wrote out a proof of the missing direction for the theories with induction for $\Sigma_n$ formulas, for all $n \ge 2$ at the same time [@freund2021]. He names earlier proofs for single $n$, by J. Paris with models and by R. Sommer. Since each proof in $\mathsf{PA}$ uses induction for $\Sigma_n$ formulas with some $n$, it is enough to have in $T$ that all $F_{e_k}$ are total. This follows from the totality of $F_{\varepsilon_0}$, by the comparison of walks in part 2 of @exr:ptot-totality-consistency. So we get the result for $\mathsf{PA}$. These papers define the fast-growing functions with small differences, which change the indices and not the theorem. In @exr:ptot-totality-consistency you prove the direction from 2 to 1 yourself, with $\mathsf{PA}$ in the place of $T$. @fig:ptot-reflection collects the results.

::: figure fig:ptot-reflection {fig=f13-ptot-reflection width=0.95}
Four sentences that $\mathsf{PA}$ does not prove. The three boxes on the left are equivalent over the theory $T$ of @thm:ptot-reflection-equivalent. They hold the reflection principle, the descent principle for one sequence of codes, and the totality of the function with the index epsilon zero. An arrow leads from them to the box on the right, the consistency of $\mathsf{PA}$. The arrow back is crossed out.
:::

The box of consistency is different from the others. It holds a $\Pi_1$ sentence: it says that something never happens. The three others are $\Pi_2$ sentences, and they say that something always happens at last. New axioms that are true $\Pi_1$ sentences do not give any new provably total function (@exr:ptot-pi-one). For growth one needs a promise that programs stop.

::: check chk:ptot-reflection

1. Why does set theory prove $\mathrm{Rfn}_{\mathsf{PA}}$?
2. Let $\mathrm{Rfn}_T$ be false. Show that $T$ proves a false sentence. Is $T$ inconsistent?
3. In the proof of part 1 of @prop:ptot-reflection, how many jumps does the proof with the code $\pi(3)$ use?
4. Why do we need the formula $\theta(e, x, y)$ to be the same for all programs in part 3 of @prop:ptot-reflection?
:::
