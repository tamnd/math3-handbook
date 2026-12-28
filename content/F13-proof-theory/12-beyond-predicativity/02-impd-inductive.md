---
title: The theory of one inductive definition
---

The rumor and the game have the same shape. There is a set of possible members, and there is a step that takes a set and gives the things that come in when all of the set is in already. The two views always agree, and the view from outside can be written as axioms.

## Operators and their stages

::: definition def:impd-inductive-definition (Inductive definition) {lean="none: planned as a tie to OrderHom.lfp of Mathlib"}
Let $S$ be a set. An **inductive definition** on $S$ is an operator $\Phi$ from subsets of $S$ to subsets of $S$ that is *monotone*: if $X \subseteq Y$, then $\Phi(X) \subseteq \Phi(Y)$. A set $X \subseteq S$ is *closed* if $\Phi(X) \subseteq X$, and it is a *fixed point* if $\Phi(X) = X$. By recursion on the ordinals we put
$$ I^{<\alpha} = \bigcup_{\beta < \alpha} I^{\beta} , \qquad I^{\alpha} = \Phi(I^{<\alpha}) . $$ {#eq:impd-stages}
The *stage* of $x$ is the least $\alpha$ with $x \in I^{\alpha}$, if there is one.
:::

The operator @eq:impd-rumor is an [[inductive-definition]] on the positive whole numbers. Here $I^{<0} = \emptyset$, $I^0 = \{1\}$ and $I^1 = \{1, 2, 4\}$. For the game let $\Phi(X)$ be the set of all positions such that each move from them leads into $X$. Then $I^{<\omega}$ is the set of all natural numbers, and $I^{\omega}$ has the member *say* too.

::: proposition prop:impd-stages (The two views agree) {lean="none: planned as a tie to OrdinalApprox.lfpApprox_ord_eq_lfp of Mathlib"}
Let $\Phi$ be an inductive definition on $S$.

1. If $\beta < \alpha$, then $I^{\beta} \subseteq I^{\alpha}$.
2. There is an ordinal $\alpha$ with $I^{\alpha} = I^{<\alpha}$.
3. For such an $\alpha$ the set $I = I^{<\alpha}$ is closed, and it is contained in each closed set. It is also the least fixed point of $\Phi$. All $I^{\beta}$ are subsets of $I$.
:::

::: proof
The proof is in set theory.

*Part 1.* If $\beta < \alpha$, then $I^{<\beta} \subseteq I^{<\alpha}$, since the second union has more sets. $\Phi$ is monotone, so $I^{\beta} \subseteq I^{\alpha}$. It follows that $I^{<\alpha} \subseteq I^{\alpha}$ for all $\alpha$.

*Part 2.* Suppose that there is no such $\alpha$. Then each set $N_{\alpha} = I^{\alpha} \setminus I^{<\alpha}$ has a member. For $\beta < \alpha$ the sets $N_{\beta}$ and $N_{\alpha}$ have no common member, since $N_{\beta} \subseteq I^{<\alpha}$. So $\alpha \mapsto N_{\alpha}$ would be an injection of all ordinals into the set of all subsets of $S$. By @thm:crd-hartogs this is impossible.

*Part 3.* $\Phi(I) = I^{\alpha} = I$, so $I$ is a fixed point, and it is closed. Now let $X$ be any closed set. We show $I^{\beta} \subseteq X$ by induction on $\beta$. If it holds for all smaller ordinals, then $I^{<\beta} \subseteq X$, and
$$ I^{\beta} = \Phi(I^{<\beta}) \subseteq \Phi(X) \subseteq X . $$
So $I \subseteq X$. A fixed point is closed, so $I$ is the least one. With $X = I$ we get $I^{\beta} \subseteq I$ for all $\beta$.
:::

We call $I$ the set that $\Phi$ *defines*. It is the intersection of all closed sets, as in @eq:impd-outside. If $S$ is the set of the natural numbers, then the ordinal in part 2 can be chosen countable (@exr:impd-countable).

## The part that one can reach

The game gives the most useful inductive definition. Let $\sqsubset$ be a relation on $S$, and let $\Phi(X)$ be the set of all $x$ such that each $y \sqsubset x$ is in $X$. The set that $\Phi$ defines is the **accessible part** of $\sqsubset$. In a game $y \sqsubset x$ means that a move leads from $x$ to $y$. The members of the [[accessible-part]] are the elements from which one cannot go down forever (@exr:impd-accessible).

::: example ex:impd-accessible (An order with one infinite falling branch)
Order the natural numbers like this: first all even numbers in their usual order, and after them all odd numbers in the reversed order.
$$ 0 \sqsubset 2 \sqsubset 4 \sqsubset \cdots \qquad \cdots \sqsubset 5 \sqsubset 3 \sqsubset 1 $$
The number $2k$ has the stage $k$. After these rounds nothing new comes in. Each odd number $x$ has the odd predecessor $x + 2$, so not all of its predecessors are even. So the set of the even numbers is closed, and it is the accessible part (@fig:impd-accessible). The branch $1, 3, 5, \dots$ falls forever.
:::

::: figure fig:impd-accessible {fig=f13-impd-accessible width=0.95}
The order of the example. The even numbers come in one by one, with the stages $0, 1, 2, \dots$. No odd number comes in, since below it there is always another odd number.
:::

## The axioms

Now we want a theory that speaks about such sets. An operator on sets of natural numbers is given by a formula. Let $A(P, x)$ be a formula of the language of arithmetic with a new sign $P$ for a set and with no free variable except $x$. It gives the operator that takes a set $X$ to the set of all $n$ such that $A(X, n)$ is true. We call $A$ *positive* if $\neg P(t)$ does not occur in it, for any $t$, when it is in negation normal form (@def:focl-negation-normal-form). Then the operator is monotone. If one makes $P$ larger, no literal $P(t)$ changes from true to false, and $\wedge$, $\vee$, $\forall$ and $\exists$ keep this.

The rumor is given by the positive formula
$$ x = 1 \; \vee \; \exists y \, \bigl( P(y) \wedge x = 2y \bigr) \; \vee \; \exists y \, \bigl( P(y) \wedge x = 3y + 1 \bigr) , $$ {#eq:impd-rumor-formula}
and the accessible part of $\sqsubset$ by $\forall y \, ( y \not\sqsubset x \vee P(y) )$, if $\sqsubset$ is given by a formula.

::: definition def:impd-id1 (The theory $\mathsf{ID}_1$) {lean="none: Mathlib has no Peano arithmetic with its proofs"}
The language of $\mathsf{ID}_1$ has the signs of $\mathcal{L}_A(X)$ (@def:gent-pax) and a new sign $I_A$ for each positive formula $A(P, x)$ of $\mathcal{L}_A$ with $P$. The **theory of one inductive definition** $\mathsf{ID}_1$ has the axioms of $\mathsf{Q}$ and the axiom of induction for each formula of the new language. For each $A$ and each formula $F(x)$ of the new language it has the axioms
$$ \forall x \, \bigl( A(I_A, x) \rightarrow I_A(x) \bigr) , $$ {#eq:impd-id-closed}
$$ \forall x \, \bigl( A(F, x) \rightarrow F(x) \bigr) \rightarrow \forall x \, \bigl( I_A(x) \rightarrow F(x) \bigr) . $$ {#eq:impd-id-least}
Here $A(F, x)$ is the formula $A$ with $F(t)$ in the place of each $P(t)$. The formula $F$ may have more free variables.
:::

The first axiom says that $I_A$ is closed. The second one says that it is the least closed set, as far as the language can say it: $I_A$ is contained in each closed set that has a formula $F$. The operators are formulas without $X$ and without the signs $I_B$. So inside an operator no fixed point is used, and this is the word "one" in the name of [[theory-id1]]. But $F$ may contain all signs, also $I_A$ itself. This is where the circle of @sec:impd-opening comes in.

If $I_A$ is the set that $A$ defines, then all axioms are true by @prop:impd-stages, for each set $M$ in the place of $X$. So the [[proof-theoretic-ordinal|proof-theoretic ordinal]] of $\mathsf{ID}_1$ makes sense. In @def:gent-proof-theoretic-ordinal we only have to allow the signs $I_A$, with this meaning.

::: example ex:impd-id1-uses (Three uses of the schema)
*A fixed point.* $\mathsf{ID}_1$ proves $I_A(x) \rightarrow A(I_A, x)$. Take $A(I_A, x)$ itself for $F(x)$. By @eq:impd-id-closed $F(x)$ implies $I_A(x)$. Since $A$ is positive, $A(F, x)$ implies $A(I_A, x)$, and this is $F(x)$. So $F$ is closed, and @eq:impd-id-least gives the claim.

*A proof from outside.* For the rumor take the formula $x \neq 3 \wedge x \neq 5 \wedge x \neq 10$ for $F(x)$. It is closed, as we saw in @sec:impd-opening. So $\mathsf{ID}_1$ proves that 10 is not in the set.

*Transfinite induction.* Let $\mathrm{Acc}$ be the sign for the accessible part of a relation $\sqsubset$. Then $A(F, x)$ says that $F$ holds for all $y \sqsubset x$. So the premise of @eq:impd-id-least is the formula $\mathrm{Prog}_\sqsubset(F)$ of @eq:gent-ti, and the axiom is
$$ \mathrm{Prog}_\sqsubset(F) \rightarrow \forall x \, \bigl( \mathrm{Acc}(x) \rightarrow F(x) \bigr) . $$ {#eq:impd-acc-induction}
:::

This is the strength of $\mathsf{ID}_1$. In $\mathsf{PA}(X)$ one proves transfinite induction for one formula at a time, and a longer order needs a more complicated formula. Here one single set does it for all formulas $F$ together. If $\mathsf{ID}_1$ proves that a number is in $\mathrm{Acc}$, then it proves induction up to this number for each formula of its language, also for the formulas that speak about $\mathrm{Acc}$. In @sec:impd-lower we use this to climb, but first we need names for large ordinals.

::: check chk:impd-inductive

1. For the rumor, which numbers are in $I^{<3}$, and which are in $I^3$ but not in $I^{<3}$?
2. Let $y \sqsubset x$ mean that $y$ is a proper divisor of $x$, for positive whole numbers. What is the accessible part, and what is the stage of 12?
3. Which axiom of $\mathsf{ID}_1$ would be false if $I_A$ were the set of all numbers, for the operator of the rumor? Give a formula $F$.
:::
