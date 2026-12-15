---
title: Summary
---

- The order profile of a finite group lists, for each $d$, the number of its elements of order $d$ (@def:cls-order-profile). It is an invariant of isomorphism, and @alg:cls-order-profile computes it from a table. With Lagrange, Cauchy and Sylow, the profile is the main tool of the chapter.
- A group of prime order $p$ is cyclic (@prop:cls-prime). A group of order $p^2$ is $\mathbb{Z}/p^2$ or $\mathbb{Z}/p \times \mathbb{Z}/p$ (@prop:cls-p-squared).
- A group of order $2p$, for an odd prime $p$, is $\mathbb{Z}/2p$ or $D_p$ (@prop:cls-2p). For primes $p < q$, a group of order $pq$ is cyclic when $p \nmid q - 1$, and there is one more group $\mathbb{Z}/q \rtimes \mathbb{Z}/p$ when $p \mid q - 1$ (@thm:cls-pq).
- There are five groups of order 8: $\mathbb{Z}/8$, $\mathbb{Z}/4 \times \mathbb{Z}/2$, $(\mathbb{Z}/2)^3$, $D_4$ and the quaternion group $Q_8$ (@thm:cls-order-eight).
- There are five groups of order 12: $\mathbb{Z}/12$, $\mathbb{Z}/2 \times \mathbb{Z}/6$, $A_4$, $D_6$ and the dicyclic group $\mathrm{Dic}_3 = \mathbb{Z}/3 \rtimes \mathbb{Z}/4$ (@def:cls-dicyclic, @thm:cls-order-twelve). The number $n_3$ of Sylow 3-subgroups splits them: $n_3 = 4$ only for $A_4$, the only subgroup of order 12 in $S_4$ (@lem:cls-s4-twelve).
- There are 28 groups of order at most 15 (@thm:cls-table). Two groups of the same order $n \leq 15$ are isomorphic exactly when they have the same profile (@prop:cls-profiles-differ), and @fig:cls-decision names a group of order 8 or 12 with at most two questions. @alg:cls-isomorphic tests two small groups for isomorphism by a search over the images of generators.
- There are five groups of order $p^3$ for every prime $p$ (@prop:cls-p-cubed) and fourteen of order 16. At order 16 the profile no longer decides: $\mathbb{Z}/4 \rtimes \mathbb{Z}/4$ and $\mathbb{Z}/4 \times \mathbb{Z}/4$ share a profile (@ex:cls-sixteen). The counts grow fast at the powers of 2, and the groups of order up to 2000 have been listed by computer.
