---
title: Programs as evidence
---

In 1945 Kleene gave a new meaning to the sentences of arithmetic [@kleene1945]. A number $e$ *realizes* a sentence if $e$ codes evidence for it, by these rules. A number realizes a true equation between closed terms. It realizes $\phi \wedge \psi$ if it codes a pair of realizers of $\phi$ and of $\psi$. It realizes $\phi \vee \psi$ if it codes a tag that names one side and a realizer of that side. It realizes $\phi \Rightarrow \psi$ if it is the code of a program that sends each realizer of $\phi$ to a realizer of $\psi$. It realizes $\exists n \, \phi(n)$ if it codes a number $m$ and a realizer of $\phi(m)$. It realizes $\forall n \, \phi(n)$ if it is the code of a program that sends each $n$ to a realizer of $\phi(n)$.

## What the rules change

These rules follow the informal reading of intuitionistic logic, which takes a proof of $\phi \Rightarrow \psi$ to be a method that turns proofs of $\phi$ into proofs of $\psi$. The rules make "method" exact: a method is a program.

The rules for $\vee$ and $\forall$ ask for much. A realizer of $\forall n \, (\phi(n) \vee \neg \phi(n))$ is a program that decides $\phi$. So excluded middle has no realizer for a predicate that no program decides, such as the halting problem. No single instance of excluded middle is refuted: for each $n$, one of $\phi(n)$ and $\neg\phi(n)$ has a realizer. But $\neg \forall n \, (\phi(n) \vee \neg \phi(n))$ has a realizer. The point is that one program must work for all $n$ at once. We call this *uniformity*, and it is the source of everything in this chapter.

## From realizers to a topos

Hyland found a topos whose internal logic is Kleene's realizability [@hyland1982]. He called it the *effective topos*. Its objects are sets with an equality that has realizers, and its maps are relations with realizers. The construction needs only an algebra of programs: a set with a partial application and two constants $\mathsf{k}$ and $\mathsf{s}$. So we build a topos $\mathsf{RT}(\mathbb{A})$ for each such algebra $\mathbb{A}$, and the effective topos is the case of Kleene's codes of programs.

This topos differs from the toposes of the earlier chapters. It is not Boolean. Its sheaves for double negation are exactly the sets, so it contains a copy of $\mathsf{Set}$ as a subtopos. It has a natural numbers object, but it does not have the sums of $\mathsf{Set}$, so it is not a Grothendieck topos. Its arithmetic is Kleene's realizability of 1945.

::: check chk:eftp-opening
Which numbers realize the sentence $2 + 2 = 4$, and which realize $2 + 2 = 5$? Describe a realizer of $\exists n \, (n + n = 6)$ in terms of codes of pairs.
:::
