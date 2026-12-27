---
title: One-sided sequents
---

Gentzen's sequents have two sides, and his calculus has a rule on the left and a rule on the right for each sign. In classical logic this is twice the work that we need. A sequent $A_1, \dots, A_n \Rightarrow B_1, \dots, B_m$ says the same as the disjunction of $\neg A_1, \dots, \neg A_n, B_1, \dots, B_m$. So we can put all formulas on one side. Then one rule for each sign is enough, if negation is not a sign but an operation.

## Negation as an operation

As in F2, a formula is built over a first-order language, and equality is a logical sign. Variables bound by a quantifier have no names of their own: in this chapter two formulas that differ only in the names of their bound variables are the same formula. So $A[t/x]$ always makes sense. If a variable of $t$ would get bound, we first change the bound name in $A$.

::: definition def:focl-negation-normal-form (Negation normal form)
A *literal* is $\top$, $\bot$, an atom $P(\vec t\,)$ or $t = u$, or one of $\neg P(\vec t\,)$ and $t \neq u$. The formulas in **negation normal form** are built from the literals with $\wedge$, $\vee$, $\forall$ and $\exists$. The *negation* $\neg A$ of such a formula is defined by
$$ \begin{aligned} & \neg \top = \bot, \quad \neg \bot = \top, \quad \neg\neg P(\vec t\,) = P(\vec t\,), \quad \neg (t \neq u) = (t = u), \\ & \neg (A \wedge B) = \neg A \vee \neg B, \quad \neg (A \vee B) = \neg A \wedge \neg B, \quad \neg \forall x \, A = \exists x \, \neg A, \quad \neg \exists x \, A = \forall x \, \neg A. \end{aligned} $$
The *rank* $\operatorname{rk}(A)$ is $0$ for a literal, $\max(\operatorname{rk}(A), \operatorname{rk}(B)) + 1$ for $A \wedge B$ and $A \vee B$, and $\operatorname{rk}(A) + 1$ for $\forall x \, A$ and $\exists x \, A$.
:::

A [[negation-normal-form|formula in negation normal form]] has negation signs in front of atoms only. For example, $\neg \forall x \, (P(x) \wedge \neg Q(x))$ is the formula $\exists x \, (\neg P(x) \vee Q(x))$ of rank 2. Two facts follow by induction on $A$: $\neg\neg A$ is the same formula as $A$, and $\neg A$ has the rank of $A$. Both will be used in each argument about cuts. We write $A \to B$ for $\neg A \vee B$.

A formula $\varphi$ of F2, where $\neg \varphi$ stands for $\varphi \to \bot$, has a translation $\varphi^*$ into negation normal form. Atoms and $\bot$ stay, $(\varphi \to \bot)^*$ is $\neg \varphi^*$, $(\varphi \to \psi)^*$ is $\neg \varphi^* \vee \psi^*$ for $\psi \neq \bot$, and the translation goes through $\wedge$, $\vee$, $\forall$ and $\exists$. In the other direction we read $\neg P(\vec t\,)$ as $P(\vec t\,) \to \bot$ and $\top$ as $\bot \to \bot$. In this reading, $\varphi$ and $\varphi^*$ follow from each other by natural deduction, and so do $\neg A$ and $A \to \bot$. The proofs are inductions on the formula. They use the laws of De Morgan, the law of double negation, and @prop:fnd-quantifier-negation for the quantifiers.

## The six rules

::: definition def:focl-calculus (One-sided sequent calculus)
A *sequent* is a finite set $\Gamma$ of formulas in negation normal form. We write $\Gamma, A$ for $\Gamma \cup \{A\}$; the formula $A$ may be in $\Gamma$ already. The **one-sided sequent calculus** has these rules.

1. *Axiom.* $\Gamma$ is an axiom if the literals of $\Gamma$ are valid together: in each structure and for each assignment, one of them is true.
2. *And.* From $\Gamma, A$ and $\Gamma, B$ infer $\Gamma, A \wedge B$.
3. *Or.* From $\Gamma, A$ infer $\Gamma, A \vee B$, and from $\Gamma, B$ infer $\Gamma, A \vee B$.
4. *For all.* From $\Gamma, A[y/x]$ infer $\Gamma, \forall x \, A$, if the variable $y$ is not free in $\Gamma, \forall x \, A$.
5. *Exists.* From $\Gamma, A[t/x]$ infer $\Gamma, \exists x \, A$, for each term $t$.
6. *Cut.* From $\Gamma, C$ and $\Gamma, \neg C$ infer $\Gamma$.

A *derivation* is a finite tree of sequents in which each step is an instance of a rule. In rules 2 to 5 the new formula of the conclusion is the *main formula*, and the formulas that it replaces are the *minor formulas*. The variable $y$ in rule 4 is the *eigenvariable*, and $C$ in rule 6 is the *cut formula*.
:::

::: figure fig:focl-rules {fig=f13-focl-rules width=1.0}
The six rules of the calculus. The premises stand above the bar and the conclusion below it. The axiom has no premise, and the rule for $\vee$ has two forms, one for each part.
:::

A sequent stands for the disjunction of its formulas, so a comma means "or". The [[one-sided-sequent-calculus]] has no rule that adds a formula and no rule that joins two copies. The first will be a lemma. The second is part of the definition, because sequents are sets. For the rule for $\exists$ with $\Gamma$ containing $\exists x \, A$ this gives the step
$$ \dfrac{\Gamma, \exists x \, A, A[t/x]}{\Gamma, \exists x \, A} $$
which keeps the main formula for later use with another term. We say that the main formula is *kept*. All rules with a main formula may keep it.

::: example ex:focl-two-terms (The same formula used twice)
Let $D$ be the sentence $\exists x \, (P(x) \to P(f(x)))$, which is $\exists x \, (\neg P(x) \vee P(f(x)))$. Here is a derivation of $D$, written from the conclusion up. Each line is the premise of the line before it.

| Line | Sequent | Rule that infers it |
| --- | --- | --- |
| 1 | $D$ | exists, with the term $c$ |
| 2 | $D, \ \neg P(c) \vee P(f(c))$ | or, second part |
| 3 | $D, \ P(f(c))$ | exists, with the term $f(c)$ |
| 4 | $D, \ P(f(c)), \ \neg P(f(c)) \vee P(f(f(c)))$ | or, first part |
| 5 | $D, \ P(f(c)), \ \neg P(f(c))$ | axiom |

Line 2 keeps $D$, and line 3 uses it again. In line 5 the literals are $P(f(c))$ and $\neg P(f(c))$. They are valid together, and $D$ plays no part in the axiom.
:::

## The axioms can be checked

The definition of an axiom speaks about all structures. For literals this is a question about finitely many terms.

::: lemma lem:focl-axioms (Valid sets of literals) {lean="none: the axioms of the calculus in this form are not in Mathlib"}
Let $\Lambda$ be a finite set of literals, and let $S$ be the set of all terms in $\Lambda$ and their subterms. Let $\sim$ be the least equivalence relation on $S$ such that $t \sim u$ whenever $t \neq u$ is in $\Lambda$, and $f(\vec t\,) \sim f(\vec u)$ whenever both terms are in $S$ and $t_i \sim u_i$ for each $i$. Then $\Lambda$ is valid if and only if one of these holds:

1. $\top$ is in $\Lambda$;
2. $\Lambda$ contains an equation $t = u$ with $t \sim u$;
3. $\Lambda$ contains literals $P(\vec t\,)$ and $\neg P(\vec u)$ with $t_i \sim u_i$ for each $i$.
:::

::: proof
Suppose that in some structure and for some assignment all members of $\Lambda$ are false. Then $t$ and $u$ have the same value whenever $t \neq u$ is in $\Lambda$. The relation "same value" on $S$ is an equivalence relation, and it goes through function symbols. So it contains $\sim$. Hence none of the three conditions holds: an equation as in 2 would be true, and of two literals as in 3 one would be true.

Now suppose that none of the three conditions holds. We build a structure in which all members of $\Lambda$ are false. Its universe consists of the classes $[t]$ of $\sim$ and one more point $*$. A function symbol $f$ sends $([t_1], \dots, [t_n])$ to $[f(t_1, \dots, t_n)]$ if this can be done with $f(t_1, \dots, t_n)$ in $S$. The choice of the $t_i$ does not matter, by the definition of $\sim$. All other values of $f$ are $*$. A constant or a variable in $S$ has its class as value, and the others have the value $*$. Then each term $t$ in $S$ has the value $[t]$. Let $P$ be true for the tuples $([u_1], \dots, [u_n])$ such that $\neg P(\vec u)$ is in $\Lambda$, and for no others. Now check the members of $\Lambda$. A literal $t \neq u$ is false since $[t] = [u]$. A literal $t = u$ is false since 2 fails. A literal $\neg P(\vec u)$ is false by the choice of $P$, and $P(\vec t\,)$ is false since 3 fails. And $\top$ is not in $\Lambda$, while $\bot$ is false.
:::

So a program can check an axiom: it computes $\sim$ by the method of congruence closure (@alg:henk-congruence-closure). We note four consequences.

- (a) If a set of literals is valid, then so is each larger set, and so is each set that we get by a substitution of terms for free variables.
- (b) If $\Lambda, L$ and $\Lambda, \neg L$ are valid for a literal $L$, then $\Lambda$ is valid.
- (c) If $=$ does not occur in $\Lambda$, then $\Lambda$ is valid only if it contains $\top$ or a pair $P(\vec t\,), \neg P(\vec t\,)$.
- (d) If $\Lambda$ has an equation $t = t$, or literals $t \neq u$, $\neg L[t/x]$, $L[u/x]$, then $\Lambda$ is valid.

For (b), take a structure and an assignment. One of $L$ and $\neg L$ is false, so a member of $\Lambda$ is true. Consequence (b) is a cut on a literal, already made inside the axioms. This is the reason for our wide definition. With the axioms $\Gamma, P, \neg P$ and $\Gamma, t = t$ only, the laws of equality would need axioms of their own, and cuts with these axioms could not be removed. Here all cuts will go, also with equality in the language.

## Height and cut rank

::: definition def:focl-height (Height and cut rank)
The *height* of a derivation is $0$ if it is an axiom, and otherwise $1$ more than the largest height of the derivations of the premises. We write
$$ \vdash^{a}_{\rho} \Gamma $$
if $\Gamma$ has a derivation of height at most $a$ in which each cut formula has a rank less than $\rho$. The least such $\rho$ for a given derivation is its **cut rank**.
:::

So $\vdash^{a}_{0} \Gamma$ says that there is a derivation without cuts of height at most $a$. If $a \le b$ and $\rho \le \sigma$, then $\vdash^{a}_{\rho} \Gamma$ gives $\vdash^{b}_{\sigma} \Gamma$. The derivation in @ex:focl-two-terms has height 4 and [[cut-rank]] 0. The numbers $a$ and $\rho$ are bounds; this makes the lemmas short to state. In F7 an axiom has height 1. Here it has height 0, and the bounds below are the reason.

::: lemma lem:focl-inversion (Weakening, substitution, inversion) {lean="none: the calculus is not in Mathlib"}
Let $a$ and $\rho$ be natural numbers.

1. (Weakening) If $\vdash^{a}_{\rho} \Gamma$ and $\Gamma \subseteq \Delta$, then $\vdash^{a}_{\rho} \Delta$.
2. (Substitution) If $\vdash^{a}_{\rho} \Gamma$ and $\sigma$ replaces free variables by terms, then $\vdash^{a}_{\rho} \Gamma\sigma$.
3. If $\vdash^{a}_{\rho} \Gamma, A \wedge B$, then $\vdash^{a}_{\rho} \Gamma, A$ and $\vdash^{a}_{\rho} \Gamma, B$.
4. If $\vdash^{a}_{\rho} \Gamma, \forall x \, A$, then $\vdash^{a}_{\rho} \Gamma, A[t/x]$ for each term $t$.
5. If $\vdash^{a}_{\rho} \Gamma, A \vee B$, then $\vdash^{a}_{\rho} \Gamma, A, B$.
:::

Parts 3 to 5 are *inversion*: they go through a rule from the conclusion to a premise. For $\vee$ this needs both parts, and for $\exists$ there is no such statement, since the sequent does not tell us the term. @fig:focl-inversion shows part 3.

::: figure fig:focl-inversion {fig=f13-focl-inversion width=1.0}
Inversion for $\wedge$. On the left is a derivation of $A \wedge B, \neg A \vee \neg B$ of height 2, where $A$ and $B$ are literals. In the middle and on the right are the two derivations that it gives, one for each part. The step for $\wedge$ is gone, and no derivation is higher than the first.
:::

::: proof
*Parts 1 and 2.* We prove both at once: if $\vdash^{a}_{\rho} \Gamma$ and $\Gamma\sigma \subseteq \Delta$, then $\vdash^{a}_{\rho} \Delta$. We use induction on $a$ and look at the last rule. If $\Gamma$ is an axiom, then $\Delta$ is an axiom by consequence (a).

Let the last rule be the one for $\forall$, with the main formula $\forall x \, A$ in $\Gamma$ and a premise $\Gamma', A[y/x]$, where $\Gamma' \subseteq \Gamma$. Choose a variable $z$ that is not free in $\Delta$. Let $\tau$ be the substitution that sends $y$ to $z$ and is equal to $\sigma$ on all other variables. Since $y$ is not free in $\Gamma$, we have $\Gamma\tau = \Gamma\sigma \subseteq \Delta$, and $A[y/x]\tau$ is $(A\sigma)[z/x]$. So $\tau$ sends the premise into $\Delta, (A\sigma)[z/x]$. By the induction hypothesis this sequent has a derivation of height at most $a - 1$. The formula $\forall x \, A\sigma$ is in $\Delta$, and $z$ is not free in $\Delta$, so the rule for $\forall$ gives $\Delta$.

For the other rules, $\sigma$ sends each premise $\Gamma', M$ with the minor formula $M$ into $\Delta, M\sigma$. The induction hypothesis derives these sequents, and the same rule infers $\Delta$. A substitution changes no rank, so the cut formulas keep their ranks.

*Part 3.* We use induction on $a$. We may assume that $A \wedge B$ is not in $\Gamma$; if it is, then $\Gamma, A$ contains the given sequent, and part 1 is enough. If the given sequent is an axiom, its literals are in $\Gamma$, and so $\Gamma, A$ is an axiom.

If $A \wedge B$ is the main formula of the last rule, the premise with $A$ lies in $\Gamma, A \wedge B, A$, where the rule may have kept the main formula. By part 1 we have $\vdash^{a-1}_{\rho} \Gamma, A, A \wedge B$, and the induction hypothesis for the context $\Gamma, A$ gives $\vdash^{a-1}_{\rho} \Gamma, A$.

In the last case another rule infers $\Gamma, A \wedge B$. Each premise lies in $\Gamma, A \wedge B, M$, where $M$ is its minor formula. By part 1 and the induction hypothesis for the context $\Gamma, M$, we have $\vdash^{a-1}_{\rho} \Gamma, A, M$. Then the same rule infers $\Gamma, A$. If the rule is the one for $\forall$, we first change its eigenvariable by part 2 to one that is not free in $\Gamma, A$. The proof for $B$ is the same.

*Parts 4 and 5.* The induction is the same, and only the case of the main formula changes. For $\forall x \, A$ the premise lies in $\Gamma, \forall x \, A, A[y/x]$. The variable $y$ is not free in $\Gamma, \forall x \, A$. We substitute $t$ for $y$ and get $\vdash^{a-1}_{\rho} \Gamma, \forall x \, A, A[t/x]$, and the induction hypothesis removes $\forall x \, A$. For $A \vee B$ the premise has one of $A$ and $B$. We add the other one by part 1 and use the induction hypothesis for the context $\Gamma, A, B$.
:::

The proof shows how sets work. A rule may keep its main formula, and then the premise still has the formula that we want to remove. The induction hypothesis removes it, at no cost in height. This is why we state the lemma for all contexts $\Gamma$ at once.

::: lemma lem:focl-identity (Each formula or its negation) {lean="none: the calculus is not in Mathlib"}
For each formula $A$ and each sequent $\Gamma$, $\vdash^{2 \operatorname{rk}(A)}_{0} \Gamma, A, \neg A$.
:::

::: proof
By part 1 of @lem:focl-inversion we may leave out $\Gamma$. We use induction on $r = \operatorname{rk}(A)$. For a literal the sequent is an axiom. Since $\neg\neg A = A$, we may assume for $r > 0$ that $A$ is $A_0 \wedge A_1$ or $\forall x \, B$.

If $A$ is $A_0 \wedge A_1$, the induction hypothesis gives $A_i, \neg A_i$ with height at most $2(r-1)$ for $i = 0, 1$. The rule for $\vee$ infers $A_i, \neg A_0 \vee \neg A_1$, and the rule for $\wedge$ infers $A_0 \wedge A_1, \neg A_0 \vee \neg A_1$. The height is at most $2(r-1) + 2 = 2r$.

If $A$ is $\forall x \, B$, take a variable $y$ that is not free in $A$. The induction hypothesis gives $B[y/x], \neg B[y/x]$. The rule for $\exists$ with the term $y$ infers $B[y/x], \exists x \, \neg B$. The rule for $\forall$ infers $\forall x \, B, \exists x \, \neg B$, since $y$ is not free in the conclusion.
:::

The order of the last two steps matters. After the step for $\exists$ the variable $y$ is gone from the second formula, and only then may the step for $\forall$ be made.

## The calculus and natural deduction

::: proposition prop:focl-equivalent (Same strength as natural deduction) {lean="none: neither calculus is in Mathlib"}
Let $\Gamma$ be a finite set of formulas of F2 and let $\varphi$ be a formula. Then $\Gamma \vdash \varphi$ in natural deduction if and only if the sequent that consists of $\varphi^*$ and the formulas $\neg \psi^*$ for $\psi$ in $\Gamma$ is derivable in the one-sided calculus.
:::

::: proof
We write $\neg\Gamma$ for the set of the formulas $\neg\psi^*$ with $\psi$ in $\Gamma$, and we leave out the stars.

*From natural deduction.* We use induction on the derivation, with $\Gamma$ the set of its open assumptions. At the end, weakening adds the other formulas.

- An assumption $\varphi$ gives $\neg\varphi, \varphi$, which @lem:focl-identity derives.
- The introduction rules for $\wedge$, $\vee$, $\forall$ and $\exists$ are the rules of the calculus. For ${\forall}\mathrm{I}$ the variable is not free in an open assumption, so it is not free in $\neg\Gamma, \forall x \, \varphi$.
- The rule ${\to}\mathrm{I}$ starts from $\neg\Gamma, \neg\varphi, \psi$. A step for $\vee$ replaces $\neg\varphi$ by $\neg\varphi \vee \psi$, and a second one replaces $\psi$ by the same formula. The rule RAA starts from $\neg\Gamma, \varphi, \bot$. A cut on $\bot$ with the axiom $\neg\Gamma, \varphi, \top$ removes $\bot$. After weakening, ${\bot}\mathrm{E}$ goes in the same way from $\neg\Gamma, \bot$ to $\neg\Gamma, \varphi$. So does ${\to}\mathrm{I}$ when $\psi$ is $\bot$, since then $(\varphi \to \psi)^*$ is $\neg\varphi$.
- The rules ${\wedge}\mathrm{E}$ and ${\forall}\mathrm{E}$ are parts 3 and 4 of @lem:focl-inversion.
- For ${\to}\mathrm{E}$, inversion turns $\neg\Gamma, \neg\varphi \vee \psi$ into $\neg\Gamma, \neg\varphi, \psi$. A cut on $\varphi$ with $\neg\Gamma, \varphi$ gives $\neg\Gamma, \psi$. For $\psi = \bot$ the cut comes at once, and weakening adds $\bot$.
- For ${\vee}\mathrm{E}$ we have $\neg\Gamma, \varphi_0 \vee \varphi_1$ and $\neg\Gamma, \neg\varphi_i, \psi$ for $i = 0, 1$. The rule for $\wedge$ gives $\neg\Gamma, \neg\varphi_0 \wedge \neg\varphi_1, \psi$, and a cut on $\varphi_0 \vee \varphi_1$ gives $\neg\Gamma, \psi$. For ${\exists}\mathrm{E}$ the rule for $\forall$ gives $\neg\Gamma, \forall x \, \neg\varphi, \psi$, and a cut on $\exists x \, \varphi$ follows. The conditions on the variable are the same.
- The conclusion $t = t$ of ${=}\mathrm{I}$ is an axiom. For ${=}\mathrm{E}$ we show that $t \neq u, \neg A[t/x], A[u/x]$ is derivable, by induction on $A$. For a literal it is an axiom by consequence (d). The other cases are as in the proof of @lem:focl-identity, with $t \neq u$ in the context. Two cuts then lead from $\neg\Gamma, t = u$ and $\neg\Gamma, A[t/x]$ to $\neg\Gamma, A[u/x]$.

*To natural deduction.* We show for each derivable sequent $\Delta$ that the assumptions $\neg A$ for $A$ in $\Delta$ lead to $\bot$ in natural deduction. For $\Delta = \neg\Gamma, \varphi$ this gives a derivation of $\bot$ from $\Gamma$ and $\neg\varphi$, and RAA infers $\varphi$.

The proof is an induction on the derivation of $\Delta$. By the remark after @def:focl-negation-normal-form we may use $\neg A$ and $A \to \bot$ for each other. So the induction hypothesis for a premise $\Delta', M$ says that $M$ is derivable from the assumptions for $\Delta'$, by RAA. For the rules for $\wedge$, $\vee$, $\forall$ and $\exists$ we infer the main formula from the minor ones by the introduction rule, and then $\bot$ from the assumption $\neg A$ for the main formula $A$. After a cut we have both $C$ and $\neg C$. For an axiom we use @lem:focl-axioms. From the assumptions $t = u$, for $t \neq u$ in $\Delta$, the rules for equality derive $t = u$ for all $t \sim u$. In each of the three cases of the lemma a contradiction follows.
:::

::: corollary cor:focl-complete (Completeness) {lean="none: the calculus is not in Mathlib"}
A sequent is derivable if and only if it is valid, which means that in each structure and for each assignment one of its formulas is true.
:::

::: proof
Let $\Gamma$ be the sequent $A_1, \dots, A_n$, and let $\varphi$ be the disjunction of its formulas, read in F2. If $\Gamma$ is derivable, then so is $\varphi^*$, by steps for $\vee$. By @prop:focl-equivalent $\vdash \varphi$, and $\varphi$ is valid by soundness (@thm:fnd-soundness). If $\Gamma$ is valid, then $\vdash \varphi$ by completeness (@prop:henk-any-language), and $\varphi^*$ is derivable. Part 5 of @lem:focl-inversion splits $\varphi^*$ into $\Gamma$. For the empty sequent take $\varphi = \bot$: it is not valid, so the empty sequent, which gives $\bot$ by weakening, is not derivable.
:::

F2 promised that its method gives completeness for other calculi too. Here we did not need the method again, since the translation of derivations carries the theorem over. The next section removes the cuts, and then the corollary holds for the calculus without cuts. @exr:focl-complete proves that directly, without the elimination of cuts.

::: check chk:focl-calculus
1. Write $\neg \exists x \, \forall y \, (R(x, y) \vee \neg P(y))$ in negation normal form. What is its rank?
2. Is $P(c), \ c \neq d, \ \neg P(d)$ an axiom? Is $P(c), \ \neg P(d)$ one?
3. Why must the eigenvariable $y$ not be free in $\Gamma$? Give a sequent that is not valid and that the rule for $\forall$ would derive without this condition.
4. Why does part 5 of @lem:focl-inversion have both $A$ and $B$ in its conclusion?
:::
