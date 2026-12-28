---
title: The trick of Friedman
---

Suppose that $\mathsf{PA}$ proves $\exists y \, P(y)$. By @thm:dial-negative $\mathsf{HA}$ proves $\neg \neg \exists y \, P(y)$. To get rid of the two negations we would need a rule that intuitionistic logic does not have. In 1978 H. Friedman found a way around it that needs one line of thought. Falsity plays no special part in an intuitionistic proof. So we can put any other formula in its place. Why not put the claim itself there?

## A formula in the place of falsity

::: definition def:dial-friedman-translation (Friedman translation) {lean="none: Mathlib has no intuitionistic arithmetic"}
Let $C$ be a formula of $\mathsf{HA}$. For each formula $A$ choose the names of the bound variables such that no variable of $C$ is bound in $A$. The **Friedman translation** $A^C$ of $A$ comes from $A$ if we replace each equation $t = u$ by $(t = u) \vee C$ and each $\bot$ by $C$.
:::

So $(A \wedge B)^C$ is $A^C \wedge B^C$, and the same holds for the other connectives and for the quantifiers. But $(\neg A)^C$ is $A^C \rightarrow C$. The condition on the variables is needed. If $C$ is $\exists y \, P(x, y)$, then $x$ is free in $C$. A formula $\forall x \, (x = x)$ must become $\forall z \, (z = z \vee C)$ and not $\forall x \, (x = x \vee C)$, where the quantifier would catch the $x$ of $C$.

::: lemma lem:dial-friedman (Proofs survive the translation) {lean="none: Mathlib has no intuitionistic arithmetic"}

1. $C \vdash_{\mathsf{HA}} A^C$ for each formula $A$.
2. If $\Gamma \vdash_{\mathsf{HA}} A$, then $\Gamma^C \vdash_{\mathsf{HA}} A^C$.
3. If $P$ has no quantifiers, then $\mathsf{HA} \vdash P^C \leftrightarrow (P \vee C)$.
:::

::: proof
*Part 1.* Induction on $A$. For equations use $\vee$-introduction, and for $\bot$ there is nothing to do. From $A^C$ and $B^C$ we get $(A \wedge B)^C$. From one of them we get $(A \vee B)^C$. From $B^C$ we get $(A \rightarrow B)^C$. For the quantifiers use the hypothesis for $A(x)$, where $x$ is not free in $C$.

*Part 2.* Induction on the derivation. We may rename the variables that belong to applications of the rules $\forall$I, $\exists$E and of induction, so that they do not occur in $C$. Then the rules for $\wedge$, $\vee$, $\rightarrow$, $\forall$ and $\exists$ and the rule of induction go to the same rules. For the rule for $\bot$ we have $C$ and need $A^C$, and this is part 1. The axiom $s = s$ and the defining equations go to $(s = s) \vee C$ and so on, which follow by $\vee$-introduction. For the other rule for equality we have $(s = s') \vee C$ and $A^C(s)$. In the first case $A^C(s')$ follows by the same rule, and in the second case by part 1. The axiom $S(s) = 0 \rightarrow \bot$ goes to $(S(s) = 0) \vee C \rightarrow C$. This is derivable, since the first case is impossible. The last axiom is similar.

*Part 3.* Induction on $P$. For equations and $\bot$ it holds, since $\bot \vee C$ is equivalent to $C$. If the claim holds for $P$ and $Q$, then we must compare:
$$ \begin{aligned} (P \vee C) \wedge (Q \vee C) \ &\text{ with } \ (P \wedge Q) \vee C , \\ (P \vee C) \vee (Q \vee C) \ &\text{ with } \ (P \vee Q) \vee C , \\ (P \vee C) \rightarrow (Q \vee C) \ &\text{ with } \ (P \rightarrow Q) \vee C . \end{aligned} $$
The first two pairs are equivalent by cases. In the third pair, the right side implies the left side by cases. For the other direction use $P \vee \neg P$ from @lem:dial-decidable. If $P$, then the left side gives $Q \vee C$, and so $(P \rightarrow Q) \vee C$. If $\neg P$, then $P \rightarrow Q$.
:::

Only the last step needs that $P$ is decidable. It is also the reason for the limits of the method.

## The rule of Markov

::: theorem thm:dial-markov-rule (The rule of Markov) {lean="none: Mathlib has no intuitionistic arithmetic"}
Let $P(\vec{x}, y)$ be a formula without quantifiers. If $\mathsf{HA} \vdash \neg \neg \exists y \, P(\vec{x}, y)$, then $\mathsf{HA} \vdash \exists y \, P(\vec{x}, y)$.
:::

::: proof
Let $C$ be the formula $\exists y \, P(\vec{x}, y)$ itself. The variable $y$ is bound in $C$, so we first write the assumption with a bound variable $z$ that does not occur in $C$, as $\neg \neg \exists z \, P(\vec{x}, z)$. By part 2 of @lem:dial-friedman $\mathsf{HA}$ proves the translation
$$ \bigl( (\exists z \, P(\vec{x}, z))^C \rightarrow C \bigr) \rightarrow C . $$
We show the premise $(\exists z \, P(\vec{x}, z))^C \rightarrow C$. The formula $(\exists z \, P)^C$ is $\exists z \, P^C$, and by part 3 it is equivalent to $\exists z \, (P \vee C)$. Here $z$ is not free in $C$, so $\exists z \, (P \vee C)$ is equivalent to $\exists z \, P \vee C$. The formula $\exists z \, P$ is $C$ with another name for the bound variable, so we have $C \vee C$, and this implies $C$. So the premise is derivable, and $C$ follows. The variables $\vec{x}$ stay free all the time. They are parameters.
:::

::: theorem thm:dial-pi2-conservation (The same $\Pi_2$ sentences) {lean="none: Mathlib has no intuitionistic arithmetic"}
Let $P(\vec{x}, y)$ be a formula without quantifiers. Then $\mathsf{PA} \vdash \forall \vec{x} \, \exists y \, P(\vec{x}, y)$ if and only if $\mathsf{HA} \vdash \forall \vec{x} \, \exists y \, P(\vec{x}, y)$.
:::

::: proof
One direction holds since $\mathsf{HA}$ is a part of $\mathsf{PA}$. For the other let $\mathsf{PA} \vdash \exists y \, P(\vec{x}, y)$. By @thm:dial-negative $\mathsf{HA}$ proves $\neg \forall y \, \neg P^N$. Now $P^N$ is equivalent to $P$ in $\mathsf{HA}$, since both are formulas without quantifiers and classically equivalent (@lem:dial-decidable). And $\neg \forall y \, \neg P$ implies $\neg \neg \exists y \, P$: if $\neg \exists y \, P$, then $\neg P$ for each $y$. So $\mathsf{HA} \vdash \neg \neg \exists y \, P(\vec{x}, y)$. The rule of Markov gives $\mathsf{HA} \vdash \exists y \, P(\vec{x}, y)$, and we can put the quantifiers $\forall \vec{x}$ in front.
:::

This keeps the promise of @sec:hilp-relative. The sentences "program $e$ halts on each input" have the form $\forall x \, \exists s \, \mathrm{Run}(\bar{e}, x, s)$. For $\mathsf{HA}$ we use the words *provably total* in the same sense: some program $e$ computes the function, and $\mathsf{HA}$ proves this sentence for $e$. So $\mathsf{PA}$ and $\mathsf{HA}$ have the same provably total functions (@def:ptot-provably-total), and all bounds of Chapter 5 hold for both. All steps change derivations by primitive recursive recipes, so $\mathsf{PRA}$ proves the theorem.

Together with @cor:dial-church-rule we have reached the first goal: from a classical proof of $\forall x \, \exists y \, P(x, y)$ in $\mathsf{PA}$ we get a program that finds $y$ from $x$. Here is the trick at work in a concrete proof (@fig:dial-friedman).

::: example ex:dial-divisor (A proof by contradiction finds a divisor)
For $n \ge 2$ let $P(d)$ be the formula "$d \ge 2$, $d$ divides $n$, and no $e$ with $2 \le e < d$ divides $d$". So $\exists d \, P(d)$ says that $n$ has a prime divisor. The quantifier over $e$ is bounded, and so we may treat $P$ as a formula without quantifiers. Here is a proof by contradiction.

*Suppose that no $d$ satisfies $P$. We show by induction on $k$: no $d$ with $2 \le d \le k$ divides $n$. For $k = 0$ there is no such $d$. Let the claim hold for $k$, and suppose that $d = k + 1 \ge 2$ divides $n$. By assumption $P(d)$ is false, so some $e$ with $2 \le e < d$ divides $d$. Then $e$ divides $n$ and $e \le k$. This contradicts the claim for $k$. So the claim holds for all $k$, also for $k = n$. But $n$ divides $n$. Contradiction.*

Now put $C = \exists d \, P(d)$ in the place of $\bot$. The assumption "no $d$ satisfies $P$" becomes "for each $d$, if $P(d)$, then $C$". This is a theorem and no assumption at all. The claim for $k$ becomes "each $d$ with $2 \le d \le k$ that divides $n$ leads to $C$". Read the step again. If $d = k + 1$ divides $n$, then either $P(d)$ holds and $d$ is a witness for $C$, or there is an $e$, and we use the claim for the smaller number $e$. The last line becomes: $n$ divides $n$, so we have $C$.

The result is a recursive program. Begin with $d = n$. If $d$ has a divisor $e$ with $2 \le e < d$, go to $e$. If not, $d$ is the answer. When we take the largest such $e$ each time, the run for $n = 60$ is $60, 30, 15, 5$, and the answer is 5.
:::

::: figure fig:dial-friedman {fig=f13-dial-friedman width=0.95}
The proof of @ex:dial-divisor before and after the translation. On the left the proof ends in falsity. On the right the claim $C$ stands at each place where falsity stood. The assumption at the top has become a theorem, and the chain of divisors ends with a witness.
:::

## The rule and the principle

@thm:dial-markov-rule is a statement about proofs: if there is a proof of $\neg \neg \exists y \, P$ without assumptions, then there is one of $\exists y \, P$. We can also ask for an axiom.

::: definition def:dial-markov-principle (Markov's principle) {lean="none: Mathlib has no intuitionistic arithmetic"}
**Markov's principle** is the axiom scheme
$$ \forall \vec{x} \, \bigl( \neg \neg \exists y \, P(\vec{x}, y) \rightarrow \exists y \, P(\vec{x}, y) \bigr) , \qquad P \text{ without quantifiers} . $$
:::

For $P(e, x, y) = \mathrm{Run}(e, x, y)$ it says: a program that cannot run forever halts. The school of A. A. Markov in Russia accepted it. If a search cannot fail, then begin the search and you will find something. Brouwer did not accept it, since the assumption gives no bound for the time.

All formulas of this scheme are theorems of $\mathsf{PA}$, and they are realized. A realizer searches for $y = 0, 1, 2, \dots$ and stops at the first $y$ with $P$. But they are not all theorems of $\mathsf{HA}$ (@exr:dial-markov-modified). So $\mathsf{HA}$ is closed under the rule and does not prove the principle. This is no contradiction. The rule begins with a proof of $\neg \neg \exists y \, P$ and builds a new proof from it. The principle claims the implication for each $\vec{x}$, also when we have no proof of its premise.

::: pitfall pit:dial-three-quantifiers (No witness after one more quantifier)
The theorem stops at $\forall \exists$. The formula $\exists s \, \forall t \, \bigl( \mathrm{Run}(e, e, t) \rightarrow \mathrm{Run}(e, e, s) \bigr)$ is a theorem of $\mathsf{PA}$ for each $e$: if $e$ halts on $e$, take the right $s$, and if not, take any $s$. But $\mathsf{HA}$ does not prove $\forall e \, \exists s \, \forall t \, (\cdots)$, since a computable function from $e$ to $s$ would decide the halting problem. In the proof above, the formula under $\exists$ must be decidable, and $\forall t \, (\cdots)$ is not. @exr:dial-friedman-limit finds the exact step that breaks.
:::

::: check chk:dial-friedman

1. Write out $(\neg \neg (x = 0))^C$ and simplify it with part 3 of @lem:dial-friedman.
2. Run the program of @ex:dial-divisor for $n = 84$, with the largest divisor each time.
3. Where does the proof of @thm:dial-markov-rule use that $z$ is not free in $C$?
:::
