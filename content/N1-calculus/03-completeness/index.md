---
title: Completeness at work
---

In Chapter 2 every proof of convergence started from a known limit $L$ and bounded $\lvert a_n - L \rvert$. Often you do not know the limit. Heron's numbers $2, \tfrac32, \tfrac{17}{12}, \tfrac{577}{408}, \dots$ fall toward $\sqrt{2}$, but if you only knew the rational numbers, you could not name the number they approach. The partial sums $1 + \tfrac14 + \tfrac19 + \dots + 1/n^2$ grow and stay below 2, and their limit, $\pi^2/6$, is hard to find. This chapter proves that such sequences converge without naming the limit. Every proof uses the completeness axiom of Chapter 1, and each one fails in $\mathbb{Q}$.

@fig:cpl-monotone-bounded shows the first and main tool: an increasing sequence that is bounded above has its supremum as its limit.

::: figure fig:cpl-monotone-bounded {fig=n1-monotone-bounded width=1}
The sequence $a_n = 2n/(n + 1)$, that is $1, \tfrac43, \tfrac32, \tfrac85, \dots$, increases and has the supremum $s = 2$. For $\varepsilon = \tfrac14$ the term $a_8 = \tfrac{16}{9}$ is the first one above $s - \varepsilon$. Since the sequence increases, every later term lies in the shaded band between $s - \varepsilon$ and $s$.
:::

From this one theorem we get the number $e$, the theorem of Bolzano and Weierstrass on bounded sequences, and the Cauchy criterion, which decides convergence from the terms and needs no limit. The last section measures how a bounded sequence that does not converge spreads out, with the limit superior and the limit inferior.

## Goals

After this chapter you can:

- prove that a monotone bounded sequence converges, and use this for sequences given by a recursion;
- define $e$ as the limit of $(1 + 1/n)^n$ and give bounds for it;
- find subsequences, and use them to prove that a sequence diverges;
- state and prove the Bolzano-Weierstrass theorem in two ways;
- decide whether a sequence is a Cauchy sequence, and use the Cauchy criterion;
- compute the limit superior and the limit inferior of a bounded sequence;
- run Heron's iteration on exact rationals and explain why it converges.

## Prerequisites

You need Chapter 1, above all the supremum and the completeness axiom (@def:reals-supremum, @def:reals-complete-field) and nested intervals (@prop:reals-nested-intervals). From Chapter 2 you need the definition of a limit (@def:sequence-limit), the algebra of limits (@thm:limit-algebra), the order rules (@prop:limit-preserves-le) and the squeeze theorem (@thm:squeeze). From F1 you need induction and Bernoulli's inequality (F1, Chapter 7).
