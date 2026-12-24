---
title: What a forcing argument proves
---

Suppose that you find a poset such that $M[G]$ always contains a set of $\aleph_2$ reals. Your proof begins with "let $M$ be a countable transitive model of ZFC". But ZFC does not prove that such a model exists, if ZFC is consistent (@prop:absm-no-model). What have you proved?

## From models to consistency

Look at a possible contradiction. If ZFC with the negation of CH is inconsistent, then there is a proof of $\bot$. It is a finite text, and it uses only finitely many axioms, say 20 of them. So we need an extension $M[G]$ in which these 20 axioms and $\neg$CH are true. Part 2 of @thm:fnam-zfc gives a finite list $\Lambda$ that is enough for $M$, and for a finite list there is a model.

::: theorem thm:fnam-consistency (Forcing and consistency)
Let $\psi$ be a sentence of set theory. Suppose that there is a finite list $\Lambda_0$ of axioms of ZFC such that ZFC proves:

> For each countable transitive model $M$ of $\Lambda_0$ there are a forcing poset $\mathbb{P} \in M$ and a generic filter $G$ on $\mathbb{P}$ over $M$ such that $\psi$ is true in $M[G]$.

If ZFC is consistent, then ZFC with the axiom $\psi$ is consistent.

The hypothesis is true if ZFC proves the sentence "there is a forcing poset $\mathbb{P}$ with $\mathbb{1} \Vdash^* \psi$".
:::

::: proof
Suppose that there is a proof of a contradiction from ZFC and $\psi$. Let $\Delta$ be the finite list of the axioms of ZFC in this proof. Part 2 of @thm:fnam-zfc gives a finite list $\Lambda_1$ for $\Delta$. Let $\Lambda$ be $\Lambda_0$ together with $\Lambda_1$.

Now we argue in ZFC. By @thm:absm-ctm there is a countable transitive model $M$ of $\Lambda$. By the hypothesis there are $\mathbb{P}$ and $G$ such that $\psi$ is true in $M[G]$. By the choice of $\Lambda_1$ all sentences of $\Delta$ are true in $M[G]$. So we have a nonempty set in which $\Delta$ and $\psi$ are true. Rules of logic lead from sentences that are true in a set to sentences that are true in it. We follow the given proof step by step, and $\bot$ is true in $M[G]$. This is absurd. So ZFC proves a contradiction.

For the last claim, let $\Lambda_0$ contain the axioms that prove the sentence, and those that the proof of the forcing theorem for $\psi$ uses in $M$. If $M$ is a countable transitive model of $\Lambda_0$, then there is a $\mathbb{P} \in M$ such that $\mathbb{1} \Vdash^* \psi$ is true in $M$. Take a generic filter $G$. By @lem:fnam-star-truth, $\psi$ is true in $M[G]$.
:::

What does the proof use? It turns a proof of a contradiction in one theory into a proof of a contradiction in the other. Each step is a finite operation on finite texts. So the theorem is a statement on finite proofs, and a weak theory of finite objects can prove it. It needs no model of ZFC, and the words "countable transitive model of ZFC" in this chapter are a short way to speak, as Section 1.7 says.

The base theory can be larger than ZFC. Let $\chi$ be a sentence, for example one about a large cardinal. If ZFC with $\chi$ proves the hypothesis, for models of a finite list of axioms of ZFC with $\chi$, then the consistency of ZFC with $\chi$ gives the consistency of ZFC with $\psi$. The proof is the same.

## Which statements stay the same

$M$ and $M[G]$ are transitive, and $M \subseteq M[G]$. So Chapter 1 tells us what cannot change. In the table $x$ and $\alpha$ are in $M$.

| statement | from $M$ to $M[G]$ | from $M[G]$ to $M$ |
|---|---|---|
| $\Delta_0$ statement on $x$ | yes | yes |
| $\alpha$ is an ordinal, $\alpha = \omega$ | yes | yes |
| $x$ is countable | yes | no |
| $\alpha$ is a cardinal | no | yes |
| CH | no | no |

*Countable.* A bijection between $x$ and $\omega$ in $M$ is still there in $M[G]$. But $M[G]$ can have a new one. Let $\mathbb{P} = \operatorname{Fn}(\omega, \omega_1^M)$. By @prop:fpos-generic-function the generic filter gives a map from $\omega$ onto $\omega_1^M$. So the ordinal that $M$ calls $\omega_1$ is countable in $M[G]$, and it is no longer a cardinal there.

*Cardinals.* If a map in $M$ shows that $\alpha$ is not a cardinal, then the same map is in $M[G]$. So $M[G]$ has at most the cardinals of $M$.

*CH.* Both answers "no" come from Chapter 6. Section 6.4 makes CH false in an extension, and Section 6.6 makes it true.

::: pitfall
"$M[G]$ has the same ordinals as $M$" does not say that it has the same cardinals. In a forcing argument $\aleph_1$ and $2^{\aleph_0}$ must be read in a model. Write $\omega_1^M$ or $\omega_1^{M[G]}$ if there is a doubt.
:::

## Boolean values

A statement $\varphi$ of the forcing language can be forced by some conditions and not by others. All of them together are one object.

::: definition def:fnam-boolean-value (Boolean value)
Let $\mathbb{B} = \operatorname{RO}(\mathbb{P})$, computed in $M$. The **Boolean value** of a statement $\varphi$ of the forcing language with names in $M^{\mathbb{P}}$ is
$$ \lVert \varphi \rVert = \{p \in \mathbb{P} : p \Vdash \varphi\} . $$
:::

By @cor:fnam-rules the set $U = \lVert \varphi \rVert$ is open, and $p \in U$ if $U$ is dense below $p$. So $U = \neg \neg U$, and $\lVert \varphi \rVert$ is a regular open set, an element of $\mathbb{B}$. Recall from @thm:fpos-completion the map $e: \mathbb{P} \to \mathbb{B}$ into the completion. Here $\neg U = \{q : q \perp u \text{ for all } u \in U\}$.

::: proposition prop:fnam-boolean-rules (Rules for Boolean values)
Let $\varphi$ and $\psi$ be statements of the forcing language.

1. $e(p) \le \lVert \varphi \rVert$ if and only if $p \Vdash \varphi$.
2. $\lVert \neg \varphi \rVert = \neg \lVert \varphi \rVert$, $\lVert \varphi \wedge \psi \rVert = \lVert \varphi \rVert \wedge \lVert \psi \rVert$ and $\lVert \varphi \vee \psi \rVert = \lVert \varphi \rVert \vee \lVert \psi \rVert$.
3. $\lVert \forall x\, \varphi(x) \rVert = \bigwedge_\tau \lVert \varphi(\tau) \rVert$ and $\lVert \exists x\, \varphi(x) \rVert = \bigvee_\tau \lVert \varphi(\tau) \rVert$, where $\tau$ runs over $M^{\mathbb{P}}$.
4. If $G$ is generic on $\mathbb{P}$ over $M$, then $\varphi$ is true in $M[G]$ if and only if $G \cap \lVert \varphi \rVert \ne \emptyset$.
:::

::: proof
*Part 1.* The set $\lVert \varphi \rVert$ is regular open. So it contains $e(p) = \neg \neg \mathord{\downarrow} p$ if and only if it contains $\mathord{\downarrow} p$, and this means $p \Vdash \varphi$.

*Parts 2 and 3.* By @cor:fnam-rules, $p \Vdash \neg \varphi$ if and only if no $q \le p$ is in $\lVert \varphi \rVert$. Since $\lVert \varphi \rVert$ is open, this says that $p$ is incompatible with all its members. In $\mathbb{B}$ meets are intersections, so the rules for $\wedge$ and $\forall$ are those of @lem:fnam-forces-rules. The join of a family of regular open sets is $\neg \neg$ of the union, the set of the $p$ such that the union is dense below $p$. This is the rule for $\vee$ and $\exists$. The sets $\lVert \varphi(\tau) \rVert$ form a set in $M$, since they are elements of $\mathbb{B}$.

*Part 4.* This is @thm:fnam-truth.
:::

For $\mathbb{P} = \{\mathbb{1}, a, b\}$ the algebra $\mathbb{B}$ has the four elements $\emptyset$, $\{a\}$, $\{b\}$ and $\mathbb{P}$. The name $\tau = \{(\emptyset, a)\}$ has $\lVert \tau = \check{0} \rVert = \{b\}$ and $\lVert \tau = \check{1} \rVert = \{a\}$. The join of the two is $\mathbb{P}$, although no condition except $a$ and $b$ decides which of the two equations holds.

So "$\varphi$ is forced by $p$" is an inequality in an algebra, and each statement has a truth value in $\mathbb{B}$. Values between $0$ and $1$ belong to statements that $\mathbb{1}$ does not decide.

## Forcing over the universe

The books often write "let $G$ be generic over $\mathbf{V}$". If each condition of $\mathbb{P}$ has two incompatible extensions, then no such filter exists: the set $\mathbb{P} \setminus G$ is dense (the proof of @prop:fpos-not-in-model). But the relation $\Vdash^*$ and the Boolean values make sense in $\mathbf{V}$. They speak only about names and conditions.

::: proposition prop:fnam-universe (Forcing over the universe)
For each axiom $\sigma$ of ZFC, ZFC proves: $\mathbb{1} \Vdash^* \sigma$ for every forcing poset $\mathbb{P}$. If $\mathbb{1} \Vdash^* \varphi$ and $\psi$ follows from $\varphi$ by logic, then $\mathbb{1} \Vdash^* \psi$.
:::

::: proof
Suppose that $\mathbb{1} \Vdash^* \sigma$ is false for some poset. By part 3 of @lem:fnam-star-rules there is a condition $p$ with $p \Vdash^* \neg \sigma$. So the sentence "there are $\mathbb{P}$ and $p \in \mathbb{P}$ with $p \Vdash^* \neg \sigma$" is true. By @cor:absm-ctm-parameters this sentence is true in a countable transitive model $M$ of a finite list that is as long as we want. Take such $\mathbb{P}, p \in M$ and a generic filter $G$ with $p \in G$. Then $\sigma$ is false in $M[G]$, against part 2 of @thm:fnam-zfc. The second claim has the same proof: otherwise a model $M[G]$ would satisfy $\varphi$ and $\neg \psi$.
:::

So "let $G$ be generic over $\mathbf{V}$, and work in $\mathbf{V}[G]$" can be read as a proof about $\Vdash^*$. Each sentence of the proof is forced by $\mathbb{1}$, or by the condition that the text has in $G$. Section 12.4 builds the model of names with Boolean values that belongs to this reading. In this volume we go on with countable models, because there the filter is a set that you can hold.

::: check chk:fnam-metatheory
1. A student says: "Forcing shows that ZFC does not prove CH, but only under the assumption that there is a countable transitive model of ZFC." What do you answer?
2. Is the statement "$x$ is finite" the same in $M$ and $M[G]$? And "$x$ is the set of all subsets of $\omega$"?
3. For $\operatorname{Fn}(\omega, 2)$, describe the set $\lVert \check{0} \in \dot{c} \rVert$ and its complement in $\mathbb{B}$.
4. Suppose that $\mathbb{1}$ forces neither $\varphi$ nor $\neg \varphi$. What do you know about $\lVert \varphi \rVert$?
:::
