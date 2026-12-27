---
title: Notes
---

## History

Ryll-Nardzewski proved in 1959 that a complete theory in a countable language is $\aleph_0$-categorical exactly when there are finitely many formulas in each number of variables, up to equivalence [@ryllnardzewski1959]. Engeler and Svenonius found the theorem in the same year, independently [@engeler1959; @svenonius1959]. Vaught tells this story in his paper of 1961, and he adds that Ehrenfeucht made the proof simpler [@vaught1961].

The same paper of Vaught has the omitting types theorem for countably many types. Vaught gives it to Ehrenfeucht, and he describes the proof as a change of Henkin's proof of the completeness theorem. The paper also defines the countable homogeneous, universal and saturated models, and it proves that no complete theory has exactly two countable models. Its last section starts from a question that Raphael Robinson asked in 1957. It gives Ehrenfeucht's theory with three countable models, and theories with exactly $n$ countable models.

Morley proved in 1970 that the number of countable models is at most $\aleph_1$ or exactly $2^{\aleph_0}$ [@morley1970]. Shelah, Harrington and Makkai proved Vaught's conjecture for the $\omega$-stable theories in 1984 [@harringtonmakkaishelah1984].

MacDowell and Specker published the end extension theorem in 1961, in the same volume as Vaught's paper [@macdowellspecker1961]. Gaifman's long paper on models and types of $\mathsf{PA}$ goes much further [@gaifman1976].

## The state of Vaught's conjecture

At the end of 2026 three preprints claim that Vaught's conjecture is false. None of them is refereed, and we read only their abstracts and the statements printed with them, on 27 December 2026.

1. On 10 October 2026, Ackerman, Freer and Knight claimed a sentence of the infinitary logic $L_{\omega_1, \omega}$ with exactly $\aleph_1$ countable models and no perfect set of nonisomorphic countable models. They say that a proof assistant, Lean, checked the proof [@ackermanfreerknight2026b].
2. Baldwin, Conant, Freitag, Harrison-Trainor and Terry, in version 2 of 14 December 2026, claim that an infinitary counterexample transfers to first-order logic. With the work of Ackerman, Freer and Knight, the conjecture would then fail for first-order theories. The authors say that AI wrote parts of the text [@baldwinconantfreitag2026].
3. On 15 December 2026, Ackerman, Freer and Knight claimed a short first-order counterexample: a small decidable complete theory of graphs with exactly $\aleph_1$ countable models and no nonempty perfect set of pairwise nonisomorphic countable models. They say that a Lean proof of it was checked with the tool Comparator, and that AI wrote most of the text [@ackermanfreerknight2026].

The countable models of a fixed language can be coded by real numbers, and a perfect set of models is then a nonempty closed set of codes without isolated points. The stronger form of the conjecture says: if $T$ has uncountably many countable models, then it has a perfect set of pairwise nonisomorphic countable models. Such a set has $2^{\aleph_0}$ elements. This form does not depend on the continuum hypothesis, and the claims, if they are correct, refute it. The form of Section 8.8 is different. If the continuum hypothesis holds, then $\aleph_1 = 2^{\aleph_0}$, and a theory with $\aleph_1$ countable models agrees with that form. Such a theory refutes that form only if the continuum hypothesis fails.

## Where it goes

Chapter 9 builds $\aleph_0$-categorical structures, such as the random graph, as limits of finite structures. Chapter 10 defines the Morley rank and the $\omega$-stable theories. Chapter 11 proves Morley's theorem on categoricity in uncountable sizes, and it uses prime models over sets, in the spirit of Section 8.4.

## Other books

- The chapter "Realizing and omitting types" [@marker2002, Chapter 4].
- The chapter "Countable models" [@tentziegler2012, Chapter 4].
- A course on the models of $\mathsf{PA}$ [@kaye1991].
