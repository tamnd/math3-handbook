---
title: Notes
---

## History

The question of Section 10.1 is from Stefan Banach. Stanisław Ulam's paper of 1930 starts with it and contains the matrix that answers it for $\omega_1$ [@ulam1930]. For a long time nobody knew if the first inaccessible cardinal can be measurable. The answer came from the logic of infinitely long formulas, in the work of William Hanf [@hanf1964] and of H. Jerome Keisler and Alfred Tarski [@keislertarski1964]. The proof in Section 10.5 is the modern one.

Dana Scott took the ultrapower of the whole universe in 1961 [@scott1961]. Haim Gaifman studied embeddings of models of set theory and their iterations [@gaifman1974]. Frederick Rowbottom proved the partition theorem and showed that $\mathbf{L}$ has only countably many reals if there is a measurable cardinal [@rowbottom1971]. Jack Silver found the indiscernibles for $\mathbf{L}$ [@silver1971]. The theorem on small forcing is from Azriel Lévy and Robert Solovay [@levysolovay1967], and the wall at the top of the ladder is from Kenneth Kunen [@kunen1971]. Two newer subjects are the Ultimate L of W. Hugh Woodin [@woodin2017] and the Ultrapower Axiom of Gabriel Goldberg, which compares ultrapowers with each other [@goldberg2022].

## Where it goes

Section 11.9 uses the normal ultrafilter and the partition theorem of Section 10.3 to show that analytic games are determined. The volume F16 treats $0^\#$, inner models with measurable cardinals, and the cardinals above them. Then @exr:msbl-l-of-u is the first step.

## Other books

The book [@kanamori2003, Sections 2, 5 and 7 to 9] is the standard text on large cardinals, and it also tells their history. The chapters [@jech2003, Chapters 10, 17 and 18] treat measurable cardinals, ultrapowers and $0^\#$.

Mathlib has ultrafilters as `Ultrafilter`, filters closed under fewer than $\kappa$ intersections as `CardinalInterFilter`, and inaccessible cardinals as `Cardinal.IsInaccessible` [@mathlib2026]. So the definition of a measurable cardinal can be stated there in one line. We found no measurable cardinals and no theorem of Scott in it.
