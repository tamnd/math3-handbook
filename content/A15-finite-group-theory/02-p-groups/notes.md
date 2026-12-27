---
title: Notes
---

## History

Sylow proved in 1872 that a group of order $p^n$ has a center other than 1 [@sylow1872]. Frattini defined his subgroup in 1885 and proved that it is nilpotent [@frattini1885]. Burnside's book of 1911 has a chapter on groups of prime power order, with the groups that have a cyclic subgroup of index $p$ [@burnside1911]. The systematic theory begins with P. Hall's paper of 1934, which has the collection formula and the regular $p$-groups [@hall1934]. Gaschütz studied the Frattini subgroup of arbitrary finite groups in 1953 [@gaschutz1953].

The theorem on 2-groups with $|P : P'| = 4$ is usually credited to Taussky, in a paper of 1937 on class fields [@taussky1937]. Kaloujnine described the Sylow subgroups of the symmetric groups of degree $p^k$ in 1948, with a calculus that writes their elements as tables of polynomials [@kaloujnine1948]. Baer found the correspondence of @exr:pgrp-baer in 1938 [@baer1938]. Thompson introduced the subgroup $J(P)$ in a short paper of 1964 [@thompson1964]. In the proof that groups of odd order are solvable, $p$-groups and their automorphisms fill a large part of the pages [@feitthompson1963].

Higman's lower bound is of 1960, and the bound of Sims is of 1965 [@higman1960; @sims1965]. In 2002 Besche, Eick and O'Brien described the construction of the groups of order at most 2000 [@besche2002]. Twenty years later Burrell corrected the number for order 1024 [@burrell2022]. The coclass conjectures of Leedham-Green and Newman are of 1980, and the proofs of the statement in @sec:pgrp-maximal-class appeared in 1994 [@leedhamgreennewman1980; @leedhamgreen1994; @shalev1994].

## Where it goes

Chapter 3 studies automorphisms of coprime order, and @thm:pgrp-coprime-automorphism is its starting point for $p$-groups. Chapter 5 uses the Thompson subgroup to decide when a group has a normal $p$-complement. In Chapter 6, @thm:pgrp-unique-subgroup gives the Sylow subgroups of a Frobenius complement. Chapter 7 uses commutators to build the Fitting subgroup of an arbitrary finite group. A10 explains the gluing of the layers by the group $H^2$.

## Other books

[@huppert1967, Chapter III] is a long and detailed account of nilpotent groups and $p$-groups. [@kurzweil2004, Chapter 5] and [@aschbacher2000, Chapter 8] are shorter and aim at the study of simple groups. [@isaacs2008, Chapter 4] treats commutators with great care. [@leedhamgreen2002] is a book about coclass and maximal class. For algorithms see [@holt2005].

Mathlib has $p$-groups as `IsPGroup`, the Frattini subgroup as `frattini` with the theorems `frattini_nongenerating` and `frattini_nilpotent`, the dihedral groups as `DihedralGroup` and the generalized quaternion groups as `QuaternionGroup` [@mathlib2026]. Part 1 of @thm:pgrp-sylow-symmetric is `Sylow.mulEquivIteratedWreathProduct`. Extraspecial groups, the Thompson subgroup and @thm:pgrp-cyclic-maximal are not there.
