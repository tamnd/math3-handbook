---
title: Notes
---

## History

Frobenius published his theorem in 1901, in the same year as the paper on the groups that now have his name [@frobenius1901a]. He showed this: if each element of an order prime to $p$ that normalizes a $p$-subgroup also centralizes it, then the elements of an order prime to $p$ form a characteristic subgroup. This is the step from 3 to 1 in @thm:fusn-frobenius. At the end he used the theorem to prove a result of Burnside: a group of order $p^4qr$ with three different odd primes $p, q, r$ is solvable.

Grün studied the abelian $p$-quotients of a group in a paper of 1935 and compared them with those of a normalizer [@grun1936]. Higman introduced focal series and the focal subgroup in 1953 [@higman1953]. Alperin's theorem is from 1967 [@alperin1967]. Three years later Goldschmidt gave a shorter list of subgroups that is still enough [@goldschmidt1970a]. The essential subgroups of Section 5.5 are close to his list.

Thompson's papers of 1959 and 1964 have the same title [@thompson1959; @thompson1964]. The first one has 23 pages, the second one four. Glauberman followed with a theorem on a central involution and with the subgroup $Z(J(P))$ [@glauberman1966; @glauberman1968].

The category in Section 5.8 goes back to Puig, who called it a Frobenius category [@puig2006]. Broto, Levi and Oliver connected it with topology in 2003 [@broto2003]. The books of Craven and of Aschbacher, Kessar and Oliver are introductions to fusion systems [@craven2011; @aschbacher2011].

## Where it goes

Chapter 6 uses @thm:fusn-thompson to show that a Frobenius kernel is nilpotent. Chapter 11 explains the place of $p$-local subgroups in the classification of the finite simple groups. There one knows the centralizer of an involution and wants to find the group. A26 uses fusion for blocks: each block has a $p$-subgroup and a fusion system on it.

The fusion of a subgroup $P$ also decides which cohomology classes of $P$ come from $G$. For $n \ge 1$ the $p$-part of $H^n(G, \mathbb{Z})$ consists of the classes of $H^n(P, \mathbb{Z})$ that all maps in @eq:fusn-maps respect [@cartaneilenberg1956, Chapter XII]. A10 has the tools for this.

## Other books

Isaacs treats fusion and the theorem of Frobenius in the chapter on transfer, and Thompson's theorem two chapters later [@isaacs2008, Chapters 5 and 7]. Kurzweil and Stellmacher use the action on $Z(Q)$ in a more systematic way [@kurzweil2004, Chapter 9]. For fusion systems the first part of the book of Aschbacher, Kessar and Oliver is a good next step [@aschbacher2011, Part I].

Mathlib has the focal subgroup as `Subgroup.focalSubgroup` and the theorem as `Subgroup.commutator_inf_eq_focalSubgroup` [@mathlib2026]. Alperin's theorem, essential subgroups, the theorems of Frobenius and Thompson on $p$-nilpotent groups, and fusion systems are not there.
