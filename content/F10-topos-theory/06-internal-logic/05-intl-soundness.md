---
title: Soundness
---

The rules of @def:intl-deduction were chosen so that each one holds in each topos. This section proves it. Then a proof with elements, written in the language, proves facts about any topos.

::: theorem thm:intl-soundness (Soundness) {lean="none: this chapter has no Lean ties"}
Let $T$ be a set of sequents that hold in a topos $\mathcal{E}$. Each sequent that is derivable from $T$ holds in $\mathcal{E}$.
:::

::: proof
*Plan.* By induction on the derivation, it is enough that each rule takes sequents that hold to a sequent that holds. Write $X = [\![ \vec{x} ]\!]$ and use the letters of the formulas for their meanings.

*Structure.* The first two rules hold in each poset. For substitution, $\phi \leq \psi$ gives $[\![ \vec{t} ]\!]^{-1} \phi \leq [\![ \vec{t} ]\!]^{-1} \psi$, and @prop:intl-substitution identifies these with the meanings of $\phi[\vec{t}/\vec{x}]$ and $\psi[\vec{t}/\vec{x}]$.

*Equality.* $x = x$ means the equalizer of $1_X$ and $1_X$, which is $X$. For the second rule, let $s \colon Z \to Z$ be the arrow of the substitution $\vec{x} \mapsto \vec{y}$, so that $\phi[\vec{y}/\vec{x}]$ means $s^{-1}(\phi)$. Let $e \colon E \rightarrowtail Z$ be the meaning of $(\vec{x} = \vec{y}) \wedge \phi$. On $E$ the components of $\vec{x}$ and $\vec{y}$ agree, so $s e = e$. As $e$ factors through $\phi$, so does $s e$, and $e$ factors through $s^{-1}(\phi)$.

*Connectives.* $\operatorname{Sub}(X)$ is a Heyting algebra (@prop:etop-internal-heyting). This gives the rules for $\top$, $\wedge$, $\bot$ and $\vee$, and rule 5 is the definition of $\Rightarrow$ in a Heyting algebra.

*Quantifiers.* Let $\pi \colon X \times B \to X$. By @prop:intl-substitution, $\psi$ in the context $\vec{x}, y$ means $\pi^{-1} \psi$. So rule 6 says $\phi \leq \pi^{-1} \psi \iff \exists_\pi \phi \leq \psi$, and $\pi^{-1} \psi \leq \phi \iff \psi \leq \forall_\pi \phi$. These are the two adjunctions of @sec:intl-language.

*Terms.* The meanings are the projections and pairings of arrows, and $1$ has one arrow from each object.
:::

The converse also holds: Lambek and Scott build for each theory a topos in which exactly the derivable sequents hold [@lambek1986]. We do not need this.

## A proof in the language and by stages

Here is one law, proved in two ways. Let $\phi$ be a formula in context $\vec{x}$. We show that $\neg \neg (\phi \vee \neg \phi)$ is valid.

*In the language.* By rule 4, $\phi \vdash_{\vec{x}} \phi \vee \neg \phi$. With the hypothesis $\chi = \neg(\phi \vee \neg \phi)$, this gives $\chi \wedge \phi \vdash_{\vec{x}} \bot$, so $\chi \vdash_{\vec{x}} \neg \phi$ by rule 5. By rule 4 again, $\chi \vdash_{\vec{x}} \phi \vee \neg \phi$, and with $\chi \vdash_{\vec{x}} \chi$ we get $\chi \vdash_{\vec{x}} \bot$. Rule 5 turns this into $\top \vdash_{\vec{x}} \neg \chi$.

*By stages.* Let $a \colon U \to X$, and let $p \colon V \to U$ with $V \Vdash \chi(a p)$. Each $q \colon W \to V$ with $W \Vdash \phi(a p q)$ gives $W \Vdash (\phi \vee \neg \phi)(a p q)$, so $W \cong 0$ by part 6 of @thm:intl-kripke-joyal. So $V \Vdash \neg \phi(a p)$, and then $V \Vdash (\phi \vee \neg \phi)(a p)$. With $q = 1_V$, part 6 gives $V \cong 0$. So $U \Vdash \neg \chi(a)$.

The two proofs make the same steps. Each rule of the first proof matches a clause that the second uses. The first is shorter, and by @thm:intl-soundness it holds in each topos at once.

## Excluded middle

A topos is Boolean when each $\operatorname{Sub}(X)$ is a Boolean algebra (@def:etop-boolean). The internal form needs one sentence.

::: proposition prop:intl-excluded-middle (Excluded middle and Boolean toposes) {lean="none: this chapter has no Lean ties"}
For a topos $\mathcal{E}$ these conditions are equivalent.

1. $\mathcal{E}$ is Boolean.
2. $\top \vdash_{\vec{x}} \phi \vee \neg \phi$ holds for each formula $\phi$ in each context $\vec{x}$.
3. The sentence $\forall p \colon \Omega \; (p \vee \neg p)$ is valid.
:::

::: proof
*1 gives 2.* The meaning of $\phi \vee \neg \phi$ is $A \vee \neg A$ for $A = [\![ \phi ]\!]$, and this is $X$ in a Boolean algebra.

*2 gives 3.* Take $\phi = p$ in the context $p \colon \Omega$. Rule 6 turns $\top \vdash_p p \vee \neg p$ into $\top \vdash \forall p \, (p \vee \neg p)$, and soundness applies.

*3 gives 1.* By rule 6 and soundness, $p \vee \neg p$ is valid in the context $p \colon \Omega$. The formula $p$ is $* \in p$, and its meaning is $(1_\Omega, !)^{-1}(\in_1)$. As $\in_1$ is $\top \colon 1 \rightarrowtail \Omega$ (@prop:etop-p1), this is the subobject $\top$ of $\Omega$. So $\top \vee \neg \top = \Omega$. Also $\top \wedge \neg \top = 0$ in each Heyting algebra. So $\top$ has a complement, and $\mathcal{E}$ is Boolean by @thm:etop-boolean-forms.
:::

The proof of 3 gives 1 uses a variable of type $\Omega$. Excluded middle for sentences only is weaker.

::: example ex:intl-monoid-sentences (Each sentence is decided, and the topos is not Boolean)
Let $M = \{ 1, e \}$ with $e e = e$, and take presheaves on $M$, that is, sets with a right action of $M$. A sentence means a subobject of $1$. Here $1$ is one point with one stage, so it has two subobjects, and each sentence is true or false. Then $\phi \vee \neg \phi$ holds for each sentence $\phi$. But $M$ is not a group, so the topos is not Boolean (@thm:pshf-boolean). Indeed $\Omega$ has three elements, the sieves $\varnothing$, $\{ e \}$ and $M$. At the sieve $\{ e \}$, neither $p$ nor $\neg p$ holds, and so $\forall p \, (p \vee \neg p)$ is false. Its negation is then true. The tests of `examples/F10/forcing` check six sentences of this kind.
:::

::: pitfall
"The topos satisfies excluded middle" can mean two things. If it means each sentence, it says that $\operatorname{Sub}(1)$ is a Boolean algebra. If it means each formula in each context, it says that the topos is Boolean. @ex:intl-monoid-sentences separates the two.
:::

::: check chk:intl-soundness
1. Derive $\neg \neg \neg \phi \vdash \neg \phi$, and check it by stages.
2. Show that $\neg \neg \phi \vdash \phi$ for all formulas makes a topos Boolean.
3. In presheaves on the chain with two stages, find a sentence $\phi$ for which $\phi \vee \neg \phi$ fails.
:::
