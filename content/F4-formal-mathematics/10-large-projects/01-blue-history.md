---
title: The first large proofs
---

The idea that a machine can check a whole book of mathematics is older than most proof assistants of today. This section tells how the first large formal proofs came about, and what each of them taught. @fig:blue-timeline puts them on one axis.

## Automath and the Grundlagen

In 1967 Nicolaas de Bruijn started the language Automath at Eindhoven [@debruijn1970]. In Automath a proof is a term, and a statement is its type: the idea of propositions as types that Chapter 2 explains. A computer checks each line. De Bruijn wanted to show that all of mathematics can be written this way, so his group needed a real book as a test. Bert van Benthem Jutting took Landau's *Grundlagen der Analysis* [@landau1930], which builds the natural numbers, the fractions, the real numbers and the complex numbers from the axioms of Peano. In his thesis of 1977 he had put the whole book into Automath, and the computer accepted it [@vanbenthemjutting1977]. The formal text was much longer than the book, but no step was left to the reader. The ratio between the length of a formal text and the length of the same text on paper is still a common measure of the cost of a formalization.

## The four colour theorem

In 1976 Appel and Haken proved that each map in the plane can be coloured with four colours, so that countries with a common border get different colours [@appel1977]. A computer checked more than a thousand cases of their proof, and no human could check them all. Robertson, Sanders, Seymour and Thomas gave a shorter proof in 1997, still with a computer [@robertson1997]. In 2005 Georges Gonthier and Benjamin Werner checked the whole proof in the proof assistant Coq, the mathematics and the programs for the cases together [@gonthier2008]. The proof no longer had a part that one had to trust. Gonthier replaced the topology of the plane by a combinatorial model of maps, and he made the proof language SSReflect for this work.

## The odd order theorem

In 1963 Feit and Thompson proved that each finite group of odd order is solvable, in a paper of 255 pages [@feitthompson1963]. In 2006 a team of fifteen people, led by Gonthier, started to check it in Coq, and in September 2012 they finished [@gonthier2013]. Their files had more than 150 000 lines. Most of the work went into libraries: finite groups, linear algebra, the theory of characters, Galois theory. The proof of Feit and Thompson came on top of them. This is the first lesson of large projects: a large proof needs a large library, and the library is worth more than the one theorem.

## The Kepler conjecture

In 1611 Kepler stated that no packing of equal balls in space is denser than the stack of oranges in a shop. In 1998 Thomas Hales and Samuel Ferguson announced a proof. It used long computations: many linear programs and a search through a large list of planar graphs. The referees worked on it for four years. They said that they were 99 per cent sure, but they could not check all computations. So in January 2003 Hales started the project Flyspeck, to check the whole proof formally. The project finished on 10 August 2014. It used two systems: HOL Light for most of the proof, and Isabelle for the list of the planar graphs [@hales2017]. The paper on it has 22 authors from several countries, and the work corrected many small errors of the proof on paper. This is the second lesson: a large proof needs many people, and they need a plan to share the work.

::: figure fig:blue-timeline {fig=f4-blue-timeline width=1.0}
The large formal proofs of this section and of this chapter on a time axis, with the system that checked each of them. A bar shows the years of work, where they are known, and a dot shows the end. The FLT project of Section 10.5 is still running, so its bar has no end.
:::

## From Coq and HOL to Lean

The projects of this section came from small groups of experts in one system. The projects of the next sections came from a large and open community: the users of Lean and Mathlib, many of them mathematicians who learned Lean as adults. They needed a way to cut a proof into small parts that a newcomer can take. Section 10.2 explains this way.

::: check chk:blue-history
1. What did van Benthem Jutting check in Automath, and in which year did he finish?
2. Why did Flyspeck need two systems?
3. Give the two lessons of this section in your own words.
:::
