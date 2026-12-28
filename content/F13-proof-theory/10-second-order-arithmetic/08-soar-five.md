---
title: Five systems
---

Some theorems need sets that no arithmetical formula defines. Two more axioms cover many of them. Their theorems, and the ordinals except $\varepsilon_0$, are only *stated* in this section. We say each time that we do not prove them here, and where a proof is.

## Two stronger axioms

In $\mathsf{ACA}_0$ we get from $X$ the jumps $X'$, $X''$, $X'''$ and so on, each by itself. One set that contains them all does not come in this way, since the formulas for the jumps have more and more quantifiers. For it we repeat a step along an order.

A *well-order* $\prec$ of a set $A$ of numbers is a linear order, given as a set of pairs, such that each nonempty set $Z \subseteq A$ has a first member. For a set $Y$ of pairs $(n, a)$ let $Y^{\prec a}$ be the set of all pairs $(m, b) \in Y$ with $b \prec a$. It holds what is there before the step $a$.

::: definition def:soar-atr (The theory ATR₀) {lean="none: Mathlib has no theories of numbers and sets in two sorts"}
$\mathsf{ATR}_0$ is $\mathsf{ACA}_0$ with *arithmetical transfinite recursion*: for each arithmetical formula $\theta(n, Z)$, with parameters, the axiom "for each well-order $\prec$ of a set $A$ there is a set $Y$ of pairs with
$$ (n, a) \in Y \leftrightarrow \theta(n, Y^{\prec a}) \quad \text{for all } n \text{ and all } a \in A \text{."} $$ {#eq:soar-atr}
:::

::: example ex:soar-all-jumps (All finite jumps at once)
Let $\theta(n, Z)$ say $n \in Z'$, and take the usual order of $\mathbb{N}$. Step 0 gives $\emptyset'$, and step $a + 1$ gives the jump of a set that contains the result of step $a$. So one set $Y$ computes all the sets $\emptyset', \emptyset'', \emptyset''', \dots$. No arithmetical formula defines $Y$, since each arithmetical set is computable from one of these jumps (@thm:ahier-post), and the next jump is not. So the family of the arithmetical sets is not a model of $\mathsf{ATR}_0$. It is one of $\mathsf{ACA}_0$ (@exr:soar-arithmetical-sets).
:::

Chapter 6 claimed that $\mathsf{ATR}_0$ proves induction up to $\varepsilon_0$, and the theorem of Ramsey for all $k$ at once. The reason, without details: $\mathsf{ACA}_0$ has a proof for each single tower $\omega_n$ and each single $k$, but the proof needs more jumps if $n$ or $k$ grows. With all jumps in one set, the many proofs become one induction.

The second axiom allows a quantifier over sets.

::: definition def:soar-pi-one-one (The theory Π¹₁-CA₀) {lean="none: Mathlib has no theories of numbers and sets in two sorts"}
A formula is $\Pi^1_1$ if it has the form $\forall Z \, \theta$ with an arithmetical formula $\theta$. $\Pi^1_1\text{-}\mathsf{CA}_0$ is $\mathsf{RCA}_0$ with comprehension for all $\Pi^1_1$ formulas, with parameters.
:::

For example, "the program $e$ decides a well-order of a set of numbers" is $\Pi^1_1$, since it speaks of *all* sets $Z$. So this theory has the set of all such $e$. It proves all axioms of $\mathsf{ATR}_0$, and $\mathsf{ATR}_0$ does not prove all axioms of $\Pi^1_1\text{-}\mathsf{CA}_0$ (Simpson [@simpson2009], Section I.11; we do not prove this here).

## A theorem for each system

::: theorem thm:soar-five (Four equivalences) {lean="none: Mathlib has no theories of numbers and sets in two sorts"}
Over $\mathsf{RCA}_0$ the following hold.

1. $\mathsf{WKL}_0$ is equivalent to the theorem of Heine and Borel.
2. $\mathsf{ACA}_0$ is equivalent to "each bounded rising sequence of real numbers has a limit".
3. $\mathsf{ATR}_0$ is equivalent to "of any two well-orders of sets of numbers, one is isomorphic to the other or to an initial segment of it".
4. $\Pi^1_1\text{-}\mathsf{CA}_0$ is equivalent to "each countable abelian group is the direct sum of a divisible group and a group without divisible subgroups except $\{0\}$".
:::

Parts 1 and 2 are @thm:soar-heine-borel and @thm:soar-aca. We do not prove parts 3 and 4 here. They are Theorems I.11.5 and I.9.4 of Simpson's book, with proofs in Chapters V and VI. An abelian group is *divisible* if each equation $n x = a$ with $n \ge 1$ has a solution $x$. The group $\mathbb{Q}$ is divisible.

Now we can complete the table of @sec:soar-opening, and @fig:soar-five shows the systems as steps. The ordinal measures the strength, as in Chapter 4.

::: figure fig:soar-five {fig=f13-soar-five width=0.95}
The five systems as steps. Each step after the first names a theorem that is equivalent to the new axiom. At the foot stands the ordinal of the theory. The first two theories have the same ordinal.
:::

| Theory | A model of the theory before it, but not of it | Ordinal |
| --- | --- | --- |
| $\mathsf{RCA}_0$ | | $\omega^\omega$ |
| $\mathsf{WKL}_0$ | the computable sets | $\omega^\omega$ |
| $\mathsf{ACA}_0$ | a family of low sets (@cor:soar-wkl-not-aca) | $\varepsilon_0$ |
| $\mathsf{ATR}_0$ | the arithmetical sets | $\Gamma_0$ |
| $\Pi^1_1\text{-}\mathsf{CA}_0$ | see Simpson, Section I.11 | $\psi_0(\Omega_\omega)$ |

We proved only the ordinal $\varepsilon_0$ (@cor:soar-aca-ordinal). The others are in Theorems 5.10 and 5.13 of a survey of M. Rathjen and W. Sieg [@rathjensieg2024]. We do not prove them here. The first two theories do not contain $\mathsf{PA}(X)$, as @def:gent-proof-theoretic-ordinal asks, but one can measure in the same way which well-orders they prove. Chapter 11 is about $\Gamma_0$. The last ordinal is larger than the one that Chapter 12 finds for a single inductive definition.

## How much of analysis is finite?

The axiom on trees gives new theorems about sets. The next result says that it gives no new $\Pi^1_1$ sentences. A sentence without set variables is a special case of these.

::: theorem thm:soar-harrington (Harrington, stated) {lean="none: Mathlib has no theories of numbers and sets in two sorts"}
Each $\Pi^1_1$ sentence that $\mathsf{WKL}_0$ proves is provable in $\mathsf{RCA}_0$.
:::

We do not prove this here. A proof is in Section IX.2 of Simpson's book. It adds paths to a countable model of $\mathsf{RCA}_0$ and keeps induction true.

::: corollary cor:soar-friedman (Friedman) {lean="none: Mathlib has no theories of numbers and sets in two sorts"}
Each $\Pi_2$ sentence of the language of arithmetic that $\mathsf{WKL}_0$ proves is provable in $\mathsf{PRA}$.
:::

::: proof
Let $\mathsf{WKL}_0$ prove such a sentence $A$. There are three steps, and the first one rests on the theorem that we did not prove.

1. $A$ has no set variables, so $\mathsf{RCA}_0$ proves $A$ by @thm:soar-harrington.
2. $\mathsf{I}\Sigma_1$ proves $A$ by @thm:soar-rca-conservative.
3. $\mathsf{PRA}$ proves $A$ by @thm:frag-parsons.
:::

$\mathsf{PRA}$ speaks only about numbers and primitive recursive functions. So we can remove the infinite sets from such a proof, and this is a part of what Hilbert hoped for. But the result has two limits. It is only about sentences $\forall x \, \exists y \, \theta$ with a bounded $\theta$, and only about theorems of $\mathsf{WKL}_0$. The theorem on bounded rising sequences is not among these.

## A theorem outside the list

Colour each pair of natural numbers red or blue. The infinite theorem of Ramsey for pairs says: there is an infinite set of numbers whose pairs all have the same colour. $\mathsf{ACA}_0$ proves it, and $\mathsf{WKL}_0$ does not (C. Jockusch). Over $\mathsf{RCA}_0$ it implies neither $\mathsf{ACA}_0$ (D. Seetapun and T. Slaman [@seetapunslaman1995]) nor weak König's lemma (J. Liu). So it is equivalent to none of the five. We do not prove this here. The survey of B. Eastaugh has the references [@eastaugh2024].

Which $\Pi^1_1$ sentences does it prove, together with $\mathsf{RCA}_0$? If $\theta$ in $\forall Z \, \theta$ is $\Pi^0_4$, the answer is known: the same ones as $\mathsf{RCA}_0$ with collection for $\Sigma^0_2$ formulas [@lehouerou2026]. For all $\Pi^1_1$ sentences the question is open in the refereed literature, as far as we found on 28 December 2026. A text of 3 October 2026 by Y.-S. Hwang on ResearchGate (number 415180723) claims the same answer for them. We found no refereed version of it, and nothing in this book rests on it.

The planned volume F20 goes on with these theories.

::: check chk:soar-five

1. In @ex:soar-all-jumps, why is $Y$ not computable from $\emptyset'''$?
2. Is weak König's lemma, as it stands, a $\Pi^1_1$ sentence?
3. A friend proves with the theorem of Heine and Borel, over $\mathsf{RCA}_0$, that a program halts on each input. What kind of function does the program compute?
:::
