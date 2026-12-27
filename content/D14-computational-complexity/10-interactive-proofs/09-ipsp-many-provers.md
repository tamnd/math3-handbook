---
title: More than one prover
---

## Two suspects in two rooms

The police question two suspects in separate rooms. Each of them can lie, but it is hard to lie in the same way without knowing what the other was asked. In a [[multi-prover-interactive-proof|**multi-prover interactive proof**]] a verifier in polynomial time sends questions to two or more provers. The provers may agree on a strategy before, but during the conversation no prover sees the messages of another. Completeness and soundness are as in @def:ipsp-class. The class is $\mathrm{MIP}$. M. Ben-Or, S. Goldwasser, J. Kilian and A. Wigderson defined this model [@benor1988].

One prover can change its later answers as it likes, as long as they fit the earlier questions. A second prover can be asked one of the earlier questions again, and it does not know in which context the first prover saw it. So the first one is held to a function that is fixed in advance. The gain is large.

::: theorem thm:ipsp-mip (Babai, Fortnow, Lund, stated) {lean="none: stated without proof; Mathlib has no interactive proofs"}
$\mathrm{MIP} = \mathrm{NEXP}$.
:::

The proof is in [@babaifortnowlund1991]. It uses the sum-check protocol for a formula of exponential size, and a test that a function is close to a polynomial of small degree in each variable.

## Proofs for the work of another computer

In @sec:ipsp-shamir the prover does exponential work. For a practical use the prover should have polynomial time too, and the verifier should have much less time than the computation takes.

::: theorem thm:ipsp-delegation (Goldwasser, Kalai, Rothblum, stated) {lean="none: stated without proof; Mathlib has no uniform circuits"}
Let a set be decided by Boolean circuits of polynomial size and depth $d(n)$ that a machine in logarithmic space writes down. Then it has an interactive proof with public coins in which the prover takes polynomial time and the verifier takes $n$ times a polynomial in $d(n)$ and $\log n$ steps.
:::

The theorem is in [@goldwasserkalairothblum2015]. The verifier goes through the circuit layer by layer, and a sum-check reduces a claim about one layer to a claim about the layer below.

## Provers that share a quantum state

If the provers share an entangled state (@sec:bqpc-qubits), they still cannot send messages, but their answers can agree in ways that no common plan allows. The class with such provers is $\mathrm{MIP}^*$. In 2021 Z. Ji, A. Natarajan, T. Vidick, J. Wright and H. Yuen published the statement $\mathrm{MIP}^* = \mathrm{RE}$, where $\mathrm{RE}$ is the class of the computably enumerable sets [@jinatarajan2021]. A note of the editors in the same place says that the paper was then still under review. Nothing in this book rests on it.

## A long proof

Let us go back to classical provers. Suppose that a prover has fixed its answers to all questions. Then nobody has to ask it: all answers can be written in one long list. The verifier tosses its coins, computes the questions, and reads the answers at a few places of the list. So the list is a written proof again, as for $\mathrm{NP}$, but the reader looks at a small part of it only. Chapter 11 asks how small this part can be for sets in $\mathrm{NP}$.

::: check chk:ipsp-many-provers
1. Why is $\mathrm{IP} \subseteq \mathrm{MIP}$?
2. A verifier asks two provers that cannot talk the same question. What does it learn if the answers differ?
3. The answers of one prover to all questions of @thm:ipsp-gni are written in a list. How many entries does it have for given graphs with four vertices, if there is one entry for each possible message $H$?
:::
