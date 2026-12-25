---
title: Zero-knowledge proofs
---

Can you convince someone that a statement is true and tell them nothing else? Take two graphs $G_0$ and $G_1$ on the same vertices, and suppose that you know a relabeling $\sigma$ of the vertices that turns $G_0$ into $G_1$. If you show $\sigma$, the other side is convinced, and it also has $\sigma$. Instead, relabel $G_0$ at random and show only the result $H$, as in @fig:zkpf-isomorphism. The other side then asks for a relabeling of $G_0$ or of $G_1$ to $H$, at its choice, and you show the one it asks for. If you know $\sigma$, you can answer both questions. If the graphs are not isomorphic, you can answer at most one of them. And each answer is a uniform random relabeling, which the other side could have drawn itself.

::: figure fig:zkpf-isomorphism {fig=c9-zkpf-isomorphism width=1.0}
The graphs $G_0$ and $G_1 = \sigma(G_0)$ on the vertices 0 to 4, with $\sigma = (2, 4, 1, 0, 3)$, which sends vertex $i$ to the entry in place $i$, counted from 0. The prover sends the copy $H = \pi(G_0)$ for $\pi = (2, 4, 0, 1, 3)$. The relabeling $\pi$ sends $G_0$ to $H$, and $\pi \circ \sigma^{-1} = (1, 0, 2, 3, 4)$ sends $G_1$ to $H$. Each answer by itself is a uniform random relabeling.
:::

This chapter makes the idea exact. A proof becomes a conversation between a prover and a verifier who asks random questions. It teaches nothing when a machine without the secret can make conversations with the same law. Locked boxes, the commitments, then give such proofs for every statement that has an efficient check. Three-move proofs about logarithms prove that the prover knows a secret. A hash removes the conversation, and folding makes the proof short.

## Goals

After this chapter you can:

- define an interactive proof by its completeness and soundness error, and lower the error by repetition;
- define a zero-knowledge proof with a simulator, and prove that the proof for graph isomorphism is perfect zero-knowledge;
- define a commitment scheme, prove that Pedersen's commitment hides perfectly and binds when logarithms are hard, and prove that no commitment does both perfectly;
- prove a statement about a 3-coloring in zero knowledge, and compute the number of rounds for a given error;
- write a Sigma protocol, extract the secret from two answers, and prove one of two statements;
- turn a Sigma protocol into a proof without a conversation by a hash, and say what goes into the hash;
- prove an inner product of length $n$ with $2\log_2 n$ group elements, and commit to a polynomial with one group element.

## Prerequisites

From D1 you need [[graph-isomorphism|isomorphisms]] of graphs (@def:graph-isomorphism), [[coloring|colorings]] (@def:coloring) and the [[petersen-graph|Petersen graph]] (@def:graph-petersen). From P1 you need the union bound (@thm:union-bound), Jensen's inequality (@thm:jensen) and the [[total-variation-distance|total variation distance]] (@def:total-variation). From A4 you need the bound on the number of roots of a polynomial (@prop:idom-roots). From Chapter 1 you need games, the advantage, efficient adversaries and negligible functions (@def:secd-game, @def:secd-advantage, @def:secd-efficient, @def:secd-negligible) and the hybrid argument (@thm:secd-hybrid). From Chapter 6 you need the running group of order 1019, the discrete logarithm problem and the decisional Diffie-Hellman problem (@def:dlgc-ddh), and ElGamal encryption (@def:dlgc-elgamal). Section 9.3 uses a secure pseudorandom generator, as in Chapter 2. Section 9.5 starts from Schnorr's identification (@def:dsig-identification), Section 9.6 needs the random oracle model (@def:hmsg-random-oracle), and Section 9.8 needs the pairing on the group of order 17 (@prop:eccp-modified-pairing).
