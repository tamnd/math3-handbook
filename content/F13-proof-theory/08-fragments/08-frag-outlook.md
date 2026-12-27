---
title: How much of mathematics is finite?
---

Hilbert wanted to justify infinite methods by finite ones. For all of $\mathsf{PA}$ this is impossible (@sec:hilp-second). But the question need not have one answer for all methods. We can ask for each theory on the ladder: which of its theorems have a finite proof?

## What is finitary after all

The thesis of Tait says that the finitary methods are those of $\mathsf{PRA}$ (@sec:hilp-pra). It is not a theorem. It compares an exact theory with a notion that is not exact, like the thesis of Church and Turing. If we accept it, then @thm:frag-parsons gets a second meaning. Someone may use quantifiers over all numbers, and induction for "there is a number such that". When the result has the form $\forall x \, \exists y \, B(x, y)$ with $B$ open, these methods can be removed. The proof becomes a finitary one, and a program finds $y$.

The step can even be made with finitary methods. The proof of @thm:frag-parsons is a primitive recursive rule that turns derivations into derivations: first the free cuts go, then the witnessing lemma builds a proof in $\mathsf{PRA}$ from the axioms down to the end. That the rule works is an induction on derivations for a decidable statement. So it is a proof in $\mathsf{PRA}$, and we have
$$ \mathsf{PRA} \vdash \mathrm{Con}_{\mathsf{PRA}} \rightarrow \mathrm{Con}_{\mathsf{I}\Sigma_1} . $$ {#eq:frag-finitary-reduction}
This is what Hilbert asked for, for a small part of mathematics: the larger theory is safe if the finite one is. It does not say that $\mathsf{PRA}$ proves that $\mathsf{I}\Sigma_1$ is consistent. For $\mathsf{I}\Sigma_2$ there is no such result, since $\mathsf{I}\Sigma_2$ proves $\mathrm{Con}_{\mathsf{I}\Sigma_1}$.

## One more principle for free

Can we allow more than $\mathsf{I}\Sigma_1$ and stay finitary? The next theory on the ladder is $\mathsf{B}\Sigma_2$. Its functions could be larger than those of $\mathsf{I}\Sigma_1$, but they are not.

::: theorem thm:frag-paris-friedman (Collection is free for simple sentences) {lean="none: Mathlib has no fragments of arithmetic"}
Let $n \ge 0$. Every $\Pi_{n + 2}$ sentence that $\mathsf{B}\Sigma_{n + 1}$ proves is a theorem of $\mathsf{I}\Sigma_n$.
:::

We do not prove this theorem. It is often called the theorem of Paris and Friedman, and the notes of this chapter say more on its history. There are proofs with models [@pariskirby1978], and one that takes a proof without free cuts and finds bounds in the place of witnesses [@buss1998fragments].

For $n = 1$ the theorem speaks of $\Pi_3$ sentences. It covers all sentences $\forall x \, \exists y \, B$. So $\mathsf{B}\Sigma_2$ has the same provably total functions as $\mathsf{I}\Sigma_1$, and for these sentences it is finitary too. This is useful, because $\mathsf{B}\Sigma_2$ is what one needs for many arguments with finitely many cases, such as a pigeonhole principle for infinitely many objects in finitely many boxes.

The theorem also settles a promise of @sec:frag-principles.

::: proof {of=thm:frag-strict}
*The second half, from @thm:frag-paris-friedman.* We show that $\mathsf{B}\Sigma_{n + 1}$ does not prove all of $\mathsf{I}\Sigma_{n + 1}$. Let first $n \ge 1$. The sentence $\mathrm{Con}_{\mathsf{I}\Sigma_n}$ is $\Pi_1$, and $\mathsf{I}\Sigma_{n + 1}$ proves it (@thm:frag-consistency). Suppose that $\mathsf{B}\Sigma_{n + 1}$ proves it as well. Since it is also a $\Pi_{n + 2}$ sentence, $\mathsf{I}\Sigma_n$ proves it. This contradicts part 2 of @thm:frag-consistency.

Now let $n = 0$. The sentence that $2^x$ exists for all $x$ is $\Pi_2$. $\mathsf{I}\Sigma_1$ proves it (@ex:frag-power-formula). If $\mathsf{B}\Sigma_1$ proved it, then $\mathsf{I}\Sigma_0$ would prove it. Chapter 9 shows that this is not so.
:::

## The map

@fig:frag-map has the theories of arithmetic of Chapters 1, 4 and 8.

::: figure fig:frag-map {fig=f13-frag-map width=1.0}
The theories of arithmetic, the strongest one at the top. For each one the figure says which functions it proves total. In the shaded band these are the same. An arrow on the right side leads from a theory to one that it proves consistent.
:::

Three things on this map are worth remembering. The way from $\mathsf{PRA}$ to $\mathsf{B}\Sigma_2$ costs nothing for sentences $\forall x \, \exists y \, B$. Each step from $\mathsf{I}\Sigma_n$ to $\mathsf{I}\Sigma_{n + 1}$ costs an exponential of ordinals and gives a proof of consistency. And $\mathsf{PA}$ is not a last step but the union of all steps.

Where is the mathematics that we use every day? The theories of this chapter speak of numbers and, through codes, of finite objects. To place a theorem on limits or on infinite trees we need sets of numbers. Chapter 10 adds them. There the base theory $\mathsf{RCA}_0$ has the numerical strength of $\mathsf{I}\Sigma_1$, and a part of analysis that goes far beyond $\mathsf{RCA}_0$ still proves no new sentence $\forall x \, \exists y \, B$. So the answer to the question in the title is "more than one would think", and with the results of this chapter one can make it exact.

::: check chk:frag-outlook

1. Which statement in this section is a thesis, and why can nobody prove it as a theorem?
2. Someone says: "By @eq:frag-finitary-reduction, $\mathsf{PRA}$ proves the consistency of $\mathsf{I}\Sigma_1$." What is wrong?
3. Does $\mathsf{B}\Sigma_2$ prove that the function of Ackermann is total?
:::
