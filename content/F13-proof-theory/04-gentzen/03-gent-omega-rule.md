---
title: A rule with infinitely many premises
---

We now define the calculus with the infinite rule. It has only closed formulas, and it knows the value of each closed term. We work in set theory as in F3, since the derivations are infinite objects. Section 4.8 will replace them by finite names.

## Closed formulas and values

A closed term $t$ of $\mathcal{L}_A(X)$ has a value, a natural number. The terms $S(0) + S(0)$ and $S(S(0))$ are different, but in arithmetic we do not want to distinguish them. So we replace each closed term by its numeral. The *value form* of a closed formula $A$ is the formula in which each closed term that is not part of a larger closed term is replaced by the numeral of its value. For example,
$$ \forall x \, \bigl( (\bar{1} + \bar{1}) \cdot x = x + x \bigr) \quad \text{has the value form} \quad \forall x \, ( \bar{2} \cdot x = x + x ) . $$
A formula and its value form are true in the same structures $(\mathbb{N}, M)$, and they have the same rank. The value form of $\neg A$ is the negation of the value form of $A$.

Let $A(x)$ be a formula with no other free variable. We write $A(n)$ for the value form of $A(\bar{n})$. If $t$ is a closed term with the value $n$, then the value form of $A(t)$ is $A(n)$, because the value of a term depends only on the values of its parts. So terms with equal values give the same formula, and we do not need rules for equality.

In the rest of this chapter the formulas in infinite derivations are closed formulas in value form. Their literals are of two kinds. A literal without $X$, such as $\bar{2} = \bar{3}$ or $\bar{0} < \bar{1}$ or $\top$, is true or false, and a machine can see which. The literals $X(n)$ and $\neg X(n)$ are neither, since $X$ is any set.

## The rules

::: definition def:gent-omega-rule (Infinite calculus) {lean="none: planned in math3-lean for a calculus as an inductive type"}
A *sequent* is a finite set $\Gamma$ of closed formulas of $\mathcal{L}_A(X)$ in negation normal form and in value form. The *infinite calculus* has these rules.

1. *Axiom.* $\Gamma$ is an axiom if it contains a true literal without $X$, or if it contains $X(n)$ and $\neg X(n)$ for some $n$.
2. *And.* From $\Gamma, A$ and $\Gamma, B$ infer $\Gamma, A \wedge B$.
3. *Or.* From $\Gamma, A$ infer $\Gamma, A \vee B$, and from $\Gamma, B$ infer $\Gamma, A \vee B$.
4. *The* **ω-rule**. From $\Gamma, A(n)$ for all $n \in \mathbb{N}$ infer $\Gamma, \forall x \, A(x)$.
5. *Exists.* From $\Gamma, A(n)$ for one number $n$ infer $\Gamma, \exists x \, A(x)$.
6. *Cut.* From $\Gamma, C$ and $\Gamma, \neg C$ infer $\Gamma$.

For an ordinal $\alpha$ and a number $\rho$ we define $\vdash^{\alpha}_{\rho} \Gamma$ by recursion on $\alpha$. It holds if $\Gamma$ is an axiom. It also holds if $\Gamma$ is the conclusion of one of the rules 2 to 6 and each premise $\Gamma_i$ has an ordinal $\alpha_i < \alpha$ with $\vdash^{\alpha_i}_{\rho} \Gamma_i$. If this rule is a cut, the cut formula must have a rank less than $\rho$.
:::

We read $\vdash^{\alpha}_{\rho} \Gamma$ as "$\Gamma$ has a derivation of height at most $\alpha$ with a cut rank of at most $\rho$". Main formulas, minor formulas and cut formulas are named as in @def:focl-calculus. @fig:gent-omega-rule shows a step by the ω-rule.

::: figure fig:gent-omega-rule {fig=f13-gent-omega-rule width=0.95}
The ω-rule. One conclusion has infinitely many premises, one for each number. Here the premise number $n$ has a derivation of the height $2n$. No finite number is above all these heights, and the smallest ordinal above them is $\omega$.
:::

An **infinitary derivation** is a tree that belongs to this relation. Each node carries a sequent, the leaves are axioms, and each other node follows from the nodes above it by a rule. The node has an ordinal, and the ordinals of the nodes above it are smaller. So no branch goes up for ever, and the tree is well-founded. From $\vdash^{\alpha}_{\rho} \Gamma$ we get such a tree by recursion from the root. The formulas can be put into a list, and so can the instances of the rules. At a node with $\vdash^{\beta}_{\rho} \Delta$ take the first instance in the list that shows this, and give each premise its least possible ordinal. The list makes the choices, so the axiom of choice is not needed. The definition of the relation uses transfinite recursion (@thm:tfr-recursion). Proofs about it are inductions on $\alpha$.

::: example ex:gent-left-identity (The formula $\forall x \, (0 + x = x)$)
In $\mathsf{PA}$ this sentence needs an induction. In the infinite calculus the premise number $n$ of the ω-rule is $\bar{n} = \bar{n}$, since $\bar{0} + \bar{n}$ has the value $n$. This is a true literal, so each premise is an axiom. We get
$$ \vdash^{1}_{0} \forall x \, (0 + x = x) . $$
The derivation has infinitely many leaves and the height 1. No induction and no cut is used. The axioms Q4 and Q5 are not used either, because the calculus computes with $+$ by itself.
:::

A finite being cannot use the ω-rule to find out something new. To check one step by this rule, one has to check infinitely many premises. The infinite calculus is a tool to study proofs and not a method to make them.

## First properties

::: lemma lem:gent-inversion (Weakening and inversion) {lean="none: planned in math3-lean for a calculus as an inductive type"}
Let $\alpha$ be an ordinal and $\rho$ a number.

1. If $\vdash^{\alpha}_{\rho} \Gamma$, $\Gamma \subseteq \Delta$, $\alpha \le \beta$ and $\rho \le \sigma$, then $\vdash^{\beta}_{\sigma} \Delta$.
2. If $\vdash^{\alpha}_{\rho} \Gamma, A \wedge B$, then $\vdash^{\alpha}_{\rho} \Gamma, A$ and $\vdash^{\alpha}_{\rho} \Gamma, B$.
3. If $\vdash^{\alpha}_{\rho} \Gamma, \forall x \, A(x)$, then $\vdash^{\alpha}_{\rho} \Gamma, A(n)$ for each $n$.
4. If $\vdash^{\alpha}_{\rho} \Gamma, A \vee B$, then $\vdash^{\alpha}_{\rho} \Gamma, A, B$.
5. If $\vdash^{\alpha}_{\rho} \Gamma, L$ for a false literal $L$ without $X$, then $\vdash^{\alpha}_{\rho} \Gamma$.
:::

::: proof
All parts are inductions on $\alpha$. They follow the proof of @lem:focl-inversion, and there are no eigenvariables to care for.

1. An axiom stays an axiom with more formulas. In a step by a rule add the formulas of $\Delta$ to each premise, by the hypothesis. The condition $\alpha_i < \beta$ follows from $\alpha_i < \alpha$.

2, 3 and 4. We write out part 3. If $\Gamma, \forall x \, A(x)$ is an axiom, the literals that make it an axiom are in $\Gamma$, so $\Gamma, A(n)$ is an axiom. Next, suppose that the last rule is the ω-rule with the main formula $\forall x \, A(x)$. With weakening, its premise number $n$ gives $\vdash^{\alpha_n}_{\rho} \Gamma, \forall x \, A(x), A(n)$ with $\alpha_n < \alpha$. By the hypothesis we can replace $\forall x \, A(x)$ by $A(n)$, which is there already. So $\vdash^{\alpha_n}_{\rho} \Gamma, A(n)$, and part 1 gives the height $\alpha$. In the last case the main formula is another one, or the rule is a cut. Then replace $\forall x \, A(x)$ by $A(n)$ in each premise, by the hypothesis, and use the same rule. The heights $\alpha_i$ do not change. For $A \wedge B$ and $A \vee B$ the proof is the same.

5. No rule has a literal as its main formula, and $L$ does not make a sequent an axiom. So remove $L$ from each premise by the hypothesis, and use the same rule.
:::

The ω-rule has a simple justification.

::: proposition prop:gent-omega-sound (The rules keep truth) {lean="none: planned in math3-lean for a calculus as an inductive type"}
If $\vdash^{\alpha}_{\rho} \Gamma$, then for each $M \subseteq \mathbb{N}$ some formula of $\Gamma$ is true in $(\mathbb{N}, M)$.
:::

::: proof
We fix $M$ and use induction on $\alpha$. An axiom has a true literal, since one of $X(n)$ and $\neg X(n)$ is true. For the ω-rule suppose that no formula of $\Gamma$ is true. By the hypothesis each premise $\Gamma, A(n)$ has a true formula, so $A(n)$ is true. This holds for all $n$, and so $\forall x \, A(x)$ is true. For the rule for $\exists$, if $A(n)$ is true, then so is $\exists x \, A(x)$. The rules for $\wedge$ and $\vee$ are clear. For a cut, one of $C$ and $\neg C$ is false, so the premise with the false one has a true formula in $\Gamma$.
:::

For example, $0 = 1$ has no derivation in the infinite calculus. If we now show that each theorem of $\mathsf{PA}$ has an infinite derivation, then $\mathsf{PA}$ is consistent. The next section does this, and it is not hard. But this argument is the first plan of @sec:gent-opening again, a proof with truth. The infinite derivations are worth their price only if we look at their heights and at their cuts.

## What the height does not say

::: theorem thm:gent-omega-complete (True sentences without $X$) {lean="none: planned in math3-lean for a calculus as an inductive type"}
Let $A$ be a closed formula without $X$ in value form that is true in $\mathbb{N}$. Then $\vdash^{\operatorname{rk}(A)}_{0} A$.
:::

::: proof
We use induction on the rank. A true literal is an axiom. If $B \wedge C$ is true, then $B$ and $C$ are true, and the hypothesis with weakening gives derivations of the heights $\operatorname{rk}(B)$ and $\operatorname{rk}(C)$. Both are smaller than $\operatorname{rk}(B \wedge C)$. If $B \vee C$ is true, use the rule for a true part. If $\exists x \, B(x)$ is true, then $B(n)$ is true for some $n$, and its rank is $\operatorname{rk}(\exists x \, B(x)) - 1$. If $\forall x \, B(x)$ is true, then each $B(n)$ is true, and each has a derivation of the height $\operatorname{rk}(B)$. The ω-rule gives the claim.
:::

So the infinite calculus derives all true sentences of arithmetic, by derivations without cuts and with *finite* heights. Take an open question of number theory. The sentence or its negation has a derivation of the height 5 or so, and we do not know which of the two. By @thm:inc-first no consistent theory with a computable list of axioms can do this. There is no contradiction, because the derivations of the theorem are not given by a program. To find them, one has to know which sentences are true.

For the height this is bad news. If $A$ is true and has no $X$, its rank is enough as a height, and the rank counts only the quantifiers and connectives on a longest path from $A$ down to a literal. It says nothing about the difficulty of $A$. With $X$ it is different: truth in one structure is no help, and a derivation has to work for all sets. Section 4.6 shows that $\mathrm{TI}_\sqsubset(X)$ needs a large height if $\sqsubset$ is long. This is the second reason for the set variable.

::: pitfall pit:gent-omega-rule (Two readings of "for each number")
In $\mathsf{PA}$ it can happen that $A(\bar{0}), A(\bar{1}), A(\bar{2}), \dots$ are all theorems and that $\forall x \, A(x)$ is not. The formula "$x$ is not the code of a proof of $\bot$ in $\mathsf{PA}$" is an example, if $\mathsf{PA}$ is consistent. So the ω-rule is not a rule of $\mathsf{PA}$, and $\mathsf{PA}$ cannot use it. It belongs to the calculus that we use to look at $\mathsf{PA}$ from outside.
:::

::: check chk:gent-omega-rule

1. Give a derivation of $\forall x \, \exists y \, (x < y)$ in the infinite calculus. What is its height?
2. Is $\forall x \, X(x), \; \exists x \, \neg X(x)$ derivable without cuts? Give a height.
3. Why does part 5 of @lem:gent-inversion speak only about literals without $X$?
4. Let $A(n)$ have a derivation of height $n$ for each $n$, and no smaller one. What is the height of $\forall x \, A(x)$ by the ω-rule?
:::
