---
title: The program
---

Around 1900 mathematics used infinite sets with great success, and it also met contradictions, such as Russell's paradox (@thm:russell). Some mathematicians, Brouwer first of all, wanted to give up a part of the infinite methods. Hilbert did not want to lose any of them. His answer was a plan: justify the infinite methods by a proof that is itself finite.

## Real and ideal statements

Hilbert compared the infinite with the ideal points of geometry. A line at infinity is not a line that one can draw. We add it since the laws for points and lines become simpler with it, and no harm is done, as the theorems on ordinary points stay correct. He asked for the same with statements.

Some statements have a content that one can check. "$2 + 3 = 3 + 2$" is one of them, and "$1009$ is a prime number" is another. One also understands "$x + y = y + x$ for each $x$ and $y$" in this way: whoever gives two numbers can check the case. Hilbert called statements of this kind *real*. Other statements have no such check. "Every bounded rising sequence of real numbers has a limit" speaks of infinitely many infinite objects at once. For Hilbert it was an *ideal* statement. It belongs to a system that we use to get real results faster, and it needs no meaning of its own.

In the language of arithmetic $\mathcal{L}_A$ (@def:pa-language) there is a class of sentences that fits. Recall that a $\Pi_1$ sentence has the form $\forall x_1 \cdots \forall x_k \, \theta$, where all quantifiers in $\theta$ are bounded (@def:ginc-sigma-one). For given numbers $n_1, \dots, n_k$ a program decides if $\theta(\bar{n}_1, \dots, \bar{n}_k)$ is true (@alg:pa-delta-zero). In this book "real statement" will mean a $\Pi_1$ sentence. If it is false, a finite check with one counterexample shows it.

::: example ex:hilp-goldbach (The conjecture of Goldbach)
"Each even number $x \ge 4$ is a sum of two primes." In $\mathcal{L}_A$ we can write
$$ \forall x \, \bigl( \mathrm{Even}(x) \wedge \bar{4} \le x \rightarrow \exists p < x \, \exists q < x \; ( \mathrm{Prime}(p) \wedge \mathrm{Prime}(q) \wedge p + q = x ) \bigr) . $$ {#eq:hilp-goldbach}
Here $\mathrm{Prime}(p)$ says $\bar{2} \le p$ and that no $y < p$ and $z < p$ have the product $p$, and $\mathrm{Even}(x)$ says that $x = y + y$ for some $y < S(x)$. All quantifiers after $\forall x$ are bounded, so @eq:hilp-goldbach is a $\Pi_1$ sentence. It is a real statement. For each single $x$ one finds the answer in finitely many steps, and a false case would be a finite object that one can show to everybody. Oliveira e Silva, Herzog and Pardi checked all even numbers up to $4 \cdot 10^{18}$ [@oliveiraesilva2014]. The conjecture is still open.
:::

"There are infinitely many primes" looks different. The usual form is $\forall x \, \exists y \, (x < y \wedge \mathrm{Prime}(y))$, and the quantifier for $y$ has no bound. A theorem repairs this one: by Bertrand and Chebyshev, for each $x \ge 1$ there is a prime $y$ with $x < y \le 2x$. So the bound $y < S(S(S(x + x)))$ works for all $x$, and with this bound the statement is real. For the twin prime conjecture nobody knows a bound (@exr:hilp-twin-primes).

## What Hilbert asked for

**Hilbert's program**, as he presented it in the 1920s [@hilbert1926], has two steps.

1. Write all of mathematics as a formal system: a language, axioms and rules, all given exactly. A proof becomes a finite list of strings, and a machine can check it. The rules of @sec:hilp-opening are a small example.
2. Prove that the system has no contradiction, that is, that no proof ends with $0 = 1$. This second proof must not use ideal methods, for it is meant to justify them. It may speak about finite strings only, as the proof of @prop:hilp-toy-consistent did. A proof of this kind is a **finitary proof**.

The first step does not say that mathematics is a game without meaning. It makes proofs into finite objects, so that a real statement can speak about them. "No proof in the system $T$ ends with $0 = 1$" is itself of the form "for each finite object, a finite check has the answer no".

Why does Hilbert ask for consistency and not for truth? One reason is that truth has no meaning for ideal statements. The other is that consistency is enough for what he needs. Suppose that a theory proves a real statement with the help of infinite sets. If the theory has no contradiction, then the statement is correct in each case that one can check. The next proposition says this. It uses the theory $\mathsf{Q}$ of Robinson (@def:pa-robinson), a finite list of eight simple facts about numbers.

::: proposition prop:hilp-real-statements (Consistent theories are right about real statements) {lean="none: Mathlib has no theory Q and no derivations for first-order arithmetic"}
Let $T$ be a consistent theory whose language contains $\mathcal{L}_A$ and that proves each axiom of $\mathsf{Q}$. If $T$ proves a $\Pi_1$ sentence $A$ of $\mathcal{L}_A$, then $A$ is true in the natural numbers.
:::

::: proof
Let $A$ be $\forall x_1 \cdots \forall x_k \, \theta(x_1, \dots, x_k)$ with a bounded formula $\theta$, and suppose that $A$ is false. Then there are numbers $n_1, \dots, n_k$ for which $\theta(\bar{n}_1, \dots, \bar{n}_k)$ is false. This sentence has only bounded quantifiers, so $\mathsf{Q}$ decides it (@prop:pa-delta-zero-absolute), and $\mathsf{Q} \vdash \neg \theta(\bar{n}_1, \dots, \bar{n}_k)$. The theory $T$ proves the axioms of $\mathsf{Q}$, so it proves this negation too. But $T$ also proves $A$, and so $\theta(\bar{n}_1, \dots, \bar{n}_k)$. Hence $T$ is not consistent.
:::

Suppose that somebody proves the conjecture of Goldbach in set theory with the signs of arithmetic, and large infinite sets stand on every page. Here the quantifiers of the sentence run over the finite ordinals, and the proof of the proposition still works. So the consistency of set theory guarantees that no even number $x \ge 4$ will ever break it. The proof through the infinite is then as good as a finite check of each case. The proposition says nothing about $\Sigma_1$ sentences. A consistent theory can prove that a number with some property exists although there is none, and @exr:hilp-finite-extension has an example.

@fig:hilp-program is a map of the program. The arrow from below is the consistency proof. If it is finitary, then even a mathematician who accepts finite objects only can accept the real results of the upper world. The proof of the proposition is itself a method that turns such a consistency proof into a finitary proof of the real statement, and @exr:hilp-pi-one-reflection makes this exact.

::: figure fig:hilp-program {fig=f13-hilp-program width=0.95}
The program as a map. Ideal mathematics is above, and real statements are below, with finite objects that one can check. A proof can start from real statements, go up, use infinite sets, and come back down to a real statement. The box on the right is a finitary proof that the system above is consistent. It would make each such detour safe.
:::

Hilbert first believed that the consistency of arithmetic and analysis was near. In 1930 Gödel found the obstacle. To see what exactly he found, we need a precise version of the word "finitary". That is the task of the next section.

::: check chk:hilp-program

1. Is "$2^{61} - 1$ is a prime number" a real statement? How many cases does one check?
2. Is the negation of a $\Pi_1$ sentence a real statement?
3. Where does the proof of @prop:hilp-real-statements use that $T$ is consistent?
:::
