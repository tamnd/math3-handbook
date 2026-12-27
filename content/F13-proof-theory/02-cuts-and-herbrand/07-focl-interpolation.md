---
title: Interpolation
---

Suppose that $A \to B$ is valid, where $A$ speaks about $P$ and an order $\leq$, and $B$ speaks about $Q$ and the same order. Then $B$ cannot use what $A$ says about $P$. One expects that there is a statement $C$ about the order only that $A$ implies and that implies $B$. For propositional logic F7 found such a $C$ in a derivation (@thm:cutel-interpolation). Here we do the same with quantifiers.

In this section the language has relation symbols and variables only: no function symbols, no constants, and no equality. The signs $\top$ and $\bot$ are logical signs and may occur in each formula.

::: theorem thm:focl-interpolation (Craig interpolation) {lean="none: interpolation for first-order logic is not in Mathlib"}
Let $A$ and $B$ be formulas in negation normal form of a language with relation symbols only, without equality. If $A \to B$ is derivable, then there is a formula $C$ with these properties:

1. $A \to C$ and $C \to B$ are derivable;
2. each relation symbol in $C$ occurs in both $A$ and $B$, and each free variable of $C$ is free in both $A$ and $B$.

A program computes $C$ from a derivation without cuts of $\neg A, B$.
:::

The formula $C$ is an *interpolant*. The signs $\top$ and $\bot$ are needed: if $A$ and $B$ have no common relation symbol, only they are left for $C$. The method is due to Maehara. It splits each sequent of the derivation into the part that comes from $\neg A$ and the part that comes from $B$, and it builds $C$ from the axioms down.

::: lemma lem:focl-maehara (Splitting a derivation) {lean="none: interpolation for first-order logic is not in Mathlib"}
Let $\Gamma \cup \Delta$ have a derivation without cuts in a language with relation symbols only, without equality. Then there is a formula $C$ such that $\Gamma, C$ and $\neg C, \Delta$ are derivable, and each relation symbol and each free variable of $C$ occurs in $\Gamma$ and in $\Delta$, the variables as free ones.
:::

::: proof
We use induction on the derivation. If a main formula is in both $\Gamma$ and $\Delta$, we treat it as a formula of $\Gamma$. In each step we apply the induction hypothesis to a premise with the minor formula on the side of the main formula. Weakening adds the formulas that the rule did not keep.

*Axioms.* By consequence (c) of @lem:focl-axioms there are these cases. If $\top$ or a pair $L, \neg L$ lies in $\Gamma$, take $C = \bot$: then $\Gamma, \bot$ and $\top, \Delta$ are axioms. If it lies in $\Delta$, take $C = \top$. If $L$ is in $\Gamma$ and $\neg L$ is in $\Delta$, take $C = \neg L$. Then $\Gamma, \neg L$ and $L, \Delta$ are axioms, and all symbols of $L$ are common.

*And.* If $A \wedge B$ is in $\Gamma$, the premises give $C_0$ with $\Gamma, A, C_0$ and $\neg C_0, \Delta$, and $C_1$ with $\Gamma, B, C_1$ and $\neg C_1, \Delta$. Take $C = C_0 \vee C_1$. Steps for $\vee$ give $\Gamma, A, C$ and $\Gamma, B, C$, and the rule for $\wedge$ gives $\Gamma, C$. On the other side the rule for $\wedge$ gives $\neg C_0 \wedge \neg C_1, \Delta$. If $A \wedge B$ is in $\Delta$, take $C = C_0 \wedge C_1$ in the same way.

*Or, and for all.* The formula $C$ of the premise stays. For $\forall x \, A$ in $\Gamma$ with the eigenvariable $y$ we have $\Gamma, A[y/x], C$. The variable $y$ is not free in $\Delta$, so it is not free in $C$, and the rule for $\forall$ is allowed. For $\forall x \, A$ in $\Delta$ the argument is the same.

*Exists.* The term of the step is a variable $z$. Let $\exists x \, A$ be in $\Gamma$, with $\Gamma, A[z/x], C_0$ and $\neg C_0, \Delta$. The rule for $\exists$ gives $\Gamma, C_0$. If $z$ is free in $\Gamma$ or not free in $C_0$, take $C = C_0$. Otherwise $z$ is free in $C_0$ and in $\Delta$, but no longer on the left. Take $C = \forall z \, C_0$. The rule for $\forall$ gives $\Gamma, \forall z \, C_0$, since $z$ is not free in $\Gamma$. The rule for $\exists$ gives $\exists z \, \neg C_0, \Delta$. If $\exists x \, A$ is in $\Delta$ and $z$ is free in $C_0$ but not in $\Delta$, take $C = \exists z \, C_0$. Then $\Gamma, \exists z \, C_0$ follows by the rule for $\exists$, and $\forall z \, \neg C_0, \Delta$ by the rule for $\forall$.
:::

::: proof {of=thm:focl-interpolation}
If $\neg A \vee B$ is derivable, then so is $\neg A, B$ by inversion, and it has a derivation without cuts. @lem:focl-maehara with $\Gamma = \{\neg A\}$ and $\Delta = \{B\}$ gives $C$ such that $\neg A, C$ and $\neg C, B$ are derivable. Steps for $\vee$ give $A \to C$ and $C \to B$. Each step of the proof of the lemma is a computation.
:::

So the quantifiers of the interpolant come from the steps for $\exists$. A variable that disappears on the left gets $\forall$, and one that disappears on the right gets $\exists$.

::: example ex:focl-order (Two sentences about an order)
Let $A$ be $\exists x \, (P(x) \wedge \forall y \, x \leq y)$, which says that some least element has the property $P$. Let $B$ be $\forall y \, \exists x \, (x \leq y \vee Q(y))$. Here $\leq$ is a relation symbol without axioms. In one-sided form we derive $\neg A, B$ with $\neg A = \forall x \, (\neg P(x) \vee \exists y \, \neg (x \leq y))$. We read the derivation from the end up, and the interpolants from the axiom down.

| Step, from the end up | Sequent above it, left part and right part | $C$ for this sequent |
| --- | --- | --- |
| for all, with $b$, in $B$ | $\neg A \ \mid\ \exists x \, (x \leq b \vee Q(b))$ | $\forall y \, \exists x \, x \leq y$ |
| for all, with $a$, in $\neg A$ | $\neg P(a) \vee \exists y \, \neg (a \leq y) \ \mid\ \exists x \, (x \leq b \vee Q(b))$ | $\forall y \, \exists x \, x \leq y$ |
| or | $\exists y \, \neg (a \leq y) \ \mid\ \exists x \, (x \leq b \vee Q(b))$ | $\forall y \, \exists x \, x \leq y$ |
| exists, with $b$, on the left | $\neg (a \leq b) \ \mid\ \exists x \, (x \leq b \vee Q(b))$ | $\exists x \, x \leq b$ |
| exists, with $a$, on the right | $\neg (a \leq b) \ \mid\ a \leq b \vee Q(b)$ | $a \leq b$ |
| or | $\neg (a \leq b) \ \mid\ a \leq b$ | $a \leq b$ |

In the last line the axiom has $L = \neg (a \leq b)$ on the left, so $C = \neg L$. One line up, $a$ is no longer free on the right, and $C$ gets $\exists x$. In the next step $b$ disappears on the left, and $C$ gets $\forall y$. The interpolant is $\forall y \, \exists x \, x \leq y$, "each element has something below it or equal to it". Now exchange the two steps for $\exists$. Then $b$ disappears first, and the same method gives $\exists x \, \forall y \, x \leq y$, "there is a least element". Both are correct, and the second one implies the first. @fig:focl-interpolation shows the two languages.
:::

::: figure fig:focl-interpolation {fig=f13-focl-interpolation width=1.0}
The languages of the two sentences of @ex:focl-order. The formula $A$ uses $P$ and $\leq$, and $B$ uses $Q$ and $\leq$. The interpolants use only the common part. An arrow is an implication that is derivable.
:::

For equality, @exr:focl-interpolation-equality takes the laws of equality as axioms. Craig proved the theorem with equality, for a language without function symbols [@craig1957]. With equality it also holds for languages with function symbols. They need care, because a term with a symbol of one side can stand in the interpolant and must be replaced by a variable with a quantifier. Lyndon showed that the signs can be kept apart [@lyndon1959]: a relation symbol occurs in $C$ without negation only if it does so in both $A$ and $B$, and in the same way with negation. The proof above gives this as well, since a literal enters $C$ only in the last case of the axioms.

::: check chk:focl-interpolation
1. Let $A$ be $\forall x \, P(x)$ and let $B$ be $\exists x \, P(x) \vee R$. Derive $\neg A, B$ and find the interpolant.
2. $A \to B$ is derivable, and $A$ and $B$ have no common relation symbol. Which interpolants can the proof give, and what does this say about $\neg A$ and $B$?
3. Which case of the proof of @lem:focl-maehara would fail if the term $z$ could be $f(z')$ with $f$ only in $\Gamma$?
:::
