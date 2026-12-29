---
title: Martin-Löf type theory and identity types
---

This chapter fixes the type theory of the volume. It is the theory of the 2013 book [@hottbook2013], with the integers added as a basic type. Its parts are dependent functions and pairs, finite types, the natural numbers and the integers, a tower of universes, and identity types. Most of the rules are those of F7 in a new notation. The new points are the computation rules as judgements, path induction with one end fixed, and a reading of logic in which a proof of existence gives an example. @fig:mltt-swap shows the question that starts the chapter: in how many ways is a type equal to itself?

::: figure fig:mltt-swap {fig=f11-mltt-swap width=0.8}
The two ways to match the type $\mathbf{2}$ with itself. On the left each element goes to itself. On the right the exchange sends $0_{\mathbf{2}}$ to $1_{\mathbf{2}}$ and $1_{\mathbf{2}}$ to $0_{\mathbf{2}}$. Chapter 4 shows that the type $\mathbf{2} = \mathbf{2}$ has one element for each matching.
:::

## Goals

After this chapter you can:

- read and write the four kinds of judgement, and tell a judgmental equality $a \equiv b$ from an element of the type $a = b$;
- build terms of Π-types, Σ-types, sums, finite types, $\mathbb{N}$ and $\mathbb{Z}$, and compute with their eliminators step by step;
- prove statements by induction on $\mathbb{N}$, on $\mathbb{Z}$ and on finite types, and prove that a function defined by recursion is unique up to paths;
- use path induction in its two forms, derive the based form from J, and explain with the type of the motive why J does not prove that each loop is $\mathrm{refl}$;
- state what the volume assumes: its rules, its one axiom and its three schemes, and what it never assumes;
- read logic in types, and prove the type-theoretic choice map and $\neg\neg(A + \neg A)$ with no axiom.

## Prerequisites

You need F7, Chapters 7 to 11: [[pi-type|Π-types]] and [[sigma-type|Σ-types]] (@def:dept-pi, @def:dept-sigma), conversion (@def:dept-conversion), [[inductive-type|inductive types]] with their [[recursor|recursors]] (@def:indt-recursor), [[cumulative-universe|cumulative universes]] (@def:univ-cumulative), and the [[identity-type|identity type]] with its eliminator J (@def:idty-identity, @def:idty-j). For the Lean exercise you need terms and types in Lean from F4, Chapter 2, for example the [[dependent-function-type|dependent function type]] (@def:typ-dependent-function-type). F7 writes $\mathrm{Id}_A(a, b)$ and $\mathrm{Type}$; this volume writes $a =_A b$ and $\mathcal{U}$ for the same things.
