---
title: Notes
---

## History

Lagrange showed in 1771 why the formulas for degrees 3 and 4 work, and doubted that one exists for degree 5. Ruffini [@ruffini1799] gave the first proof of impossibility in 1799, in two volumes of over 500 pages, and returned to it several times. His argument counts the values that a function of five roots takes under the permutations. Few readers accepted it, and it had a gap: it assumed that each radical in a formula is a rational function of the roots (@exr:quin-ruffini1799). Cauchy proved in 1815 that a function of five variables that takes fewer than five values takes one or two, which was part of Ruffini's argument.

Abel proved the theorem in a pamphlet of 1824 and in full in the first volume of Crelle's journal [@abel1826b], closing the gap (@exr:quin-abel1826b). He died in 1829. Galois [@galois1846] attached a group to each equation, proved the criterion of Chapter 8, and gave the test of @thm:quin-galois-prime for prime degree. His memoir was published by Liouville in 1846. Sturm [@sturm1835] found his sequences in 1829, as a method to separate the real roots of a numerical equation.

Bring reduced the quintic to the form $x^5 + x + a$ in 1786. His work was forgotten, and Jerrard found the reduction again in 1834. Hermite [@hermite1858], Kronecker and Brioschi solved Bring's form with elliptic modular functions in 1858. Klein [@klein1884] put these solutions into one picture, with the rotation group of the icosahedron at the centre. Tignol [@tignol2016] tells the story from Lagrange to Galois with the original arguments.

## Where it goes

Chapter 10 computes Galois groups. The discriminant decides whether the group lies in $A_n$, resolvents find the group of a quartic, and reduction modulo primes produces cycle types. With these tools the groups of $x^5 - x - 1$ and $x^5 - 5x + 12$ come out as $S_5$ and $D_5$. The inverse problem asks which groups occur over $\mathbb{Q}$. The symmetric groups all occur, by Hilbert's irreducibility theorem applied to the general polynomial of @sec:quin-general.

The package `quintic` counts real roots exactly by Sturm sequences over $\mathbb{Q}$, tests Eisenstein's criterion, and searches the trinomials $x^5 + ax + b$ (@exr:quin-compute-search). It computes the order of a group from generators with the Schreier-Sims algorithm of A3. It checks the orders and the solvability of the five transitive subgroups of $S_5$ with the derived series of the package `radicals`.

In Mathlib [@mathlib2026], `Equiv.Perm.not_isSolvable` says that $S_X$ is not solvable when $X$ has at least five elements, and `solvableByRad` and `isSolvable_gal_of_irreducible` give one direction of Galois's criterion. Together they show that no root of an irreducible polynomial with group $S_n$, $n \ge 5$, is solvable by radicals. The lemma `Equiv.Perm.closure_prime_cycle_swap` is @prop:quin-cycle-transposition, and `Equiv.Perm.closure_cycle_adjacent_swap` is its adjacent case for any $n$. The lemma `Equiv.Perm.subgroup_eq_top_of_swap_mem` assumes that $p$ divides $\lvert H\rvert$ in place of transitivity, and it implies @exr:quin-transitive-transposition. The lemma `Polynomial.Gal.card_complex_roots_eq_card_real_add_card_not_gal_inv` counts the roots that complex conjugation moves, as in @prop:quin-conjugation. `Polynomial.Gal.galActionHom_bijective_of_prime_degree` is @thm:quin-prime-two-nonreal: for $f$ irreducible over $\mathbb{Q}$ of prime degree with exactly two nonreal roots, the action of the group on the roots is all of $S_p$. Its primed form assumes between one and three nonreal roots, which by parity means two. The group of the general polynomial and the transitive subgroups of $S_5$ are not yet in Mathlib.

## Other books

[@dummitfoote2004, Sections 14.6 and 14.7] compute the Galois group of the general polynomial and prove that the general quintic is not solvable by radicals. They treat $x^5 - 6x + 3$ as we treat $x^5 - 4x + 2$. Tignol [@tignol2016] follows Lagrange, Ruffini, Abel and Galois in their own terms. Klein's lectures [@klein1884] remain the classic account of the quintic and the icosahedron.
