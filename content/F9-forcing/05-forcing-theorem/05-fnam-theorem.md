---
title: The forcing theorem
---

For the names of @ex:fnam-star-computation we computed that only the condition $a$ satisfies $a \Vdash^* \tau = \check{1}$. And $a$ is the only condition that forces $\tau = \check{1}$. This is true for every formula, every poset and all names.

In this section $M$ is a countable transitive model of ZFC, $\mathbb{P} \in M$ is a forcing poset, and $\Vdash^*$ is read in $M$. A filter $G$ is always a subset of $\mathbb{P}$ in $\mathbf{V}$.

## From the relation to the truth

::: lemma lem:fnam-star-truth (Truth and ⊩*)
Let $G$ be generic on $\mathbb{P}$ over $M$, let $\varphi(\bar{x})$ be a formula, and let $\bar{\tau}$ be names in $M^{\mathbb{P}}$. Then
$$ \varphi(\bar{\tau}_G) \text{ is true in } M[G] \iff p \Vdash^* \varphi(\bar{\tau}) \text{ for some } p \in G . $$ {#eq:fnam-star-truth}
:::

This is the technical centre of the chapter. The proof has two parts: equality and membership by induction on the level of names, then the other formulas by induction on the formula. In both parts there is one method. To go from the truth to a condition, we build a dense set in $M$ whose members decide the matter, and $G$ meets it. On a first reading you can skip step 2 of the atomic case and read the step for negation first.

::: proof
All sets of conditions in this proof are defined from $\Vdash^*$ by separation in $M$. So they are elements of $M$. "Dense" is absolute.

*Atomic formulas, step 1.* Let $\sigma, \tau \in M^{\mathbb{P}}$ and $S = \operatorname{dom}(\sigma) \cup \operatorname{dom}(\tau)$. We assume that @eq:fnam-star-truth is true for $\pi = \rho$ whenever $\pi, \rho \in S$. We show that it is true for $\pi \in \nu$, where $\pi \in S$ and $\nu$ is $\sigma$ or $\tau$.

Let $\pi_G \in \nu_G$. Then there is an entry $(\rho, r) \in \nu$ with $r \in G$ and $\pi_G = \rho_G$. By the assumption some $s \in G$ satisfies $s \Vdash^* \pi = \rho$. Let $p \in G$ be a common extension of $r$ and $s$. Then each $q \le p$ satisfies $q \le r$ and $q \Vdash^* \pi = \rho$. So the set in clause 2 contains all $q \le p$, and $p \Vdash^* \pi \in \nu$.

Now let $p \in G$ and $p \Vdash^* \pi \in \nu$. The set of the $q \le p$ with $q \le r$ and $q \Vdash^* \pi = \rho$ for some entry $(\rho, r) \in \nu$ is dense below $p$. By @prop:fpos-dense-below there is such a $q$ in $G$. Then $r \in G$, since $q \le r$. So $\rho_G \in \nu_G$, and $\pi_G = \rho_G$ by the assumption. Hence $\pi_G \in \nu_G$.

*Atomic formulas, step 2.* Under the same assumption we show @eq:fnam-star-truth for $\sigma = \tau$.

Let $p \in G$ and $p \Vdash^* \sigma = \tau$. Take an element of $\sigma_G$. It is $\pi_G$ for some $\pi \in \operatorname{dom}(\sigma)$. By step 1 some $s \in G$ satisfies $s \Vdash^* \pi \in \sigma$. Let $q \in G$ be a common extension of $p$ and $s$. Then $q \Vdash^* \pi \in \sigma$, and $q \le p$ gives $q \Vdash^* \pi \in \tau$. By step 1, $\pi_G \in \tau_G$. So $\sigma_G \subseteq \tau_G$, and in the same way $\tau_G \subseteq \sigma_G$.

Now let $\sigma_G = \tau_G$. Let $D$ be the set of the conditions $r$ with one of these three properties:

- $r \Vdash^* \sigma = \tau$;
- there is a $\pi \in S$ with $r \Vdash^* \pi \in \sigma$ and $r \Vdash^* \neg\, \pi \in \tau$;
- there is a $\pi \in S$ with $r \Vdash^* \pi \in \tau$ and $r \Vdash^* \neg\, \pi \in \sigma$.

The set $D$ is dense. Let $p \in \mathbb{P}$, and suppose that $p \Vdash^* \sigma = \tau$ is false. By clause 1 there are $\pi \in S$ and $q \le p$ such that $q$ satisfies exactly one of the two membership statements, say $q \Vdash^* \pi \in \sigma$. Then $q \Vdash^* \pi \in \tau$ is false, and by part 3 of @lem:fnam-star-rules some $r \le q$ satisfies $r \Vdash^* \neg\, \pi \in \tau$. So $r \in D$.

Since $G$ is generic, there is an $r \in G \cap D$. Suppose that $r$ has the second property. Then $\pi_G \in \sigma_G = \tau_G$ by step 1, and again by step 1 some $s \in G$ satisfies $s \Vdash^* \pi \in \tau$. A common extension of $r$ and $s$ satisfies both $\pi \in \tau$ and its negation, against part 4 of @lem:fnam-star-rules. The third property is impossible in the same way. So $r \Vdash^* \sigma = \tau$.

*Atomic formulas, all names.* By @eq:fnam-levels the pairs from $S$ have a smaller maximum of the levels than $(\sigma, \tau)$. So step 2 proves the claim for all equations by induction on this maximum. Now the assumption of step 1 is true for all names. Hence step 1 proves the claim for all statements $\pi \in \tau$: use it for $\sigma = \{(\pi, \mathbb{1})\}$ and $\tau$, so that $\pi \in S$.

*Negation.* Suppose that the claim is true for $\varphi$, and write $\varphi$ for $\varphi(\bar{\tau})$. The set
$$ D = \{p \in \mathbb{P} : p \Vdash^* \varphi \text{ or } p \Vdash^* \neg \varphi\} $$
is dense by part 3 of @lem:fnam-star-rules. So some $p \in G$ is in $D$. No two members of $G$ satisfy $\varphi$ and $\neg \varphi$, since a common extension would satisfy both. So exactly one of the two cases occurs in $G$. If some member of $G$ satisfies $p \Vdash^* \varphi$, then $\varphi$ is true in $M[G]$. If none does, then $\varphi$ is false in $M[G]$. Hence $\neg \varphi$ is true in $M[G]$ if and only if some $p \in G$ satisfies $p \Vdash^* \neg \varphi$.

*Conjunction.* If $p, q \in G$ satisfy $p \Vdash^* \varphi$ and $q \Vdash^* \psi$, then a common extension in $G$ satisfies $\varphi \wedge \psi$. The converse is clear.

*The quantifier.* Let $p \in G$ and $p \Vdash^* \forall x\, \varphi(x)$. Then $p \Vdash^* \varphi(\tau)$ for each $\tau \in M^{\mathbb{P}}$, so each $\varphi(\tau_G)$ is true in $M[G]$. All elements of $M[G]$ are such values. So $\forall x\, \varphi(x)$ is true in $M[G]$. For the converse let $D$ be the set of the conditions $p$ such that $p \Vdash^* \forall x\, \varphi(x)$, or $p \Vdash^* \neg \varphi(\tau)$ for some $\tau \in M^{\mathbb{P}}$. It is dense: if $p \Vdash^* \forall x\, \varphi(x)$ is false, then $p \Vdash^* \varphi(\tau)$ is false for some $\tau$, and some $r \le p$ satisfies $r \Vdash^* \neg \varphi(\tau)$. Take $p \in G \cap D$. If $p \Vdash^* \neg \varphi(\tau)$, then $\varphi(\tau_G)$ is false in $M[G]$ by the step for negation. This is not possible if $\forall x\, \varphi(x)$ is true in $M[G]$. So $p \Vdash^* \forall x\, \varphi(x)$.
:::

Look back at what the proof uses of $G$. It is a filter, and it meets certain dense sets in $M$. Without the dense set $D$ in the step for negation, a statement could be true in $M[G]$ and forced by no member of $G$.

## The two theorems

::: theorem thm:fnam-truth (Truth in the extension)
Let $\varphi(\bar{x})$ be a formula, let $\bar{\tau}$ be names in $M^{\mathbb{P}}$, and let $G$ be generic on $\mathbb{P}$ over $M$. Then $\varphi(\bar{\tau}_G)$ is true in $M[G]$ if and only if there is a $p \in G$ with $p \Vdash \varphi(\bar{\tau})$.
:::

::: theorem thm:fnam-definability (Definability of forcing)
Let $\varphi(\bar{x})$ be a formula. For each countable transitive model $M$ of ZFC, each forcing poset $\mathbb{P} \in M$, each $p \in \mathbb{P}$ and all $\bar{\tau}$ in $M^{\mathbb{P}}$ we have
$$ p \Vdash \varphi(\bar{\tau}) \iff p \Vdash^* \varphi(\bar{\tau}) \text{ is true in } M . $$ {#eq:fnam-definability}
So the relation $p \Vdash \varphi(\bar{\tau})$ between $p$ and $\bar{\tau}$ is defined in $M$ by a formula with the parameter $\mathbb{P}$. In particular $\{p \in \mathbb{P} : p \Vdash \varphi(\bar{\tau})\} \in M$.
:::

The two theorems together are the **forcing theorem**. We prove the second one first.

::: proof
*Proof of @thm:fnam-definability.* Let $p \Vdash^* \varphi(\bar{\tau})$, and let $G$ be a generic filter with $p \in G$. By @lem:fnam-star-truth, $\varphi(\bar{\tau}_G)$ is true in $M[G]$. So $p \Vdash \varphi(\bar{\tau})$.

Now suppose that $p \Vdash^* \varphi(\bar{\tau})$ is false. By part 3 of @lem:fnam-star-rules some $q \le p$ satisfies $q \Vdash^* \neg \varphi(\bar{\tau})$. Since $M$ is countable, there is a generic filter $G$ with $q \in G$ (@cor:fpos-generic-exists). Then $p \in G$, and $\varphi(\bar{\tau}_G)$ is false in $M[G]$ by @lem:fnam-star-truth. So $p$ does not force $\varphi(\bar{\tau})$.

*Proof of @thm:fnam-truth.* If $p \in G$ and $p \Vdash \varphi(\bar{\tau})$, then $\varphi(\bar{\tau}_G)$ is true in $M[G]$ by definition. If $\varphi(\bar{\tau}_G)$ is true in $M[G]$, then @lem:fnam-star-truth gives a $p \in G$ with $p \Vdash^* \varphi(\bar{\tau})$. By @thm:fnam-definability we have $p \Vdash \varphi(\bar{\tau})$.
:::

From now on we write $\Vdash$ for both relations.

::: corollary cor:fnam-rules (Rules for the forcing relation)
Let $\varphi, \psi$ be statements of the forcing language with names in $M^{\mathbb{P}}$.

1. $p \Vdash \varphi$ if and only if $\{q \le p : q \Vdash \varphi\}$ is dense below $p$.
2. $p \Vdash \neg \varphi$ if and only if no $q \le p$ forces $\varphi$.
3. $p \Vdash \varphi \vee \psi$ if and only if the set of the $q \le p$ that force $\varphi$ or force $\psi$ is dense below $p$.
4. $p \Vdash \varphi \to \psi$ if and only if each $q \le p$ that forces $\varphi$ also forces $\psi$.
5. $p \Vdash \exists x\, \varphi(x)$ if and only if the set of the $q \le p$ with $q \Vdash \varphi(\tau)$ for some $\tau \in M^{\mathbb{P}}$ is dense below $p$.
6. Each condition has an extension that decides $\varphi$.
:::

::: proof
By @thm:fnam-definability these are the rules of @lem:fnam-star-rules, clause 3 of @def:fnam-star and @lem:fnam-star-derived.
:::

::: example ex:fnam-rules-used (A proof without a filter)
We show again that $\mathbb{1}$ forces "$\dot{c}$ is infinite" for the name $\dot{c}$ of @ex:fnam-cohen-name, now with the rules. If $q \Vdash \tau \in \check{\omega}$, then by clause 2 of @def:fnam-star the conditions $r$ with $r \Vdash \tau = \check{m}$ for some $m \in \omega$ are dense below $q$. So by rule 1 of @cor:fnam-rules it is enough to show this for each $m \in \omega$: $\mathbb{1}$ forces that $\dot{c}$ has an element $n \ge m$. By rule 5 of @cor:fnam-rules we need, below each condition $p$, a condition $q$ and a number $n \ge m$ with $q \Vdash \check{n} \in \dot{c}$. Let $n \ge m$ be outside the domain of $p$, and let $q = p \cup \{(n, 1)\}$. The entry $(\check{n}, \{(n, 1)\})$ of $\dot{c}$ gives $q \Vdash \check{n} \in \dot{c}$.
:::

Such proofs happen in $M$. They speak about conditions and names only. This is how most forcing arguments go.

## A schema, and why

The two theorems are not single theorems. For each formula $\varphi$ we have one theorem, and its proof follows the build of $\varphi$. The formula "$p \Vdash^* \varphi(\bar{\tau})$" in @eq:fnam-definability is a different formula for each $\varphi$.

There cannot be one formula $\Phi(p, \ulcorner \varphi \urcorner, x)$ that does this in $M$ for all $\varphi$ at the same time. Take the poset $\{\mathbb{1}\}$. Its only filter is $\{\mathbb{1}\}$, and $M[G] = M$. Then $\mathbb{1} \Vdash \varphi(\check{x})$ says that $\varphi(x)$ is true in $M$. So $\Phi$ would define truth in $M$ by a formula in $M$. This is impossible by the theorem of Tarski on truth: @thm:inc-tarski states it for arithmetic, and the same proof works for $M$.

For *atomic* formulas there is one definition by recursion. This is also true for the $\Delta_0$ formulas together (@exr:fnam-delta-zero), and for the formulas with at most $n$ blocks of quantifiers, for each fixed $n$.

::: check chk:fnam-theorem
1. In the step for negation, where exactly do we use that $G$ meets a dense set, and which one?
2. Let $\{\mathbb{1}\}$ be the only member of a filter on $\{\mathbb{1}, a, b\}$. This filter is not generic. Find a statement with the name $\{(\emptyset, a)\}$ that is true for the values and that $\mathbb{1}$ does not force.
3. Which part of the proof of @thm:fnam-definability needs that $M$ is countable?
4. Let $p \Vdash \varphi \to \psi$ and let $q \Vdash \varphi$ with $q$ compatible with $p$. Is there a condition that forces $\psi$?
:::
