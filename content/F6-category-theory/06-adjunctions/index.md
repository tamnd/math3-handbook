---
title: Adjunctions
---

Each earlier volume had a free object. The free group on a set, the free abelian group, the free module with a given basis and the polynomial ring each come with a universal property. A homomorphism out of the free object is the same thing as a map out of the set of generators. @fig:adj-free draws this for a map from a set of two letters to the symmetric group $S_3$.

::: figure fig:adj-free {fig=f6-adj-free width=0.85}
A map from a two-element set to $S_3$ and the homomorphism from the free group that it defines. Left: the set $S = \{a, b\}$, the inclusion of the generators $\eta_S \colon S \to U F(S)$, a map $\varphi \colon S \to U(S_3)$, and the homomorphism $\bar\varphi \colon F(S) \to S_3$, with the underlying map $U(\bar\varphi)$ dashed and $U(\bar\varphi) \circ \eta_S = \varphi$. Right: the words $e$, $a$, $b$, $ab$, $ba$ and $b^2$ of $F(S)$ and their images in $S_3$, for $\varphi(a) = (1\,2)$ and $\varphi(b) = (1\,2\,3)$. The program evaluates every reduced word of length at most $4$. It checks that $\bar\varphi(uv) = \bar\varphi(u) \bar\varphi(v)$ for all such $u$ and $v$ with $uv$ of length at most $4$, that $\bar\varphi$ agrees with $\varphi$ on $a$ and $b$, and that $\bar\varphi$ is onto $S_3$.
:::

This chapter reads the universal property as a bijection between two hom-sets, one in each of two categories:
$$ \mathsf{Grp}(F(S), G) \cong \mathsf{Set}(S, U(G)) . $$
Here $F$ is the free functor and $U$ is the forgetful functor. The bijection is natural in $S$ and in $G$, and such a natural bijection is an adjunction. The free functor is left adjoint to the forgetful functor.

Adjunctions are everywhere. The abelianization of a group, the discrete and the indiscrete topologies, the product and the coproduct, the exponential law for maps of spaces, the Stone-Čech compactification and the closure of a subset are all adjoints. An adjunction has a unit and a counit, two natural transformations that satisfy two triangle identities, and they give a second definition. A right adjoint preserves limits, so the forgetful functor of groups preserves limits because it has a left adjoint. Between posets, an adjunction is a Galois connection. On the objects where the unit and the counit are isomorphisms, every adjunction is an equivalence.

A Go package `galois` computes the adjoints of monotone maps between finite posets and their closure operators. It also checks the triangle identities of an adjunction between finite categories given by tables.

## Goals

After this chapter you can:

- write the universal properties of free groups, free modules, polynomial rings and abelianizations as natural bijections of hom-sets;
- define an adjunction by hom-sets, by a unit and a counit with the triangle identities, and by universal arrows, and pass between the three definitions;
- recognise the standard adjunctions between sets, groups, rings, spaces and posets, and decide in simple cases whether a functor has a left or a right adjoint;
- describe a reflective subcategory, and compute the reflection into abelian groups, into Hausdorff spaces and into compact Hausdorff spaces;
- prove that adjoints are unique, that adjunctions compose, and that right adjoints preserve limits, and use this to show that a functor has no adjoint;
- compute Galois connections between finite posets, their closure operators and their closed elements, with a program;
- turn an equivalence of categories into an adjoint equivalence, and restrict an adjunction to an equivalence.

## Prerequisites

From Chapter 2 you need [[functor|functors]], [[forgetful-functor|forgetful functors]], [[natural-transformation|natural transformations]] and [[natural-isomorphism|natural isomorphisms]]. From Chapter 3 you need [[equivalence-of-categories|equivalences of categories]] and [[fully-faithful-functor|fully faithful functors]]. From Chapter 4 you need [[representable-functor|representable functors]], [[universal-element|universal elements]] and the [[yoneda-lemma|Yoneda lemma]]. From Chapter 5 you need [[categorical-limit|limits]], [[categorical-colimit|colimits]] and [[preserves-limits|preservation of limits]]. From A3 you need the [[free-group|free group]] (A3, Chapter 11) and the [[abelianization|abelianization]] (A3, Chapter 3). From A4 you need [[polynomial-ring|polynomial rings]] (A4, Chapter 5) and [[free-module|free modules]] (A4, Chapter 8). From G1 you need the [[discrete-topology|discrete]] and the [[indiscrete-topology|indiscrete]] topologies, the [[kuratowski-closure-operator|Kuratowski closure]] (G1, Chapter 1), the [[stone-cech-compactification|Stone-Čech compactification]] (G1, Chapter 9) and the [[compact-open-topology|compact-open topology]] (G1, Chapter 12).
