---
title: Truth in a class
---

What does it mean that a sentence is true in $V_4$, or in a larger class $M$? We read each quantifier as a statement about the elements of $M$ only. This section makes that reading a formal operation on formulas. Then it shows how a class in which some axioms are true turns into a proof of consistency.

## The quantifiers of a class

All formulas are formulas of set theory (@def:zfc-formula): the only symbols besides the logical ones are $\in$ and $=$. A class $M$ is given by a formula $\mu(x)$, perhaps with some fixed sets as parameters, and $x \in M$ stands for $\mu(x)$ (@def:zfc-class). We write $\mathbf{V}$ for the class of all sets and $\mathbf{Ord}$ for the class of all ordinals.

::: definition def:absm-relativization (Relativization)
Let $M$ be a class and let $\varphi$ be a formula. The **relativization** $\varphi^M$ of $\varphi$ to $M$ is defined by recursion on $\varphi$.

1. $(x \in y)^M$ is $x \in y$, and $(x = y)^M$ is $x = y$.
2. $(\neg \varphi)^M$ is $\neg \varphi^M$, and $(\varphi \wedge \psi)^M$ is $\varphi^M \wedge \psi^M$. The other connectives follow the same rule.
3. $(\exists x\, \varphi)^M$ is $\exists x\, (x \in M \wedge \varphi^M)$, and $(\forall x\, \varphi)^M$ is $\forall x\, (x \in M \to \varphi^M)$.

For $a_1, \dots, a_n \in M$ we say that $\varphi(a_1, \dots, a_n)$ is *true in* $M$, or *holds in* $M$, if $\varphi^M(a_1, \dots, a_n)$ is true.
:::

The variables that are bound in $\varphi$ must differ from the variables in the formula $\mu$ of $M$. We rename them first if they do not. We write $\exists x \in M$ and $\forall x \in M$ for the two quantifiers in part 3. @fig:absm-relativization shows the operation on the tree of a formula.

::: figure fig:absm-relativization {fig=f9-absm-relativization width=0.95}
Left: the formula $\forall x\, \exists y\, (x \in y)$ as a tree. Right: its relativization to $M$. Each quantifier gets one new node, in colour, that keeps its variable inside $M$. The atomic formula at the leaf stays as it is.
:::

An abbreviation must be written out before we relativize it. For example, $x \subseteq y$ stands for $\forall z\, (z \in x \to z \in y)$. So $(x \subseteq y)^M$ says that each element of $x$ *that is in $M$* is an element of $y$. A set that looks like a subset from inside $M$ can fail to be one. The same can happen to equality of sets.

::: example ex:absm-look-equal (Two sets that look equal)
Let $M = \{0, 1, \{0, 2\}\}$, where $0 = \emptyset$, $1 = \{0\}$ and $2 = \{0, 1\}$. The set $M$ has three elements. We compute the elements of each of them that are in $M$.

- $0$ has no element.
- $1$ has the element $0$, which is in $M$.
- $\{0, 2\}$ has the elements $0$ and $2$. Only $0$ is in $M$.

So the two sets $1$ and $\{0, 2\}$ are different, but they have the same elements in $M$. The axiom of extensionality is false in $M$. Also $(\{0, 2\} \subseteq 1)^M$ is true, while $\{0, 2\} \subseteq 1$ is false. The cause is that $M$ is not transitive: $2 \in \{0, 2\} \in M$, but $2 \notin M$. If we add $2$, we get the transitive set $\{0, 1, 2, \{0, 2\}\}$. In it the four elements differ also from inside, and extensionality is true.
:::

Almost all models of this volume are transitive, and Section 1.3 shows what this gives.

## Two meanings of "model"

We say that $M$ is a *model* of a list of axioms if each of them is true in $M$. For an infinite list, as the axioms of ZFC, this needs care, since "true" is used in two ways.

*For a class $M$.* The statement "$M$ is a model of ZFC" is not one sentence of set theory. It is a scheme: for each axiom $\sigma$ of ZFC we have the sentence $\sigma^M$, and we claim a proof of each of them. A class that is not a set is never an object of the theory, and no formula collects all these sentences into one. This is the theorem of Tarski on truth (@thm:inc-tarski) in the case $M = \mathbf{V}$.

*For a set $M$.* Now $(M, \in)$ is a structure in the sense of @def:fol-structure, and it is an element of $\mathbf{V}$. Formulas can be coded by sets, for example by hereditarily finite sets. Satisfaction (@def:fol-satisfaction) is then defined by one recursion on the codes, and "$(M, \in) \models \varphi$" is one formula with the two variables $M$ and $\varphi$. So for a set $M$ the sentence "$(M, \in)$ is a model of ZFC" is a single sentence of set theory. It speaks about all the axioms at the same time.

::: lemma lem:absm-two-readings (The two readings agree)
Let $\varphi(x_1, \dots, x_n)$ be a formula, and let $\ulcorner \varphi \urcorner$ be its code. ZF proves: for each nonempty set $M$ and all $a_1, \dots, a_n \in M$,
$$ \varphi^M(a_1, \dots, a_n) \iff (M, \in) \models \ulcorner \varphi \urcorner [a_1, \dots, a_n] . $$
:::

::: proof
We use induction on the length of $\varphi$. For an atomic formula both sides say $a_i \in a_j$ or $a_i = a_j$. The steps for the connectives use the clauses of satisfaction for the connectives. For $\varphi = \exists x\, \psi$, the left side says that some $a \in M$ has $\psi^M(a, a_1, \dots, a_n)$. The right side says that some $a \in M$ has $(M, \in) \models \ulcorner \psi \urcorner [a, a_1, \dots, a_n]$. These agree by the hypothesis for $\psi$.
:::

This lemma is a scheme too, one theorem for each $\varphi$. We use it without comment: for a set $M$ and one given formula, "true in $M$" has one meaning. The difference comes back in Section 1.7. There, ZFC proves that each finite list of its axioms has a certain model, and it does not prove that one model works for all the axioms.

::: example ex:absm-two-axioms (The same model, two theorems)
Let $M = V_\omega$. For the axiom of pairing we have the theorem "$(\text{pairing})^{V_\omega}$" of ZFC. There is one such theorem for each axiom of ZFC except infinity (@thm:zfc-hf-model). Since $V_\omega$ is a set, ZFC also proves one single sentence: for each code $\sigma$ of an axiom of ZFC other than infinity, $(V_\omega, \in) \models \sigma$. For the class $\mathrm{WF}$ of Section 1.6 only the first form exists.
:::

## Consistency from a class

Now let $S$ and $T$ be theories, that is, sets of sentences, in the language of set theory. $T$ is consistent if no contradiction can be derived from it (@def:fnd-consistent-theory). We want to show that $S$ is consistent. By Gödel's second theorem we cannot expect a proof from nothing. But we can compare $S$ with a theory $T$ that we trust already.

::: theorem thm:absm-relative-consistency (Relative consistency)
Let $S$ and $T$ be theories in the language of set theory, and let $N$ be a class given by a formula $\nu(x)$ without parameters. Suppose that $T$ proves $\exists x\, (x \in N)$, and that $T$ proves $\sigma^N$ for each axiom $\sigma$ of $S$. If $S$ is inconsistent, then $T$ is inconsistent.
:::

The hypothesis speaks about proofs in $T$, and the conclusion does too. So the theorem says nothing about sets. It is a statement on finite strings of symbols, and its proof is a rule that turns one finite proof into another. Arithmetic is enough to carry it out.

::: proof
We use natural deduction as in F2, Chapter 6. The language has no function symbols, so each term is a variable. For a finite set $W$ of variables, let $\nu(W)$ be the set of the assumptions $\nu(w)$ with $w \in W$, and let $\Gamma^N$ be the set of the relativizations of the formulas of $\Gamma$.

*Claim.* If there is a derivation of $\varphi$ from $\Gamma$, then there is a finite set $W$ of variables and a derivation of $\varphi^N$ from $\Gamma^N \cup \nu(W)$.

We use induction on the derivation and look at its last rule. If $\varphi \in \Gamma$, there is nothing to do. Relativization does not touch the connectives and the atomic formulas. So the rules for the connectives and for equality stay rules after it. We take the union of the sets $W$ of the premises. Four rules are left.

- *From $\forall x\, \varphi$ infer $\varphi[y/x]$.* We have a derivation of $\forall x\, (\nu(x) \to \varphi^N)$. It gives $\nu(y) \to \varphi^N[y/x]$, and then $\varphi^N[y/x]$ when we add $y$ to $W$.
- *From $\varphi$ infer $\forall x\, \varphi$*, where $x$ is not free in $\Gamma$. We have a derivation of $\varphi^N$ from $\Gamma^N \cup \nu(W)$. We discharge $\nu(x)$ and get $\nu(x) \to \varphi^N$ from $\Gamma^N \cup \nu(W \setminus \{x\})$. The variable $x$ is not free in these assumptions, so we may infer $\forall x\, (\nu(x) \to \varphi^N)$.
- *From $\varphi[y/x]$ infer $\exists x\, \varphi$.* We add $y$ to $W$ and infer $\exists x\, (\nu(x) \wedge \varphi^N)$.
- *From $\exists x\, \varphi$ and a derivation of $\psi$ from $\varphi$ and $\Gamma$, infer $\psi$*, where $x$ is not free in $\psi$ and $\Gamma$. The derivation of $\psi^N$ uses $\varphi^N$, $\nu(W)$ and $\Gamma^N$. Both $\varphi^N$ and, if $x \in W$, also $\nu(x)$ follow from the one assumption $\nu(x) \wedge \varphi^N$. So the same rule applies to $\exists x\, (\nu(x) \wedge \varphi^N)$, and $x$ leaves $W$.

This proves the claim. Now let $S$ be inconsistent. A derivation of a contradiction uses only finitely many axioms $\sigma_1, \dots, \sigma_k$ of $S$. The claim gives a derivation of the same contradiction $\bot$ from $\sigma_1^N, \dots, \sigma_k^N$ and $\nu(w_1), \dots, \nu(w_m)$. The formulas $\sigma_i^N$ are sentences, so $w_1$ is free only in $\nu(w_1)$. From $\exists x\, \nu(x)$ we get $\bot$ without the assumption $\nu(w_1)$, by the last rule above. We repeat this for $w_2, \dots, w_m$. So $\bot$ has a derivation from $\sigma_1^N, \dots, \sigma_k^N$ and $\exists x\, \nu(x)$. All of these are theorems of $T$, so $T$ is inconsistent.
:::

The theorem is mostly used in the other direction: if $T$ is consistent, then $S$ is consistent. There is also a short proof by models. If $T$ is consistent, it has a model $\mathfrak{B}$ by the completeness theorem (@thm:henk-completeness), and the elements of $\mathfrak{B}$ that satisfy $\nu$ form a model of $S$. This proof is a good picture, but it uses infinite sets to prove a fact on finite proofs. The proof above gives more. A person who finds a contradiction in $S$ can compute one in $T$.

::: example ex:absm-infinity-independent (The axiom of infinity cannot be proved)
Let $T$ be ZFC, and let $S$ be ZFC with the axiom of infinity replaced by its negation. Let $N = V_\omega$. ZFC proves that $V_\omega$ is not empty, and it proves $\sigma^{V_\omega}$ for each axiom $\sigma$ of $S$ (@thm:zfc-hf-model). So if ZFC is consistent, then $S$ is consistent. Thus the other axioms of ZFC do not prove the axiom of infinity, unless ZFC is inconsistent.

In the same way $V_{\omega + \omega}$ shows that the other axioms do not prove replacement (@prop:cum-zermelo-model). To be exact, we should name one false case of replacement, and we do it: the case of the map $n \mapsto \omega + n$ for $n \in \omega$.
:::

The volume has three uses of this method. In Section 1.6, $N$ is the class of the well-founded sets, and $S$ adds the axiom of foundation. In Chapter 2, $N$ is the constructible universe $\mathbf{L}$. That class is of the following kind.

::: definition def:absm-inner-model (Inner model)
An **inner model** is a transitive class $N$ with $\mathbf{Ord} \subseteq N$ such that each axiom of ZF is true in $N$.
:::

"Each axiom of ZF is true in $N$" is a scheme here, by the first of the two meanings above. The smallest example of the definition is $\mathbf{L}$, as Section 2.5 proves, and the largest one is $\mathbf{V}$. Inner models cannot be used for the negation of CH. If $\mathbf{V} = \mathbf{L}$, then $\mathbf{V}$ is the only inner model, and CH is true in it. So ZFC does not prove that some inner model satisfies the negation of CH, unless ZFC is inconsistent. For that we need the third use of the method, in which $N$ is replaced by an extension of a countable set.

::: check chk:absm-relativization
1. Write out $\varphi^M$ for the formula $\varphi$: $\exists y\, \forall z\, (z \in y \leftrightarrow z \subseteq x)$. Write out the sign $\subseteq$ first.
2. Is "there is an empty set" true in the set $M = \{1, \{1\}\}$?
3. Which hypothesis of @thm:absm-relative-consistency fails for the class $N = \emptyset$? Which of the relativized axioms are true for this $N$?
:::
