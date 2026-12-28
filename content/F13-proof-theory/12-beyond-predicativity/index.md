---
title: Beyond predicativity, in outline
---

A rumor starts with person 1. Person $n$ calls the persons $2n$ and $3n + 1$. They call others by the same rule, and so on. Who hears the rumor?

One answer goes round after round. In round 0 person 1 knows it, in round 1 the persons 2 and 4 hear it, in round 2 the persons 7, 8 and 13. @fig:impd-opening shows everyone up to 30 who hears it.

::: figure fig:impd-opening {fig=f13-impd-opening width=0.95}
The persons up to 30 who hear the rumor. Each row is a round, and an arrow is a call. A person without an arrow down calls only persons above 30.
:::

The other answer needs no rounds. Call a group *closed* if it contains 1 and, with each member $n$, also $2n$ and $3n + 1$. The people who hear the rumor form the smallest closed group. This is short and exact. But it speaks about *all* closed groups, and one of them is the group that we want to define. In Chapter 11 such a definition was not allowed.

Now we allow it, once. We take Peano arithmetic and add, for each rule of this kind, a sign for the smallest set that is closed under it. The ordinal of this theory is larger than $\Gamma_0$. To name it we take an ordinal $\Omega$ that is far too large to be reached, build names with it, and let a function $\psi$ turn these names into names of small ordinals.

This chapter is an outline. That the theory reaches each smaller ordinal is proved in full. That it goes no further is stated, with the idea of the proof and the source.

@sec:impd-opening and @sec:impd-inductive lead to the theory $\mathsf{ID}_1$. @sec:impd-collapsing defines $\psi$, and @sec:impd-notation makes the names finite. @sec:impd-upper is about the upper bound and @sec:impd-lower about the lower one. @sec:impd-pi11 looks at a stronger theory, @sec:impd-table puts the theories of this book on one line, and @sec:impd-computing has the programs.

## Goals

After this chapter you can:

- find the stages of an inductive definition, and prove something by induction on it;
- compute values of $\psi$, and compare two notations with $\Omega$ and $\psi$;
- explain why the elimination of cuts of Chapter 4 fails for a least fixed point, and what replaces it;
- prove transfinite induction in $\mathsf{ID}_1$ below the ordinal of Bachmann and Howard;
- say what an ordinal analysis tells you about a theory, and what it does not.

## Prerequisites

You need the lower bound of Chapter 4 with its jump (@lem:gent-jump, @thm:gent-lower) and @sec:pdic-veblen and @sec:pdic-codes of Chapter 11. From F3 you need the normal form of Cantor (@thm:oar-cantor-normal-form) and the first uncountable ordinal. @sec:impd-upper uses the infinite derivations of @sec:gent-omega-rule, and @sec:impd-pi11 the theories of @sec:soar-five.
