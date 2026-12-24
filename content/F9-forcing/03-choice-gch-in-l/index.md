---
title: "Gödel: AC and GCH hold in L"
---

How many real numbers are there? Cantor asked if the smallest uncountable cardinal $\aleph_1$ is the answer. For sixty years nobody knew if his continuum hypothesis can be refuted. In 1938 Gödel showed that it cannot, if the axioms of set theory are consistent. His proof is a story about birthdays. @fig:gchl-opening shows its last scene.

::: figure fig:gchl-opening {fig=f9-gchl-opening width=0.95}
The stages of $\mathbf{L}$ up to $\omega_1$ and beyond. Each countable stage $L_\alpha$ is countable, so it misses some real, and new reals (dots) come at later countable stages. This chapter shows that no new real comes at $\omega_1$ or later, if $\mathbf{V} = \mathbf{L}$. So there are exactly $\aleph_1$ reals.
:::

Chapter 2 built the constructible universe $\mathbf{L}$ and showed that ZF holds in it. In this chapter we look at the fine order of its construction. It answers questions that the axioms leave open: the axiom of choice, the generalized continuum hypothesis, and a problem of Suslin on the real line.

Section 3.1 asks when a real appears. Section 3.2 puts all sets of $\mathbf{L}$ in one list, and this proves the axiom of choice there. Section 3.3 has the main tool, the condensation lemma: a small part of a stage is a copy of a small stage. Section 3.4 proves GCH in $\mathbf{L}$, and Section 3.5 says what follows for proofs from the axioms. Section 3.6 finds one list of countable guesses that works for each subset of $\omega_1$. Section 3.7 uses the list to build a line that looks like the real line and is not separable. Section 3.8 adds a subset of $\omega_1$ to $\mathbf{L}$. In Section 3.9 a program orders the first 65536 sets.

## Goals

After this chapter you can:

- compare two constructible sets by stage, formula and parameters;
- prove the axiom of choice and GCH under $\mathbf{V} = \mathbf{L}$;
- collapse a countable submodel of $L_{\omega_2}$ and find the images of $\omega_1$ and its subsets;
- explain what Gödel's theorem says about proofs in ZFC, and what it does not say;
- state the diamond principle and use it in a construction of length $\omega_1$;
- build an Aronszajn tree in ZFC and a Suslin tree from $\Diamond$, and turn a Suslin line into a Suslin tree and back.

## Prerequisites

You need Chapter 2, above all the sentence $\sigma$ of @thm:cstr-recognition, and from Chapter 1 the collapse (@lem:absm-collapse) and countable elementary submodels (@sec:absm-elementary-submodels). From F2 you need the downward theorem of Löwenheim and Skolem (@thm:lsk-downward). From F3 you need cardinals, cofinality, clubs and stationary sets (@def:club-stationary).
