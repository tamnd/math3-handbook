---
title: Three principles
---

In this section we fix the theories. We define classes of formulas by their quantifiers. Then we compare three ways to use the order of the numbers: induction, the least number, and one bound for finitely many numbers.

## Counting quantifiers

Recall that a formula of $\mathcal{L}_A$ is *bounded* if each quantifier in it has the form $\forall x < t$ or $\exists x < t$ (@def:pa-delta-zero). For given numbers a finite check decides a bounded formula. We write $x \le t$ for $x < S(t)$, and $\vec{y}$ for a list of variables.

::: definition def:frag-classes (Classes of formulas) {lean="none: Mathlib has no classes of arithmetical formulas by quantifiers"}
A formula of $\mathcal{L}_A$ is in $\Sigma_0$ and in $\Pi_0$ if it is bounded. For $n \ge 0$,

1. $\Sigma_{n + 1}$ is the set of the formulas $\exists \vec{y} \, A$ with $A$ in $\Pi_n$,
2. $\Pi_{n + 1}$ is the set of the formulas $\forall \vec{y} \, A$ with $A$ in $\Sigma_n$.

The list $\vec{y}$ can be empty. If a theory $T$ proves that $A$ is equivalent to a formula in $\Sigma_n$, then we say that $A$ *is $\Sigma_n$ in $T$*.
:::

So $\exists y \, P(x, y)$ is in $\Sigma_1$ if $P$ is bounded, and $\forall y \, \exists z \, B$ is in $\Pi_2$ if $B$ is bounded. We count the changes between $\exists$ and $\forall$, and not the variables. An empty list is allowed, so each formula in $\Sigma_n$ or $\Pi_n$ is in $\Sigma_{n + 1}$ and in $\Pi_{n + 1}$. Every formula of $\mathcal{L}_A$ is equivalent to one in some $\Sigma_n$, since each formula has a prenex form.

Three operations are free in every theory. The negation of a $\Sigma_n$ formula is $\Pi_n$, and vice versa. If $A$ and $B$ are $\Sigma_n$, then so are $A \wedge B$ and $A \vee B$, and $\exists y \, A$ for $n \ge 1$. To see this, rename the variables and move the quantifiers to the front, first the outermost lists of both formulas together, then the next ones. A *bounded* quantifier in front is not free. The formula $\forall x \le a \, \exists y \, \theta$ has its quantifiers in the wrong order for $\Sigma_1$. We come back to this problem soon.

## Induction and the least number

::: definition def:frag-sigma-induction (Σₙ induction and the least number principle) {lean="none: Mathlib has no fragments of arithmetic"}
The theory $\mathsf{I}\Sigma_0$ has the axioms Q1 to Q8 of $\mathsf{Q}$ (@def:pa-robinson) and the axiom of induction
$$ A(0) \wedge \forall x \, \bigl( A(x) \rightarrow A(S(x)) \bigr) \rightarrow \forall x \, A(x) $$ {#eq:frag-induction}
for each bounded formula $A(x)$, which can have more free variables. For a class $\Gamma$ of formulas:

1. **Σₙ induction** is the schema @eq:frag-induction for all $A$ in $\Sigma_n$. The theory $\mathsf{I}\Sigma_n$ is $\mathsf{I}\Sigma_0$ with this schema, and $\mathsf{I}\Pi_n$ is $\mathsf{I}\Sigma_0$ with the schema for $\Pi_n$.
2. The **least number principle for a class** $\Gamma$ of formulas is the schema
$$ \exists x \, A(x) \rightarrow \exists x \, \bigl( A(x) \wedge \forall y < x \; \neg A(y) \bigr) $$ {#eq:frag-least}
for all $A$ in $\Gamma$. The theories $\mathsf{L}\Sigma_n$ and $\mathsf{L}\Pi_n$ are $\mathsf{I}\Sigma_0$ with this schema for $\Sigma_n$ and for $\Pi_n$.
:::

All theories have the same base $\mathsf{I}\Sigma_0$. The axioms of $\mathsf{Q}$ are not enough as a base, since $\mathsf{Q}$ does not even prove that addition is commutative (@prop:pa-q-not-commutative). In $\mathsf{I}\Sigma_0$ we have the laws of $+$ and $\cdot$ from @prop:pa-add-commutative and the laws of the order from @prop:pa-order. The inductions in their proofs need no quantifiers, if you keep the other variables as parameters. We also have division with remainder, by the second proof in @ex:frag-four-proofs. We use these facts without comment.

$\mathsf{PA}$ proves the same formulas as all $\mathsf{I}\Sigma_n$ together. A proof uses finitely many axioms, so each theorem of $\mathsf{PA}$ is a theorem of some $\mathsf{I}\Sigma_n$. These theories are the *fragments* of $\mathsf{PA}$.

Is there a difference between induction for "there is" and induction for "for all"? The next example shows how to turn one into the other.

::: example ex:frag-turn (Going down instead of up)
Let $P(y)$ be a $\Sigma_1$ formula, and let $D(x)$ say "no $y$ below $x$ has the property $P$". This is $\forall y < x \; \neg P(y)$, a $\Pi_1$ formula. Suppose that $D(0)$ holds and that $D(x)$ always implies $D(S(x))$. We want $D(a)$, and we have only induction for $\Sigma_1$ formulas.

Suppose $D(a)$ fails. We go down from $a$ and carry the failure with us. Consider
$$ E(x) = \exists z \, \bigl( z + x = a \wedge \exists y < z \; P(y) \bigr) , $$
which says that $D$ fails at the place $a - x$. It is $\Sigma_1$. $E(0)$ holds. If $D$ fails at $S(z)$, then it fails at $z$, so $E(x)$ implies $E(S(x))$. By $\Sigma_1$ induction $E(a)$ holds. But $E(a)$ says that $D(0)$ fails, a contradiction.

Now take numbers. Let $P$ hold for 4 and 9 only, and let $a = 6$. Then $D(0), \dots, D(4)$ are true, and $D(5)$ and $D(6)$ are false. $E(0)$ and $E(1)$ are true and $E(2)$ is false. So on the way down the step fails between $E(1)$ and $E(2)$. This is the step from $D(4)$ to $D(5)$, and 4 is the least number with the property $P$.
:::

The least number principle is what remains of an induction if you read it backwards. A property that does not hold everywhere has a first place where it fails.

::: theorem thm:frag-induction-least (Four forms of one principle) {lean="none: Mathlib has no fragments of arithmetic"}
For each $n \ge 0$ the theories $\mathsf{I}\Sigma_n$, $\mathsf{I}\Pi_n$, $\mathsf{L}\Sigma_n$ and $\mathsf{L}\Pi_n$ prove the same formulas.
:::

::: proof
For $n = 0$ the words $\Sigma$ and $\Pi$ mean the same, and steps 1 and 2 suffice.

1. *Induction gives the least number: $\mathsf{I}\Pi_n$ proves $\mathsf{L}\Sigma_n$.* Let $A$ be in $\Sigma_n$, let $A(a)$ hold, and suppose that no least $x$ with $A(x)$ exists. Let $D(x)$ be $\forall y \, (y < x \rightarrow \neg A(y))$. This is $\Pi_n$ for $n \ge 1$, and bounded for $n = 0$. $D(0)$ holds. If $D(x)$ holds, then $A(x)$ fails, since otherwise $x$ would be the least one. So $D(S(x))$ holds. By induction $D(S(a))$ holds, against $A(a)$.
2. *The least number gives induction: $\mathsf{L}\Sigma_n$ proves $\mathsf{I}\Pi_n$, and $\mathsf{L}\Pi_n$ proves $\mathsf{I}\Sigma_n$.* Suppose $B(0)$ and $B(x) \rightarrow B(S(x))$ for all $x$, but not $B(a)$. Take the least $b$ with $\neg B(b)$. It is not 0, so $b = S(c)$. Since $c < b$ we have $B(c)$, and so $B(b)$. This is a contradiction. If $B$ is in $\Pi_n$, then $\neg B$ is $\Sigma_n$, and vice versa.
3. *$\mathsf{I}\Sigma_n$ and $\mathsf{I}\Pi_n$ prove each other.* This is @ex:frag-turn in general. Suppose $B(0)$ and $B(x) \rightarrow B(S(x))$ for all $x$, but not $B(a)$. If $B$ is in $\Pi_n$, use $\Sigma_n$ induction for $\exists z \, ( z + x = a \wedge \neg B(z) )$. If $B$ is in $\Sigma_n$, use $\Pi_n$ induction for $\forall z \, ( z + x = a \rightarrow \neg B(z) )$. In both cases the formula says that $B$ fails at $a - x$. It holds for $x = 0$. If $B$ fails at $S(z)$, then it fails at $z$, so the step holds. For $x = a$ we get $\neg B(0)$, a contradiction.
4. *$\mathsf{I}\Sigma_n$ proves $\mathsf{L}\Pi_n$, for $n \ge 1$.* Let $A$ be in $\Pi_n$. We would like to repeat step 1. The formula $D(x) = \forall y < x \; \neg A(y)$ is now a bounded quantifier in front of a $\Sigma_n$ formula. If it is $\Sigma_n$ in $\mathsf{I}\Sigma_n$, then step 1 works with $\Sigma_n$ induction. This is what @lem:frag-bounded says (write $y < x$ as $y \le x$ with $y \ne x$ in the matrix), for a theory that $\mathsf{I}\Sigma_n$ contains by part 1 of @thm:frag-collection. The proofs of both do not use step 4.
:::

## One bound for finitely many numbers

Step 4 leads to the third principle. Suppose that for each $x \le a$ there is a $y$ with $A(x, y)$. The numbers $x \le a$ are finitely many. Choose a $y$ for each of them, and let $w$ be the largest one. Then for each $x \le a$ there is a $y \le w$. So a quantifier without a bound gets a bound, and one number $w$ replaces many numbers. @fig:frag-collection shows this.

::: figure fig:frag-collection {fig=f13-frag-collection width=0.95}
Seven numbers $x$ with one witness $y$ above each. The line at the height $w = 9$ goes through the highest one, and no other point is above it. After collection the search for each $y$ can stop at this line.
:::

::: definition def:frag-collection (Collection) {lean="none: Mathlib has no fragments of arithmetic"}
The **collection schema** for a class $\Gamma$ of formulas is
$$ \forall x \le a \; \exists \vec{y} \, A(x, \vec{y}) \rightarrow \exists w \; \forall x \le a \; \exists \vec{y} \le w \; A(x, \vec{y}) $$ {#eq:frag-collection}
for all $A$ in $\Gamma$, which can have more free variables. For $n \ge 1$ the theory $\mathsf{B}\Sigma_n$ is $\mathsf{I}\Sigma_0$ with collection for $\Sigma_n$. For $n \ge 0$ the theory $\mathsf{B}\Pi_n$ is $\mathsf{I}\Sigma_0$ with collection for $\Pi_n$.
:::

The letter B comes from "bound". The theories $\mathsf{B}\Sigma_{n + 1}$ and $\mathsf{B}\Pi_n$ are the same. If $A$ is $\exists \vec{z} \, A'$ with $A'$ in $\Pi_n$, apply collection to $A'$ and the longer list $\vec{y}, \vec{z}$. The bound $w$ that you get is good for $\vec{y}$, and you can forget the bound for $\vec{z}$.

::: example ex:frag-pigeonhole (Infinitely many pigeons)
Each number gets one of $k$ colours. Then some colour is used again and again, beyond each bound. Let the bounded formula $C(z, i)$ say that $z$ has the colour $i$, and suppose the contrary:
$$ \forall i < k \; \exists y \; \forall z \, \bigl( z > y \rightarrow \neg C(z, i) \bigr) . $$
So each colour stops at some place $y$. The formula after $\exists y$ is $\Pi_1$. Collection for it gives one number $w$ after which no colour below $k$ is used. Then the number $w + 1$ has no colour, a contradiction. This is a proof in $\mathsf{B}\Sigma_2$.

For instance, let 3 colours stop at the places 12, 40 and 7. Then $w = 40$, and the number 41 is left without a colour.
:::

Collection repairs the problem with bounded quantifiers.

::: lemma lem:frag-bounded (Bounded quantifiers) {lean="none: Mathlib has no fragments of arithmetic"}
Let $m \ge 1$. In $\mathsf{B}\Sigma_m$, the formula $\forall x \le t \, A$ is $\Sigma_m$ for each $A$ in $\Sigma_m$, and the formula $\exists x \le t \, A$ is $\Pi_m$ for each $A$ in $\Pi_m$.
:::

::: proof
The second claim follows from the first one by negation. We use induction on $m$. Let $A$ be $\exists \vec{y} \, A'$ with $A'$ in $\Pi_{m - 1}$. By collection,
$$ \forall x \le t \; \exists \vec{y} \, A' \;\; \leftrightarrow \;\; \exists w \; \forall x \le t \; \exists \vec{y} \le w \; A' . $$
The direction from the right to the left holds by logic. If $m = 1$, then the part after $\exists w$ is bounded. If $m > 1$, then $\mathsf{B}\Sigma_m$ contains $\mathsf{B}\Sigma_{m - 1}$, and by the hypothesis $\exists \vec{y} \le w \, A'$ is $\Pi_{m - 1}$. A quantifier $\forall x \le t$ in front of a $\Pi_{m - 1}$ formula gives a $\Pi_{m - 1}$ formula. So the whole formula is $\Sigma_m$.
:::

The other two cases, $\exists x \le t$ in front of $\Sigma_m$ and $\forall x \le t$ in front of $\Pi_m$, need no collection. Where does collection stand between the levels of induction?

::: theorem thm:frag-collection (Collection between two levels) {lean="none: Mathlib has no fragments of arithmetic"}
Let $n \ge 0$.

1. $\mathsf{I}\Sigma_{n + 1}$ proves all axioms of $\mathsf{B}\Sigma_{n + 1}$.
2. $\mathsf{B}\Sigma_{n + 1}$ proves all axioms of $\mathsf{I}\Sigma_n$.
:::

In part 1 we collect the witnesses one after the other, by induction. Part 2 has a better idea. An induction for $\exists \vec{y} \, \theta$ goes only up to some number $a$. For the places up to $a$ one bound $w$ is enough. So we can replace the formula by $\exists \vec{y} \le w \, \theta$, which is simpler.

::: proof

1. We use induction on $n$, outside of the theories. It is enough to prove collection for a formula $A$ in $\Pi_n$. Work in $\mathsf{I}\Sigma_{n + 1}$, suppose $\forall x \le a \, \exists \vec{y} \, A(x, \vec{y})$, and let
$$ C(z) = \exists w \; \forall x \le z \; \bigl( x \le a \rightarrow \exists \vec{y} \le w \; A(x, \vec{y}) \bigr) . $$
*$C$ is $\Sigma_{n + 1}$.* For $n = 0$ the part after $\exists w$ is bounded. For $n \ge 1$ the theory contains $\mathsf{I}\Sigma_n$, and so by hypothesis $\mathsf{B}\Sigma_n$. By @lem:frag-bounded the part after $\exists w$ is $\Pi_n$.

   *Induction.* For $C(0)$ let $w$ be the largest number in a list $\vec{y}$ with $A(0, \vec{y})$. If $w$ is good for $C(z)$ and $S(z) \le a$, take a list $\vec{y}$ for $S(z)$. The largest number among $w$ and $\vec{y}$ is good for $C(S(z))$. If $S(z) > a$, then $w$ itself is good. So $C(a)$ holds, and this is the claim.

2. We use induction on $n$ again. For $n = 0$ there is nothing to prove. Let $n \ge 1$. Then $\mathsf{B}\Sigma_{n + 1}$ contains $\mathsf{B}\Sigma_n$, and so by hypothesis it proves $\mathsf{I}\Sigma_{n - 1}$ and with it $\mathsf{I}\Pi_{n - 1}$. Let $A(x) = \exists \vec{y} \, \theta(x, \vec{y})$ with $\theta$ in $\Pi_{n - 1}$. Suppose $A(0)$ and $A(x) \rightarrow A(S(x))$ for all $x$. We want $A(a)$.

   *A bound.* For each $x$ there is a list $\vec{y}$ with $\theta(x, \vec{y}) \vee \neg A(x)$: if $A(x)$ holds, take a witness, and if not, take any list. The formula $\theta(x, \vec{y}) \vee \neg A(x)$ is $\Pi_n$. So collection gives a $w$ such that for each $x \le a$ some list $\vec{y} \le w$ is good. This means
$$ \forall x \le a \; \bigl( A(x) \leftrightarrow A_w(x) \bigr) \qquad \text{with} \qquad A_w(x) = \exists \vec{y} \le w \; \theta(x, \vec{y}) . $$ {#eq:frag-bounded-copy}
*Induction for the copy.* For $n = 1$ the formula $A_w$ is bounded. For $n \ge 2$ it is $\Pi_{n - 1}$ by @lem:frag-bounded. In both cases we have induction for $x \le a \rightarrow A_w(x)$. It holds for $x = 0$, since $A(0)$ holds. If it holds for $x$ and $S(x) \le a$, then $A_w(x)$, so $A(x)$, so $A(S(x))$, and so $A_w(S(x))$. For $x = a$ we get $A_w(a)$ and $A(a)$.
:::

For $n = 0$ we could also ask for collection for bounded formulas only. This is $\mathsf{B}\Pi_0$, and it is the same as $\mathsf{B}\Sigma_1$. So there is no separate step $\mathsf{B}\Sigma_0$. @fig:frag-ladder shows the result: a ladder where induction and collection take turns.

::: figure fig:frag-ladder {fig=f13-frag-ladder width=0.9}
The ladder of fragments. Each arrow leads from a theory to a weaker one. The four theories in one box are the same, and so are the two in each box between them. No arrow can be turned.
:::

::: theorem thm:frag-strict (The ladder is strict; Parsons, Lessan, Paris and Kirby) {lean="none: stated without proof"}
For each $n \ge 0$, $\mathsf{I}\Sigma_n$ does not prove all axioms of $\mathsf{B}\Sigma_{n + 1}$, and $\mathsf{B}\Sigma_{n + 1}$ does not prove all axioms of $\mathsf{I}\Sigma_{n + 1}$.
:::

We do not prove this theorem. The first half is due to H. Lessan and, independently, to J. Paris and L. Kirby, with models of arithmetic [@pariskirby1978]. The second half is already in the paper of C. Parsons [@parsons1970]. It also follows from results of this chapter, and we show this in @sec:frag-outlook. The steps from $\mathsf{I}\Sigma_n$ to $\mathsf{I}\Sigma_{n + 1}$ are strict too, and for $n \ge 1$ we give a full proof in @sec:frag-consistency.

::: check chk:frag-principles

1. Which classes contain $\exists y \, (x = y + y)$, and which contain $\exists y \le x \, (x = y + y)$?
2. Why does step 1 in the proof of @thm:frag-induction-least need no collection, and step 4 does?
3. In the proof of part 2 of @thm:frag-collection we use collection for $\theta \vee \neg A$ and not for $\theta$. What would go wrong with $\theta$?
:::
