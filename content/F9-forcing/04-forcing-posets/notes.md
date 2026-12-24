---
title: Notes
---

## History

Paul Cohen found forcing in 1963 [@cohen1963; @cohen1964]. He started with a countable model and built a sequence of stronger and stronger finite conditions that decides each statement on the new set. Robert Solovay saw in the same year that the method works for any partial order with incompatible elements and dense sets. Later he used generic filters, an idea that is credited to Azriel Lévy [@kanamori2008]. Joseph Shoenfield presented forcing in this form at a conference in Los Angeles in 1967 [@shoenfield1971], and most books follow him.

The lemma of Helena Rasiowa and Roman Sikorski is older. It comes from their proof of the completeness theorem of logic in 1950 [@rasiowasikorski1950]. In 1965 Solovay thought of using the elements of a complete Boolean algebra as the values of statements. Dana Scott pointed out that it is the algebra of the regular open sets, and both developed the method [@kanamori2008; @scott1967]. Petr Vopěnka and his seminar in Prague developed a similar approach [@kanamori2008].

## Where it goes

Chapter 5 gives names to the elements of the extension $M[G]$ and proves that each true statement about $G$ is guaranteed by some $p \in G$. Chapter 6 uses $\operatorname{Fn}(\omega_2^M \times \omega, 2)$ against the continuum hypothesis. Chapter 8 joins posets by products and uses $\operatorname{Fn}(I, J, \kappa)$ for larger $\kappa$. Section 9.2 asks for a filter that meets more than countably many dense sets.

## Other books

[@kunen2011, Chapters III and IV] and [@jech2003, Chapter 14] treat the same subjects, Jech with more on Boolean algebras. [@weaver2014] is a short introduction for mathematicians from other fields.

Mathlib has the lemma of Rasiowa and Sikorski as `Order.idealOfCofinals` with `Order.cofinal_meets_idealOfCofinals`, and the elements with $\neg \neg a = a$ of a Heyting algebra as `Heyting.Regular` [@mathlib2026].
