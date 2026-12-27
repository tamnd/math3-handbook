---
title: Notes
---

## History

The transfer appears in a short paper of Schur from 1902 [@schur1902]. It proves a theorem of Frobenius without characters. It also has a direct proof that a central subgroup of an order prime to its index is a direct factor, our @cor:tnsf-central-factor. The multiplier that carries his name comes from his paper of 1904 on projective representations [@schur1904].

In 1900 Burnside gave conditions on the order of a group of odd order under which it has a normal subgroup of index $p$, for its smallest prime $p$ [@burnside1900]. The second edition of his book has the normal complement theorem in Section 243. The proof there uses matrices with one entry other than 0 in each row and column, and a product of these entries [@burnside1911]. The same place has the corollary that a group is solvable if its order is divisible neither by 12 nor by the cube of a prime. It follows from our @cor:tnsf-eight-or-twelve.

The search for the orders of simple groups is older. Hölder showed in 1892 that 60 and 168 are the only ones up to 200 [@holder1892]. Cole went on to 500 and then to 660. The simple orders there are 360, 504 and 660, and the group of order 504 was new [@cole1892; @cole1893]. Burnside continued to 1092 [@burnside1895]. Hölder's count of the groups of squarefree order is from 1895 [@holder1895].

In 1929 Artin turned a question on ideals in number fields into a question on the transfer of a finite group [@artin1929].

## Where it goes

Chapter 5 takes up the case that @thm:tnsf-burnside leaves out, a Sylow subgroup that is not abelian or not central in its normalizer. It computes $P \cap G'$ for all $P$, and gives a criterion of Frobenius for a normal $p$-complement. Chapter 7 studies perfect groups that are simple up to their center. The smallest one that is not simple itself is $\mathrm{SL}_2(5)$. Chapter 8 proves the simplicity of the groups $\mathrm{PSL}_n(q)$, five of which appeared in the sieve. In A8 the theorem of Burnside on two primes is proved with characters (@thm:bpq-burnside). A10 explains the Schur multiplier as a homology group (@eq:grss-hopf).

## Other books

[@isaacs2008, Chapter 5] is close to Sections 4.2 to 4.6, with more theorems on normal complements. [@kurzweil2004, Chapter 7] combines the transfer with quotients that are $p$-groups. [@huppert1967, Chapter IV] has the most material. [@rotman1995, Chapter 7] treats extensions, the transfer and the Schur multiplier in one chapter. [@aschbacher2000, Sections 33 and 37] is brief and contains central extensions of perfect groups.

Mathlib has the transfer as `MonoidHom.transfer`, the normal complement theorem as `MonoidHom.ker_transferSylow_isComplement'`, and the structure of the groups with cyclic Sylow subgroups as `isZGroup_iff_exists_mulEquiv` [@mathlib2026]. Perfect groups are there too, and so is the focal subgroup theorem, `Subgroup.commutator_inf_eq_focalSubgroup`. Hölder's formula, the description of $V(G)$ in @thm:tnsf-abelian-sylow and universal central extensions of groups are not.
