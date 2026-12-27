---
title: Notes
---

## History

Schur's paper of 1904 on projective representations contains the existence of a complement for a central normal subgroup [@schur1904]. Zassenhaus wrote the general theorem into his textbook of 1937. He credited the existence to Schur and proved the conjugacy when $N$ or $G/N$ is solvable [@zassenhaus1937]. The odd order theorem of 1963 removed this assumption [@feitthompson1963]. Gaschütz published his theorem on abelian normal $p$-subgroups in 1952, in a paper on extensions of finite groups [@gaschutz1952].

P. Hall proved in 1928 that a solvable group of order $mn$, with $m$ and $n$ prime to each other, has a subgroup of order $m$, and that all of them are conjugate [@hall1928]. The converse followed in 1937, with Burnside's theorem as the start of the induction [@hall1937]. A year later came his paper on Sylow systems [@hall1938]. The lemma on three solvable subgroups is usually named after Wielandt.

Huppert's paper of 1954 is about the maximal subgroups of finite groups, and @thm:schz-huppert is credited to it [@huppert1954]. Carter found his subgroups in 1961 [@carter1961]. Many classes of groups besides the nilpotent ones lead to conjugate subgroups in solvable groups in a similar way. This became a theory of its own. Glauberman's lemma is from 1964 [@glauberman1964].

## Where it goes

Coprime action is a daily tool in the rest of this book. Chapter 5 uses it to decide when a group has a normal $p$-complement. In Chapter 6 a Frobenius group is a semidirect product with coprime orders, and @thm:schz-abelian finds its complement when the kernel is abelian. Chapter 11 looks at the proof of the odd order theorem, which removes the solvability assumptions of @thm:schz-conjugacy and @lem:schz-glauberman. A10 explains @thm:schz-abelian and @thm:schz-gaschutz by the groups $H^1$ and $H^2$. The first one describes the classes of complements, and the second one the obstacle to a complement.

## Other books

[@isaacs2008, Chapter 3] treats complements, Hall subgroups and coprime action in the order of this chapter. [@kurzweil2004, Chapters 3, 6 and 8] is shorter and has a whole chapter on groups that act on groups. [@huppert1967, Chapters I and VI] is the longest account, with Sylow systems, Carter subgroups and supersolvable groups. [@aschbacher2000, Chapter 6] is brief. For algorithms see [@holt2005].

Mathlib has the existence part of the Schur-Zassenhaus theorem as `Subgroup.exists_right_complement'_of_coprime`, and the same with the complement on the other side [@mathlib2026]. The conjugacy of complements, Hall subgroups, coprime action, Carter subgroups and supersolvable groups are not there.
