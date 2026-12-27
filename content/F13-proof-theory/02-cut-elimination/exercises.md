---
title: Exercises
---

::: exercise exr:focl-normal-forms {level=1}
Write these formulas in negation normal form and give their ranks. Read $\to$ as in @sec:focl-calculus.

1. $\neg (P(x) \wedge (Q(x) \to P(y)))$
2. $\neg \forall x \, \exists y \, (R(x, y) \to P(x))$
3. $\exists x \, P(x) \to \forall y \, P(y)$
:::

::: exercise exr:focl-excluded-middle {level=1}
Let $A = \forall x \, (P(x) \wedge Q(x))$. Derive $A \vee \neg A$ without cuts. Compare the height with the bound of @lem:focl-identity.
:::

::: exercise exr:focl-read-height {level=1}
A derivation of $\exists x \, \neg P(x), \ P(c) \wedge P(d)$ ends with a cut on $\forall x \, P(x)$. The premise with $\forall x \, P(x)$ is derived as in @lem:focl-identity, with the other formula added by weakening. The premise with $\exists x \, \neg P(x)$ is derived from the axioms $P(c), \neg P(c)$ and $P(d), \neg P(d)$ as in @ex:focl-one-cut. Find the height, the cut rank and the number of sequents of the whole derivation. Is the cut needed?
:::

::: exercise exr:focl-herbrand-form {level=1}
Give the Herbrand normal forms of $\exists x \, \forall y \, R(x, y)$ and of $\forall y \, \exists x \, R(x, y)$. Show by @thm:focl-herbrand-general that neither sentence is valid.
:::

::: exercise exr:focl-invert-forall {level=2}
Write out the proof of part 4 of @lem:focl-inversion. Where do you need that the eigenvariable is not free in the conclusion? Give the reason why the height does not grow in the case where the last rule makes $\forall x \, A$.
:::

::: exercise exr:focl-drinker {level=2}
Derive $\exists x \, \forall y \, (D(x) \to D(y))$ without cuts, in a language with the constant $c$. Which terms do the steps for $\exists$ use? What is the height?
:::

::: exercise exr:focl-two-needed {level=2}
Let $S$ be the sentence of @exr:focl-drinker. Show that in each derivation of $S$ without cuts the steps for $\exists$ use at least two different terms. (Use @lem:focl-instances and the condition on the eigenvariable.)
:::

::: exercise exr:focl-no-herbrand {level=2}
Let $A(x)$ be a formula. For $\exists x \, A(x)$ with $A$ free of quantifiers, @thm:focl-herbrand gives a valid disjunction $A(t_1) \vee \dots \vee A(t_m)$ with closed terms. Show that this fails for $A(x) = \forall y \, (D(x) \to D(y))$: whatever the function symbols of the language are, no disjunction of this form is valid. Why is this no contradiction to @thm:focl-herbrand-general?
:::

::: exercise exr:focl-dense-orders {level=2}
Let $T$ have the axioms $\forall x \, \neg (x < x)$, $\forall x \, \forall y \, \forall z \, (x < y \wedge y < z \to x < z)$ and $\forall x \, \forall y \, \exists z \, (x < y \to x < z \wedge z < y)$.

1. Replace the third axiom by a universal one with a new function symbol $b$. Why does the new theory prove no new sentence about $<$ only?
2. Add constants $c$ and $d$ and the axiom $c < d$. Find closed terms $t_1$ and $t_2$ for $\exists x \, \exists y \, (c < x \wedge x < y \wedge y < d)$, and the instances of the axioms that are needed.
:::

::: exercise exr:focl-interpolant {level=2}
Let $A = \forall x \, (P(x) \wedge Q(x))$ and $B = \forall y \, (P(y) \vee U(y))$. Derive $\neg A, B$ without cuts, and compute the interpolant by the proof of @lem:focl-maehara, from the axiom down.
:::

::: exercise exr:focl-interpolation-equality {level=2}
Let $A$ and $B$ be formulas of a language with relation symbols and equality, such that $A \to B$ is valid. For a formula $A$ let $E_A$ be the conjunction of these sentences: $=$ is an equivalence relation, and $\forall \vec x \, \forall \vec y \, (x_1 = y_1 \wedge \dots \wedge x_n = y_n \wedge P(\vec x) \to P(\vec y))$ for each relation symbol $P$ in $A$.

1. Treat $=$ as an ordinary relation symbol. Show that $E_A \wedge A \to (E_B \to B)$ is still valid.
2. Find a formula $C$ whose relation symbols, except $=$, are common to $A$ and $B$, such that $A \to C$ and $C \to B$ are valid with equality.
:::

::: exercise exr:focl-short-three {level=2}
Write the argument of @ex:focl-short for $k = 3$, with the lemma $A_3(0)$. Then compute the heights $p_i$, $e_i$ and $d_i$ of the proof of @thm:focl-lower-bound for $k = 3$, and check that the whole derivation has height 33.
:::

::: exercise exr:focl-fewest {level=2 compute=true}
For each sentence find the smallest number of closed instances of its matrix that are valid together. Use the function `Fewest` of `examples/F13/herbrand`, or a program of your own. Then explain two of the numbers. The language has the constants and function symbols that the sentence shows.

1. $\exists x \, (P(x) \to P(a))$
2. $\exists x \, (P(f(x)) \to P(x))$, with the constant $a$
3. $\exists x \, (P(x) \to P(a) \wedge P(b) \wedge P(d))$
4. $\exists x \, (\neg P(a) \vee (P(x) \wedge \neg P(f(x))) \vee P(f(f(f(f(a))))))$
5. $\exists x \, (f(f(f(x))) \neq x \vee f(f(f(f(f(x))))) \neq x \vee f(x) = x)$, with the constant $a$
:::

::: exercise exr:focl-lean-reduction {level=2 lean=true}
Prove @lem:focl-reduction in Lean for the calculus without quantifiers. Define formulas from literals (a sign and a number), conjunction and disjunction, with negation and rank as functions. Take sets of formulas as sequents, and an inductive predicate $D\ r\ h\ G$ for "$G$ has a derivation of height at most $h$ whose cut formulas have a rank below $r$". Let each rule keep its main formula. Prove weakening and inversion first.
:::

::: exercise exr:focl-beth {level=3}
Let $A(P)$ be a sentence with a relation symbol $P$ with $n$ places and with other relation symbols, in a language without function symbols, constants and equality. Let $P'$ be a new symbol with $n$ places. Suppose that
$$ A(P) \wedge A(P') \to \forall \vec x \, (P(\vec x) \leftrightarrow P'(\vec x)) $$
is valid. So the sentence $A$ *determines* $P$. Show that there is a formula $C(\vec x)$ without $P$ such that $A(P) \to \forall \vec x \, (P(\vec x) \leftrightarrow C(\vec x))$ is valid. This is the theorem of Beth on definitions [@beth1953].
:::

::: exercise exr:focl-complete {level=3}
Let $\Gamma$ be a sequent without the sign $=$. Prove directly, with no cut elimination, that $\Gamma$ has a derivation without cuts if it is valid.

1. Describe a search that builds a tree upwards from $\Gamma$. Each rule keeps its main formula. Each formula on a branch is treated again and again: for $\vee$ both parts are added, for $\wedge$ there are two branches, for $\forall$ a new variable is used, and for $\exists$ each term gets its turn.
2. If the search does not end, use @thm:psc-konig to find an infinite branch.
3. Build a structure from the terms in which each formula on this branch is false.
:::

::: exercise exr:focl-permute {level=3}
Two steps for quantifiers follow each other in a derivation without cuts.

1. Let the upper step infer $\exists x \, A$ from $A[t/x]$ and let the lower one infer $\exists y \, B$ from $B[u/y]$, where $\exists x \, A$ is not the formula $B[u/y]$. Show that the two steps can change their order.
2. Give a derivation in which a step for $\exists$ stands above a step for $\forall$, their main formulas are not parts of each other, and the two steps cannot change their order.
3. What does part 2 say about the order of the steps in the proof of @thm:focl-midsequent?
:::

::: exercise exr:focl-monadic {level=4 source=lowenheim1915}
A formula is *monadic* if it has only relation symbols with one place, no function symbols, no constants and no equality. Löwenheim proved in 1915 that one can decide which monadic sentences are valid. Prove it by the theorem of Herbrand.

1. Show that each monadic formula is equivalent to a formula built by $\wedge$ and $\vee$ from formulas without quantifiers and sentences $\forall x \, M$ and $\exists x \, M$, where $x$ is the only variable of $M$ and $M$ has no quantifiers.
2. Conclude that each monadic sentence is equivalent to a sentence $\forall y_1 \dots \forall y_m \, \exists x_1 \dots \exists x_n \, M$ with $M$ free of quantifiers.
3. What is the Herbrand normal form of this sentence? How many closed terms are there?
4. Describe the decision method.
:::
