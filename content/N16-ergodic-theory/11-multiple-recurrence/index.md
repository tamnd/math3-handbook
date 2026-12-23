---
title: "Furstenberg's multiple recurrence theorem"
---

Choose as many of the numbers $1, \dots, N$ as you can, but never three in arithmetic progression. For $N = 27$ the best choice has $11$ numbers. Must the share of the chosen numbers tend to $0$, for three terms and for each other length? Szemerédi proved this in 1975 [@szemeredi1975]. Two years later Furstenberg proved it again by the returns of a set in a measure-preserving system [@furstenberg1977].

This chapter is the milestone of the volume. It gives Furstenberg's proof in full. Readers who want only three terms can stop after @sec:fmr-roth.

::: figure fig:fmr-opening {fig=n16-fmr-opening width=0.95 panels=2}
The largest size $r_3(N)$ of a subset of $\{1, \dots, N\}$ with no progression of three terms. Left: the values for $N \le 27$. Right: a largest set for each $N$ at which the value grows.
:::

## Goals

After this chapter you can:

- compute the upper density and the upper Banach density of a set of integers;
- turn a set of integers into a system, and a progression into a multiple return;
- prove multiple recurrence for compact systems, for weakly mixing systems, and for three terms in all systems;
- say when an extension is weakly mixing or compact, and prove that multiple recurrence goes up through both kinds;
- prove the theorems of Furstenberg and Szemerédi, and the finite form;
- build large sets with no progression of three terms, and compute $r_3(N)$ for small $N$.

## Prerequisites

You need Chapter 10, above all conditional measures (@thm:edc-disintegration) and the joining $\mu \times_{\mathcal{Y}} \mu$ (@sec:edc-relative). From Chapter 2 you need van der Waerden's theorem (@cor:prc-vdw-finite), from Chapter 4 @thm:wmx-multiple and @lem:wmx-van-der-corput, from Chapter 7 the Kronecker factor (@prop:kpm-splitting), and from Chapter 3 the mean ergodic theorem (@thm:bkh-von-neumann). @sec:fmr-dichotomy uses Zorn's lemma (@thm:fld-zorn).

We write $Uf = f \circ T$ and $T^{-n}A = \{ x : T^n x \in A \}$. A progression of $k$ terms is a set $a, a + n, \dots, a + (k-1)n$ with $n \ge 1$.
