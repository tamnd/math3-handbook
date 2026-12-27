---
title: What this says on P and NP
---

The witnessing theorem goes from proofs to programs. So if we believe that no fast program exists for a problem, then we also know that $\mathsf{S}^1_2$ does not have a proof of a certain statement. This section applies the theorem to sets in NP and tells what is known about the higher theories. It ends with questions that nobody can answer today.

## When both answers have short witnesses

A set in NP has short witnesses for the answer yes. Some sets also have short witnesses for no. Is there then a fast program that decides the set? In general this is not known. But if the reason can be proved in $\mathsf{S}^1_2$, there is one.

::: corollary cor:barm-delta (Provably in NP and coNP) {lean="none: it rests on the witnessing theorem, which has no Lean proof here"}
Let $A(x)$ be a $\Sigma^b_1$ formula and $B(x)$ a $\Pi^b_1$ formula, with no other free variables. If $\mathsf{S}^1_2$ proves $\forall x \, (A(x) \leftrightarrow B(x))$, then the set that $A$ defines is in P.
:::

::: proof
The formula $A(x)$ is $\exists y \le t(x) \, D(x, y)$ and $\neg B(x)$ is $\exists y \le s(x) \, E(x, y)$, with open formulas $D$ and $E$. A quantifier can be missing, and then we add one that does nothing. $\mathsf{S}^1_2$ proves that for each $x$ one of $A(x)$ and $\neg A(x)$ holds, and that $\neg A(x)$ implies $\neg B(x)$. So it proves
$$ \forall x \, \exists w \; \Bigl( \bigl( w \le t(x) \wedge D(x, w) \bigr) \vee \bigl( w \le s(x) \wedge E(x, w) \bigr) \Bigr) . $$
The part after $\exists w$ is open. By @thm:barm-witnessing a function $f$ in $\mathsf{FP}$ finds such a $w$. To decide whether $A(x)$ is true, compute $w = f(x)$ and test the first part. If it is true, then $w$ is a witness for $A(x)$. If it is false, then the second part is true, so $\neg B(x)$ is true and $A(x)$ is false. Both the function and the test take polynomial time.
:::

::: example ex:barm-factoring (Factors)
Let $F$ be the set of the pairs $\langle x, k \rangle$ such that $x > 0$ has a prime divisor below $k$. A witness for yes is the divisor. A witness for no is the list of all prime divisors of $x$: one checks that they are prime, that their product, with repetitions, is $x$, and that none is below $k$. So $F$ is in NP and in coNP. A fast program for $F$ would find the factors of each number by a search for $k$ digit by digit.

Nobody knows such a program. The reason that the witness for no is right is a theorem: a prime number that divides the product of a list of primes is one of them. For our example it is not enough that this theorem is true. If $\mathsf{S}^1_2$ could prove it, and also that each $x > 0$ is the product of such a list, then by the corollary we could factor numbers in polynomial time.
:::

One can read the corollary in both directions. It turns a proof in a weak theory into a fast program. And if a set in NP and in coNP is not in P, then the reason for this double membership needs more than $\mathsf{S}^1_2$.

::: pitfall pit:barm-independence (What we have not shown)
Does the theorem say that $\mathsf{S}^1_2$ does not prove $\mathrm{P} = \mathrm{NP}$, or that it does not prove $\mathrm{P} \ne \mathrm{NP}$? It says neither. A proof of $\mathrm{P} = \mathrm{NP}$ in $\mathsf{S}^1_2$ would lead to a fast program for an NP-complete set, and we do not know that there is none. The theorem connects two unknown things, and it does not decide one of them.
:::

## The higher theories

For $i \ge 2$ the functions may ask questions. Recall from D14 that $\Delta^p_{i}$ is the class of sets that are decided in polynomial time with an oracle in $\Sigma^p_{i - 1}$ (@def:phie-delta). The next two theorems are stated without proof. They are about the theories of Buss, and by @sec:barm-theories also about ours.

::: theorem thm:barm-higher (Buss) {lean="none: stated only; Mathlib has no theories of bounded arithmetic"}
Let $i \ge 1$.

1. If $\mathsf{S}^i_2 \vdash \forall x \, \exists y \, A(x, y)$ with $A$ in $\Sigma^b_i$, then a function that is computable in polynomial time with an oracle in $\Sigma^p_{i - 1}$ finds $y$ from $x$. Each such function comes from a proof in $\mathsf{S}^i_2$.
2. $\mathsf{S}^{i + 1}_2$ and $\mathsf{T}^i_2$ prove the same sentences $\forall x \, A(x)$ with $A$ in $\Sigma^b_{i + 1}$.
:::

Part 1 has nearly the same proof as our theorem [@buss1998fragments, Section 3.2]. By part 2 the two theories differ at most on more complicated sentences. Do they differ at all?

::: theorem thm:barm-collapse (Equal theories and the hierarchy) {lean="none: stated only; Mathlib has no theories of bounded arithmetic"}
Let $i \ge 1$.

1. (Krajíček, Pudlák and Takeuti) If $\mathsf{T}^i_2 = \mathsf{S}^{i + 1}_2$, then $\Sigma^p_{i + 2} = \Pi^p_{i + 2}$. So the polynomial hierarchy collapses to this level.
2. (Krajíček) If $\mathsf{S}^i_2 = \mathsf{T}^i_2$, then each set in $\Delta^p_{i + 1}$ is decided in polynomial time with $O(\log n)$ questions to an oracle in $\Sigma^p_i$, where $n$ is the length of the input.
:::

The sources are [@krajicek1991] and [@krajicek1993, Corollary 2.2]. In part 1 even more is true: S. Buss and D. Zambella showed that $\mathsf{T}^i_2$ then proves the collapse, and that $\mathsf{T}^i_2$ is equal to the whole union $\mathsf{S}_2$ [@buss1995a; @zambella1996]. In part 2 the conclusion for $i = 1$ is that $\mathrm{P}^{\mathrm{NP}}$ equals $\mathrm{P}^{\mathrm{NP}[\log]}$ (@def:phie-few). It is not known whether this equality holds, and it is also not known whether it would make the hierarchy collapse. So the two kinds of steps in the ladder @eq:barm-ladder have different conditions.

If we add a sign $\alpha$ for a set about which the axioms say nothing, the second question has an answer: $\mathsf{S}^i_2(\alpha)$ and $\mathsf{T}^i_2(\alpha)$ differ for all $i \ge 1$ [@krajicek1993, Corollary 3.14]. The proof finds an oracle for which the two classes of sets are different.

## Short proofs in propositional logic

Let $\mathsf{S}^1_2$ prove $\forall x \, B(x)$ with an open $B$. For each length $n$ the statement "$B(x)$ holds for all $x$ with $n$ digits" can be written as a propositional formula. It has a variable for each digit and more variables for the steps of the computation, and it is a tautology. In the system *extended Frege*, a proof in propositional logic may also introduce a new variable as an abbreviation of a formula. S. Cook proved in 1975 that such tautologies have proofs whose length is at most a polynomial in $n$, if the statement is an equation provable in his theory $\mathsf{PV}$ [@cook1975]. He used extended resolution, and the two systems differ by at most a polynomial. By a theorem of Buss $\mathsf{S}^1_2$ proves no more sentences $\forall x \, B(x)$ than $\mathsf{PV}$ [@buss1998fragments, Section 3.3.1], so its theorems have short proofs too. To show that $\mathsf{S}^1_2$ does *not* prove some true $\forall x \, B(x)$, it would be enough to show that its tautologies need long proofs. Long means longer than each polynomial in $n$. No such lower bound is known for any tautologies (December 2026). The planned volume D24 is about the lengths of propositional proofs.

## Open questions

This is the state in December 2026. We know no refereed answer to any of these questions.

- Is $\mathrm{P} = \mathrm{NP}$? Does the polynomial hierarchy collapse?
- Is $\mathsf{S}^i_2 = \mathsf{T}^i_2$ for some $i \ge 1$? Is $\mathsf{T}^i_2 = \mathsf{S}^{i + 1}_2$ for some $i \ge 1$?
- Can finitely many axioms give the union $\mathsf{S}_2$ in the language of Buss, which has only a few signs? This holds if and only if this $\mathsf{S}_2$ proves that the hierarchy collapses [@buss1995a]. (In our language the answer is no for a simple reason: there are infinitely many signs, and each one needs an axiom.)
- Does $\mathsf{I}\Delta_0$ prove that there are infinitely many prime numbers? J. Paris, A. Wilkie and A. Woods proved it with the additional axiom that $x^{\log x}$ exists for all $x$, which is as strong as the sign $\#$ [@pariswilkiewoods1988].

::: check chk:barm-complexity

1. Which step in the proof of @cor:barm-delta fails if we know only that $\forall x \, (A(x) \leftrightarrow B(x))$ is true?
2. Suppose that the polynomial hierarchy does not collapse. Which of the inclusions in @eq:barm-ladder are then proper?
3. If $\mathrm{P} = \mathrm{NP}$, does it follow that $\mathsf{S}^1_2 = \mathsf{T}^1_2$?
:::
