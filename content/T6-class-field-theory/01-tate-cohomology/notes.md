---
title: Notes
---

## History

Milne quotes Mac Lane on the start of the subject [@milne2020, Introduction, Notes]. Artin said about 1948 that the cohomology of groups should have a use in class field theory. Hochschild and Nakayama replaced the arguments with Brauer groups by cohomology [@hochschildnakayama1952]. In 1952 Tate joined the homology and the cohomology of a finite group into one long exact sequence. With restriction and transfer he gave a new form of class field theory [@milne2020, Introduction, Notes].

Tate's paper [@tate1952] proved his theorem $\widehat{H}^r(G, \mathbb{Z}) \cong \widehat{H}^{r+2}(G, C)$ of Chapter 2 only in the degrees $r \geq 0$, because no account of the groups in negative degrees was in print. The construction of the groups in all degrees first appeared in the book of Cartan and Eilenberg, after the ideas of Tate [@milne2020, Chapter II, Notes] [@cartaneilenberg1956].

The normal basis theorem is older [@milne2022, Chapter 5, Notes after Theorem 5.18]. Eisenstein stated it for finite fields in 1850, and Hensel proved it for them in 1888. Dedekind used normal bases of number fields in 1880, with no general proof. Noether proved the theorem for some infinite fields [@noether1932], and Deuring gave a proof for all fields [@deuring1933].

## Where it goes

Chapter 2 defines the cup product on the groups $\widehat{H}^q$ and proves the theorem of Tate with @thm:tcoh-vanishing. Chapter 3 computes the Brauer group of a local field with Herbrand quotients, and Chapter 7 uses the Herbrand quotient for the units and the ideles of global fields.

Mathlib builds Tate cohomology from one fixed complex, with its long exact sequence and the agreement with the old groups [@mathlib2026]. It has the transfer `MonoidHom.transfer` by coset representatives. We found no complete resolutions, no restriction maps on Tate groups, no Herbrand quotient and no normal basis theorem in it.

## Other books

[@milne2020, Chapter II] covers the same ground, and proves @thm:tcoh-vanishing with a solvable group. [@sharifi2026, Chapter 1] defines the Tate groups from homology and cohomology, computes them with a doubly infinite resolution, and proves the theorem of Nakayama and Tate of @rem:tcoh-nakayama-tate. [@milne2022, Chapter 5] proves the normal basis theorem with one argument for all fields.
