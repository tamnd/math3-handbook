---
title: Notes
---

## History

The coupling of two copies of a chain goes back to Wolfgang Doeblin, and the notes of P1 tell this story. David Aldous and Persi Diaconis brought stopping times to card shuffling in 1986, with the top-to-random shuffle as an example [@aldousdiaconis1986]. Dave Bayer and Persi Diaconis found the exact chance of each order after any number of riffle shuffles in 1992 [@bayerdiaconis1992]. The press made "seven shuffles" of it.

Jeff Cheeger bounded the smallest eigenvalue of the Laplacian on a manifold from below by an isoperimetric constant in 1970 [@cheeger1970]. Gregory Lawler and Alan Sokal proved a version for Markov chains in 1988 [@lawlersokal1988], and Alistair Sinclair and Mark Jerrum used one in 1989 to show that certain samplers are fast [@sinclair1989]. The Metropolis algorithm is from a paper of 1953 on the simulation of liquids [@metropolis1953], and Keith Hastings gave its general form in 1970 [@hastings1970].

## Where it goes

The next chapters of this volume leave finite sets and discrete time. The chapter on chains in continuous time replaces $P^t$ by a semigroup, where no chain is periodic and laziness is not needed. P14 continues this chapter: sharper couplings, comparison of chains, and the sudden drop of the distance that the riffle shuffle shows.

## Further reading

David Levin, Yuval Peres and Elizabeth Wilmer (2017) wrote the standard textbook on the subject, with many more chains [@levin2017]. The paper of Aldous and Diaconis (1986) is written for a wide audience [@aldousdiaconis1986].

## Lean

Mathlib has the total variation distance of two measures as `MeasureTheory.tvDist`, with its symmetry and the triangle inequality, and @exr:mixt-lean-tv uses it. Reversible kernels are `ProbabilityTheory.Kernel.IsReversible`, and the real eigenvalues of a symmetric matrix are `Matrix.IsHermitian.eigenvalues`. We know of no mixing time, strong stationary time or conductance of a chain in Mathlib [@mathlib2026].
