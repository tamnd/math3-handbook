---
title: What Gödel's second theorem says
---

Let $T$ be a theory that is strong enough for Hilbert's purpose, for example a formal system for all of mathematics. If finitary proofs are the proofs of $\mathsf{PRA}$, then $T$ contains them. So if a finitary proof of $\mathrm{Con}_T$ exists, $T$ itself proves $\mathrm{Con}_T$. Gödel showed that this can happen only if $T$ has a contradiction.

## The theorem

F2 proved the second incompleteness theorem for theories that contain $\mathsf{PA}$, from the three derivability conditions (@thm:inc-second). We now have the conditions in $\mathsf{PRA}$. We repeat the argument, since we want to see in which theory each step takes place, and for which theories it works.

First, the list of the axioms. Suppose that the set of the codes of the axioms of $T$ is c.e. and not empty. Then it is the range of a *primitive recursive* function $\alpha$. Indeed, let program $e$ halt exactly on the codes of the axioms, and let $a_0$ be one of them. Take $\alpha(\langle a, s \rangle) = a$ if $s$ codes a halting computation of $e$ on $a$, and $\alpha = a_0$ in all other cases. That "$s$ codes a computation" can be checked by a primitive recursive function (@thm:murec-normal-form). So the condition of a primitive recursive list in @cor:hilp-derivability is not a loss.

Second, the diagonal lemma. In $\mathsf{PRA}$ it has a short proof, since substitution is a function sign.

::: lemma lem:hilp-diagonal (Diagonal lemma in $\mathsf{PRA}$) {lean="none: Mathlib has no arithmetization of proofs"}
For each formula $\psi(y, x)$ of $\mathsf{PRA}$ there is a formula $\sigma(x)$ with
$$ \mathsf{PRA} \vdash \sigma(x) \leftrightarrow \psi \bigl( \ulcorner \sigma(\dot{x}) \urcorner, x \bigr) . $$
The variable $x$ can be missing, and then $\sigma$ is a sentence with $\mathsf{PRA} \vdash \sigma \leftrightarrow \psi(\overline{\ulcorner \sigma \urcorner})$.
:::

::: proof
Let $u$ be the code of a formula with the free variables $z$ and $x$. Put the numeral of $u$ in place of $z$ and the numeral of $x$ in place of the variable $x$, and let $d(u, x)$ be the code of the result. It is primitive recursive. Let $m$ be the code of the formula $\psi(d(z, x), x)$, and let $\sigma(x)$ be $\psi(d(\bar{m}, x), x)$. By the definition of $d$, the value $d(m, x)$ is the code of the formula $\psi(d(\bar{m}, x), x)$ with the numeral of $x$ in place of $x$. This is $\ulcorner \sigma(\dot{x}) \urcorner$. $\mathsf{PRA}$ proves $d(\bar{m}, x) = \ulcorner \sigma(\dot{x}) \urcorner$, since both sides put $\operatorname{num}(x)$ into the same fixed string. So $\sigma(x)$ is equivalent to $\psi(\ulcorner \sigma(\dot{x}) \urcorner, x)$.
:::

::: theorem thm:hilp-second (Second incompleteness theorem) {lean="none: Mathlib has no arithmetization of proofs"}
Let $T$ be a consistent theory that contains $\mathsf{PRA}$, with a c.e. set of axioms. Let $\mathrm{Con}_T$ be the sentence @eq:hilp-box made from a primitive recursive list of the axioms of $T$. Then $T$ does not prove $\mathrm{Con}_T^{\circ}$.
:::

::: proof
We write $\Box$ for $\Box_T$. Let $\operatorname{tr}$ be the function that takes the code of $A$ to the code of $A^{\circ}$. It is primitive recursive by @def:hilp-contains-pra. Apply @lem:hilp-diagonal to the formula $\neg \exists p \, \mathrm{Prf}_T(p, \operatorname{tr}(y))$. Since $\mathsf{PRA}$ computes $\operatorname{tr}$ (@lem:hilp-computes), there is a sentence $G$ of $\mathsf{PRA}$ with
$$ \mathsf{PRA} \vdash G \leftrightarrow \neg \Box G . $$ {#eq:hilp-godel-sentence}
The plan is to show in $\mathsf{PRA}$ that $\mathrm{Con}_T$ implies $G$. Then a proof of $\mathrm{Con}_T^{\circ}$ in $T$ would give a proof of $G^{\circ}$ in $T$, and $T$ would refute itself.

*Step 1.* The formula $G \rightarrow (\Box G \rightarrow \bot)$ is a theorem of $\mathsf{PRA}$, so its translation is a theorem of $T$. By the first condition of @cor:hilp-derivability, $\mathsf{PRA}$ proves $\Box (G \rightarrow (\Box G \rightarrow \bot))$. By the second condition, used twice,
$$ \mathsf{PRA} \vdash \Box G \rightarrow (\Box \Box G \rightarrow \Box \bot) . $$

*Step 2.* The third condition gives $\mathsf{PRA} \vdash \Box G \rightarrow \Box \Box G$. With Step 1, $\mathsf{PRA} \vdash \Box G \rightarrow \Box \bot$. This is the same as $\mathsf{PRA} \vdash \mathrm{Con}_T \rightarrow \neg \Box G$, and by @eq:hilp-godel-sentence
$$ \mathsf{PRA} \vdash \mathrm{Con}_T \rightarrow G . $$ {#eq:hilp-con-implies-g}

*Step 3.* Suppose that $T \vdash \mathrm{Con}_T^{\circ}$. By @eq:hilp-con-implies-g and the second condition of @def:hilp-contains-pra, $T \vdash G^{\circ}$. Then $\mathsf{PRA} \vdash \Box G$ by the first derivability condition, and so $\mathsf{PRA} \vdash \neg G$ by @eq:hilp-godel-sentence. So $T \vdash \neg G^{\circ}$, and $T$ is not consistent. This is a contradiction.
:::

@fig:hilp-second shows the steps. Only the last one leaves $\mathsf{PRA}$. The proof also shows more than the theorem says. By @eq:hilp-con-implies-g, "if $T$ is consistent, then $T$ does not prove $G^{\circ}$" is a theorem of $\mathsf{PRA}$. $\mathsf{PRA}$ can also go one step further. It proves $\Box (\mathrm{Con}_T \rightarrow G)$ by the first condition, and so $\Box \mathrm{Con}_T \rightarrow \Box G$ by the second. Together with $\mathrm{Con}_T \rightarrow \neg \Box G$ this gives $\mathsf{PRA} \vdash \mathrm{Con}_T \rightarrow \neg \Box \mathrm{Con}_T$, the theorem itself. So Hilbert's own finite methods prove the obstacle.

::: figure fig:hilp-second {fig=f13-hilp-second width=1.0}
The proof of the second theorem. The upper box is $\mathsf{PRA}$. From $\Box G$ one arrow goes to $\Box \Box G$ by the third condition, and another one uses the equivalence for $G$. Together they give $\Box \bot$. Turned around, this says that $\mathrm{Con}_T$ implies $G$. The lower box is $T$. If $T$ proves $\mathrm{Con}_T$, it proves $G$, and then also $\neg G$.
:::

## What it means for the program

Apply the theorem to $T = \mathsf{PRA}$, to $\mathsf{PA}$, and to a system of set theory with signs for $0$ and for the next number. In set theory the variables run over all sets. So let $S(x)$ be the next number if $x$ is a finite ordinal, and $S(0)$ if not. The translation reads each set that is not a finite ordinal as 0, also on the two sides of an equation. Then the laws of $\mathsf{PRA}$ hold for all sets. If these theories are consistent, none of them proves its own consistency. So $\mathsf{PRA}$ does not prove $\mathrm{Con}_{\mathsf{PA}}$: otherwise $\mathsf{PA}$ would prove it too. If the thesis of Tait is right, there is no finitary proof that $\mathsf{PA}$ is consistent, and none for any theory that contains $\mathsf{PA}$. This ends the program in its first form.

Three things are not claimed.

- The theorem does not say that $\mathsf{PA}$ may be inconsistent. We know that it is consistent, since the natural numbers are a model of it. That proof uses the infinite set $\mathbb{N}$ and the truth of all formulas, and $\mathsf{PRA}$ cannot do this.
- The theorem does not say that every proof of $\mathrm{Con}_{\mathsf{PA}}$ is worthless. Such a proof has to use something that $\mathsf{PA}$ does not prove, and the question is what. In Chapter 4 it will be one principle of induction, up to the ordinal $\varepsilon_0$, and everything else in the proof will be finitary (Section 4.8).
- The theorem speaks of one formula $\mathrm{Con}_T$, made from the check of proofs in the way of @eq:hilp-prf. If somebody writes the check in another way, we have to look again.

## The formula matters

Rosser changed the notion of proof [@rosser1936]. A proof of $A$ is *disturbed* if a proof of $\neg A$ with a smaller or equal code exists. Let $\operatorname{neg}(a)$ be the code of $\neg A$ for $a = \ulcorner A \urcorner$, and let
$$ \mathrm{Prf}^{R}(p, a) = \mathrm{Prf}_{\mathsf{PA}}(p, a) \wedge \forall q \le p \; \neg \mathrm{Prf}_{\mathsf{PA}}(q, \operatorname{neg}(a)) , \qquad \mathrm{Prov}^{R}(a) = \exists p \; \mathrm{Prf}^{R}(p, a) . $$ {#eq:hilp-rosser}
Think of a machine that lists all proofs of $\mathsf{PA}$ in the order of their codes and waits for a proof of $A$ or of $\neg A$. $\mathrm{Prov}^{R}$ holds if $A$ comes first (@fig:hilp-rosser).

::: figure fig:hilp-rosser {fig=f13-hilp-rosser width=1.0}
The search of Rosser. The proofs of $\mathsf{PA}$ are listed by their codes $0, 1, 2, \dots$. The search stops at the first proof of $A$ or of $\neg A$. In the upper row $A$ comes first, and $A$ has a Rosser proof. In the lower row $A$ is $0 = 1$. A proof of $\neg A$ stands at the place $k$, and $\mathsf{PA}$ checks that no place before $k$ has a proof of $0 = 1$.
:::

Since $\mathsf{PA}$ is consistent, a theorem $A$ of $\mathsf{PA}$ has no disturbed proof at all. So $\mathrm{Prov}^{R}(\ulcorner A \urcorner)$ is true for exactly the same sentences as $\mathrm{Prov}_{\mathsf{PA}}(\ulcorner A \urcorner)$. The two formulas define the same set of numbers. Yet they behave differently inside $\mathsf{PA}$.

::: proposition prop:hilp-rosser-consistency (Consistency in the sense of Rosser) {lean="none: Mathlib has no arithmetization of proofs"}
$\mathsf{PRA}$, and hence $\mathsf{PA}$, proves that no Rosser proof of $0 = 1$ exists: $\mathsf{PRA} \vdash \neg \mathrm{Prov}^{R}(\overline{\ulcorner 0 = 1 \urcorner})$.
:::

::: proof
$\mathsf{PA}$ proves $\neg (0 = 1)$, since $S(x) \ne 0$ is an axiom. Let $k$ be the code of such a proof. $\mathsf{PA}$ is consistent, so none of the numbers $0, 1, \dots, k$ is the code of a proof of $0 = 1$. These are finitely many true closed formulas without quantifiers, and $\mathsf{PRA}$ proves each of them by @lem:hilp-computes:
$$ \mathrm{Prf}_{\mathsf{PA}}(\bar{k}, \overline{\ulcorner \neg (0 = 1) \urcorner}), \qquad \neg \mathrm{Prf}_{\mathsf{PA}}(\bar{0}, \overline{\ulcorner 0 = 1 \urcorner}), \;\; \dots, \;\; \neg \mathrm{Prf}_{\mathsf{PA}}(\bar{k}, \overline{\ulcorner 0 = 1 \urcorner}) . $$
Now work in $\mathsf{PRA}$ and suppose that $p$ is a Rosser proof of $0 = 1$. If $p \le \bar{k}$, then $p$ is one of $\bar{0}, \dots, \bar{k}$, and none of these is a proof of $0 = 1$. If $\bar{k} < p$, then $q = \bar{k}$ is a proof of $\neg (0 = 1)$ with $q \le p$, so $p$ is disturbed. Both cases are impossible.
:::

This does not contradict @thm:hilp-second. It shows that the derivability conditions are real hypotheses. The first condition holds for $\mathrm{Prov}^{R}$: if $m$ is the code of a proof of $A$ in $\mathsf{PA}$, then no $q \le m$ is a proof of $\neg A$, and $\mathsf{PRA}$ checks this. If the second and the third condition held too, then the proof of the theorem would work for $\mathrm{Prov}^{R}$, and $\mathsf{PA}$ would not prove the consistency statement of the proposition. So at least one of the two conditions fails. Our proof does not say which one. The answer can depend on details of the coding. There are versions of $\mathrm{Prov}^{R}$ for which the second condition holds, and versions for which the third one holds [@arai1990].

The lesson is that a consistency statement is more than a true fact about numbers. It is a formula, and the formula has to say what we mean. "$p$ is a proof" is checked step by step along the list of the axioms, and $\mathsf{PRA}$ can follow this check. "$p$ is a proof, and it was not disturbed" is another notion. That it has the same extension is a consequence of consistency, which is what we wanted to prove. @exr:hilp-strange-axioms has a second example, where the trick is in the list of the axioms. It goes back to Feferman [@feferman1960].

::: check chk:hilp-second

1. Which step of the proof of @thm:hilp-second uses that $T$ is consistent?
2. Assume that $\mathsf{PA}$ is consistent. Is $\mathsf{PA}$ plus the new axiom $\neg \mathrm{Con}_{\mathsf{PA}}$ consistent?
3. In the proof of @prop:hilp-rosser-consistency, which fact about $\mathsf{PA}$ do we use that $\mathsf{PA}$ itself does not prove?
:::
