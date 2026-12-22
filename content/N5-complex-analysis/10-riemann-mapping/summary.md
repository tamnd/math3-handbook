---
title: Summary
---

- An exhaustion of a region $U$ by compact sets gives a metric on $C(U)$ whose convergence is locally uniform convergence (@def:rmt-exhaustion, @prop:rmt-metric). The space is complete, and $H(U)$ is closed in it (@thm:rmt-complete).
- A family is locally bounded if it is bounded on each compact set, and normal if every sequence has a locally uniformly convergent subsequence (@def:rmt-locally-bounded, @def:rmt-normal-family). By Cauchy's estimates a locally bounded family is equicontinuous on compact sets (@prop:rmt-equicontinuous).
- Montel's theorem: a locally bounded family in $H(U)$ is normal (@thm:rmt-montel). The converse holds too.
- On a simply connected region an injective function with no zeros has an injective square root whose image misses its negative (@prop:rmt-square-root). Locally uniform limits of injective maps are injective or constant (@thm:rmt-injective-limit).
- The Riemann mapping theorem: a simply connected region $U \ne \mathbb{C}$ has exactly one conformal map onto $\mathbb{D}$ with $f(a) = 0$ and $f'(a) > 0$ (@thm:rmt-riemann-mapping, @thm:rmt-uniqueness). So there are two classes of simply connected regions (@cor:rmt-two-classes).
- The proof takes the injective map into the disc with the largest $|f'(a)|$. It exists by Montel's theorem, and it is onto, since a square root and two disc maps would make $|f'(a)|$ larger (@prop:rmt-extremal, @prop:rmt-onto, @eq:rmt-koebe-derivative).
- For a region these conditions agree (@thm:rmt-simply-connected). The region is simply connected; the index of each closed curve about each outside point is $0$; every holomorphic function has a primitive; every function without zeros has a logarithm, or a square root.
- The map of a Jordan region extends to a homeomorphism of the closures (@thm:rmt-caratheodory). The Koebe function maps $\mathbb{D}$ onto $\mathbb{C} \setminus (-\infty, -\frac14]$ (@def:rmt-koebe-function). Every normalized univalent image contains $D(0, \frac14)$ (@thm:rmt-koebe-quarter). So the conformal radius lies between $d$ and $4d$ (@cor:rmt-conformal-radius).
- Koebe's iteration repeats the square root step at the nearest boundary point. It converges to the Riemann map, and the Schwarz lemma gives two-sided bounds for $f'(a)$ at each step (@alg:rmt-koebe, @prop:rmt-koebe-bracket, @thm:rmt-koebe-converges).
