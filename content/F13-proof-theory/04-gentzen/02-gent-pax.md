---
title: Peano arithmetic with a set variable
---

We want to know two things about Peano arithmetic: that it does not prove $0 = 1$, and how long the well-orders are that it can prove to be well-orders. For the second question the language of $\mathsf{PA}$ is not good enough. It can say "each number with the property $A$ is reached" for one formula $A$ at a time. To say that an order is a well-order, one has to speak about any set. A small addition to the language does this.

## A sign without axioms

::: definition def:gent-pax ($\mathsf{PA}$ with a set variable) {lean="none: Mathlib has no Peano arithmetic with its proofs"}
The language $\mathcal{L}_A(X)$ is the language of arithmetic (@def:pa-language) with one more unary relation sign $X$, the *set variable*. The theory $\mathsf{PA}(X)$ has the axioms of $\mathsf{Q}$ (@def:pa-robinson) and, for each formula $A(x)$ of $\mathcal{L}_A(X)$, which may have more free variables, the universal closure of the *axiom of induction*
$$ A(0) \wedge \forall x \, \bigl( A(x) \rightarrow A(S(x)) \bigr) \rightarrow \forall x \, A(x) . $$ {#eq:gent-induction-axiom}
A formula *without $X$* is a formula of $\mathcal{L}_A$.
:::

There is no axiom that says what $X$ is. We only know that induction holds for it. So $X$ stands for an arbitrary set of numbers. For a set $M \subseteq \mathbb{N}$ let $(\mathbb{N}, M)$ be the structure of the natural numbers in which $X(n)$ means $n \in M$. All axioms of $\mathsf{PA}(X)$ are true in $(\mathbb{N}, M)$, for each $M$. So each theorem of $\mathsf{PA}(X)$ is true for all sets $M$ (@thm:fnd-soundness).

In a proof one can also put a formula in the place of $X$.

::: proposition prop:gent-substitution (A formula for the set variable) {lean="none: Mathlib has no Peano arithmetic with its proofs"}
Let $B(x)$ be a formula of $\mathcal{L}_A(X)$, and let $A[B/X]$ be the result of replacing each atom $X(t)$ in $A$ by $B(t)$. If $\mathsf{PA}(X) \vdash A$, then $\mathsf{PA}(X) \vdash A[B/X]$. If $B$ is a formula without $X$, then $\mathsf{PA} \vdash A[B/X]$. In particular, $\mathsf{PA}(X)$ and $\mathsf{PA}$ prove the same formulas without $X$.
:::

::: proof
Rename the bound and the eigenvariables of the proof such that none of them is free in $B$. Then replace $X$ by $B$ everywhere in the proof. Each rule of logic stays an instance of the same rule. The axioms of $\mathsf{Q}$ do not contain $X$. The axiom of induction for $C(x)$ becomes the axiom of induction for $C[B/X]$, where the free variables of $B$ belong to the closure. If $B$ has no $X$, no formula of the new proof has one. For the last claim let $A$ be without $X$ and take $x = x$ for $B$. Then $A[B/X]$ is $A$.
:::

So $\mathsf{PA}(X)$ adds no theorem of arithmetic. It adds theorems about all sets at once.

## Transfinite induction for any set

Let $y \sqsubset x$ be a formula without $X$ and with no other free variables. We use the same sign for the relation on $\mathbb{N}$ that it defines. We put
$$ \begin{aligned} \mathrm{Prog}_\sqsubset(X) \; &= \; \forall x \, \bigl( \forall y \, (y \sqsubset x \rightarrow X(y)) \rightarrow X(x) \bigr) , \\ \mathrm{TI}_\sqsubset(X) \; &= \; \mathrm{Prog}_\sqsubset(X) \rightarrow \forall x \, X(x) . \end{aligned} $$ {#eq:gent-ti}
Here the quantifiers run over all numbers. In words: if $X$ contains each number whose predecessors it contains, then it contains all numbers.

::: proposition prop:gent-ti-truth (What the sentence says) {lean="none: Mathlib has the core of the proof, induction along a well-founded relation, but not the sentence"}
The sentence $\mathrm{TI}_\sqsubset(X)$ is true in $(\mathbb{N}, M)$ for all $M \subseteq \mathbb{N}$ if and only if $\sqsubset$ is a well-founded relation on $\mathbb{N}$.
:::

::: proof
If $\sqsubset$ is well-founded and $\mathrm{Prog}_\sqsubset(X)$ is true for $M$, then $M = \mathbb{N}$ by @prop:tfr-well-founded-induction. Conversely, suppose that $\sqsubset$ is not well-founded. Then a nonempty set $Z$ has no minimal element. Let $M = \mathbb{N} \setminus Z$. If all predecessors of $n$ are in $M$, then $n$ is not in $Z$, since it would be minimal there. So $n \in M$, and $\mathrm{Prog}_\sqsubset(X)$ is true for $M$. But $M \ne \mathbb{N}$.
:::

For a formula $A(x)$ in the place of $X$ the sentence says less: only one set is tested. If $\mathsf{PA}(X)$ proves $\mathrm{TI}_\sqsubset(X)$, then by @prop:gent-substitution $\mathsf{PA}$ proves it for each formula $A$ without $X$, and all these proofs come from a single one. A proof with a free $X$ is the strongest form of the claim "$\mathsf{PA}$ knows that $\sqsubset$ is a well-order" that this language allows.

For the codes of Chapter 3 we have $\mathrm{Prog}(X)$ and $\mathrm{TI}(\alpha, X)$ from @def:onot-ti-schema, with the quantifiers restricted to codes. They fit into @eq:gent-ti as follows. For a code $\alpha$ let $y \prec_\alpha x$ say that $x$ and $y$ are codes with $y \prec x$ and $x \prec \alpha$. For $\varepsilon_0$ leave out the last condition. All other numbers have no predecessors.

::: lemma lem:gent-two-forms (Two forms of transfinite induction) {lean="none: Mathlib has no Peano arithmetic with its proofs"}
Let $\alpha$ be a code.

1. $\mathsf{PA}(X) \vdash \mathrm{TI}(\varepsilon_0, X) \rightarrow \mathrm{TI}_{\prec_{\varepsilon_0}}(X)$.
2. If $\mathsf{PA}(X)$ proves $\mathrm{TI}(\alpha, B)$ for the formula $B(x) = (x \prec \alpha \rightarrow X(x))$, then it proves $\mathrm{TI}_{\prec_\alpha}(X)$.
:::

::: proof
In both parts we work in $\mathsf{PA}(X)$ and assume $\mathrm{Prog}_{\prec_\alpha}(X)$, with $\alpha = \varepsilon_0$ in part 1. A number without predecessors is in $X$. So all numbers are in $X$ that are not codes, and in part 2 all codes $x$ with $\alpha \preceq x$. It remains to look at the codes $x \prec \alpha$.

1. Let $x$ be a code such that $X(y)$ holds for all codes $y \prec x$. These are the predecessors of $x$, so $X(x)$. This is $\mathrm{Prog}(X)$, and $\mathrm{TI}(\varepsilon_0, X)$ gives $X(x)$ for all codes $x$.
2. We show $\mathrm{Prog}(B)$. Let $x$ be a code with $B(y)$ for all codes $y \prec x$, and let $x \prec \alpha$. Each $y \prec x$ satisfies $y \prec \alpha$, so $X(y)$. Hence $X(x)$, and this proves $B(x)$. Then $\mathrm{TI}(\alpha, B)$ gives $X(x)$ for all $x \prec \alpha$.
:::

::: remark rem:gent-order-formula (The order is a compound formula)
The signs $\operatorname{Code}$ and $\prec$ are not in the language of arithmetic. As in @def:onot-ti-schema they stand for translations into $\mathsf{PA}$: formulas for the graphs of primitive recursive functions (@def:hilp-contains-pra). So $y \prec x$ is a formula with quantifiers. Why do we not add a sign for each primitive recursive function, as in $\mathsf{PRA}$? In Section 4.8 a primitive recursive function has to compute with closed terms and find their values. For the terms with $0$, $S$, $+$ and $\cdot$ it can do this. If a closed term may contain signs for all primitive recursive functions, its value is a computable function of the term but not a primitive recursive one. The small language costs something in Section 4.6, where the quantifiers of $y \prec x$ need care.
:::

## The theory in the calculus of Chapter 2

From now on formulas are in negation normal form (@def:focl-negation-normal-form), and we write $A$ also for the translation $A^*$. The axiom of induction for $A(x)$ is then
$$ \bigl( \neg A(0) \vee \exists x \, (A(x) \wedge \neg A(S(x))) \bigr) \vee \forall x \, A(x) . $$ {#eq:gent-induction-nnf}
It says: $A$ fails at $0$, or there is a step at which $A$ gets lost, or $A$ holds everywhere. The formula $\mathrm{Prog}_\sqsubset(X)$ and its negation become
$$ \begin{aligned} \mathrm{Prog}_\sqsubset(X) \; &= \; \forall x \, \bigl( \exists y \, (y \sqsubset x \wedge \neg X(y)) \vee X(x) \bigr) , \\ \neg \mathrm{Prog}_\sqsubset(X) \; &= \; \exists x \, \bigl( \forall y \, (\neg (y \sqsubset x) \vee X(y)) \wedge \neg X(x) \bigr) . \end{aligned} $$ {#eq:gent-prog-nnf}

::: proposition prop:gent-calculus ($\mathsf{PA}(X)$ by sequents) {lean="none: neither calculus is in Mathlib"}
Let $A$ be a sentence of $\mathcal{L}_A(X)$. Then $\mathsf{PA}(X) \vdash A$ if and only if there are finitely many axioms $B_1, \dots, B_k$ of $\mathsf{PA}(X)$ such that the sequent
$$ \neg B_1, \dots, \neg B_k, A $$ {#eq:gent-axioms-left}
is derivable in the one-sided calculus of @def:focl-calculus. The same holds for $\mathsf{PA}$ and formulas without $X$.
:::

::: proof
A proof of $A$ in $\mathsf{PA}(X)$ is a finite derivation in natural deduction, so it uses finitely many axioms $B_1, \dots, B_k$. Thus $B_1, \dots, B_k \vdash A$. By @prop:focl-equivalent this is the case if and only if the sequent @eq:gent-axioms-left is derivable. In the calculus $X$ is a relation sign as any other.
:::

The proof of @prop:focl-equivalent treats one rule of natural deduction after another, and for each it writes down a piece of a derivation by sequents. So there is a primitive recursive function that takes the code of a proof of $A$ and gives a derivation of @eq:gent-axioms-left. $\mathsf{PRA}$ can check it, by an induction on the proof. Until @sec:gent-names we do not need this.

::: check chk:gent-pax

1. Is $\forall x \, X(x) \vee \exists x \, \neg X(x)$ a theorem of $\mathsf{PA}(X)$? And $\forall x \, X(x)$?
2. Let $y \sqsubset x$ be the formula $y = S(x)$. Is $\mathrm{TI}_\sqsubset(X)$ true in $(\mathbb{N}, M)$ for all $M$? If not, give a set $M$ for which it is false.
3. Which numbers are in $M$ if $M$ is progressive for $\prec_\alpha$ with $\alpha = 0$?
:::
