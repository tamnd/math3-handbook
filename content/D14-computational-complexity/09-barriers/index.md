---
title: "Barriers: relativization, natural proofs and algebrization"
---

Somebody gives you a proof of $\mathrm{P} \neq \mathrm{NP}$ with a hundred pages. Before you check each line, you can make a test. Give every machine in the proof a new tool: in one step it may ask if a word is in the set $\mathrm{TQBF}$. If each line stays correct, the proof is wrong. For it would also show $\mathrm{P}^{\mathrm{TQBF}} \neq \mathrm{NP}^{\mathrm{TQBF}}$, and these two classes are equal (@fig:barr-worlds).

::: figure fig:barr-worlds {fig=d14-barr-worlds width=0.95}
Two sets that machines may ask. Left, $\mathrm{TQBF}$ makes $\mathrm{P}$, $\mathrm{NP}$ and $\mathrm{PSPACE}$ equal. Right, the set $B$ of @thm:phie-baker-gill-solovay keeps $\mathrm{P}$ and $\mathrm{NP}$ apart. A proof that is correct in both pictures cannot decide which one is ours.
:::

A *barrier* is a theorem about proofs: a proof with a certain property cannot settle $\mathrm{P} = \mathrm{NP}$. This chapter proves three of them. The first is about proofs that treat machines as closed boxes. The second is about proofs that find a common property of hard functions, and it needs an assumption. The third is about closed boxes that also answer questions about polynomials.

## Goals

After this chapter you can:

- say if a theorem holds with every oracle, and find the line where a proof fails with an oracle;
- compute probabilities for a random oracle, and separate classes with probability $1$;
- check the three conditions of a natural proof for a given lower bound;
- prove that natural proofs give no bound above every polynomial, if certain pseudorandom functions exist;
- explain what follows if the size of the smallest circuit is easy to compute;
- extend a function on words to a polynomial over a finite field, and build an oracle with a polynomial that hides a word.

## Prerequisites

You need the diagonal argument for time (@sec:tihi-hierarchy), oracles and the two oracles for $\mathrm{P}$ and $\mathrm{NP}$ (@sec:phie-oracles, @sec:phie-two-oracles), and the size of circuits with the counting proof (@sec:ckts-classes, @sec:ckts-counting). From F1 you need arithmetic modulo a prime. Other finite fields occur in @sec:barr-algebrization, and there you may always think of the field with $p$ elements.
