---
title: Summary
---

- A bounded sequence in an infinite-dimensional space need not have a subsequence that converges in norm. An orthonormal sequence tends to $0$ when it is paired with each fixed vector (@prop:wtop-orthonormal), and the sums of unit vectors in $c_0$ have pairings that converge to a point of the bidual (@sec:wtop-examples).
- The weak topology of a normed space is the initial topology of its dual (@def:wtop-weak). Weakly convergent sequences are bounded (@prop:wtop-bounded). In finite dimension the weak and the norm topologies agree (@prop:wtop-finite-dim), and in infinite dimension the unit sphere is weakly dense in the unit ball (@prop:wtop-sphere-dense).
- A convex set is weakly closed exactly when it is closed in norm, and a weak limit is a limit in norm of convex combinations (@thm:wtop-mazur). Continuous convex functions are weakly lower semicontinuous, and a weak limit can lose norm (@cor:wtop-lower-semicontinuous).
- The weak-star topology of $X^*$ is the topology of pointwise convergence on $X$ (@def:wtop-weak-star). On $C(K)^*$ it is the convergence of the integrals of continuous functions, and the map $t \mapsto \delta_t$ is a homeomorphism onto its image (@prop:wtop-dirac). Polar sets are weak-star closed and convex (@def:wtop-polar).
- The closed unit ball of a dual space is weak-star compact, since it is a closed subset of a product of compact intervals (@thm:wtop-alaoglu). For a separable space the ball is metrizable, and bounded sequences have weak-star convergent subsequences (@prop:wtop-sequential). Each continuous map of a compact metric space has an invariant probability measure (@prop:wtop-invariant-measure), and @alg:wtop-empirical computes the empirical measures of a rotation.
- The ball of $X$ is weak-star dense in the ball of $X^{**}$ (@thm:wtop-goldstine). A Banach space is reflexive exactly when its closed unit ball is weakly compact, and then each bounded sequence has a weakly convergent subsequence (@thm:wtop-reflexive-ball). A continuous convex function that grows at infinity has a minimum on a closed convex set of a reflexive space (@prop:wtop-direct-method).
- A compact convex set in the weak or the weak-star topology is the closed convex hull of its extreme points (@thm:wtop-krein-milman). The extreme points of the dual ball of $C(K)$ are $\pm \delta_t$ (@prop:wtop-extreme-ck). The balls of $c_0$ and $L^1[0, 1]$ have no extreme points, so these spaces are not isometric to dual spaces (@prop:wtop-c0-not-dual). An extreme point of the measures that vanish on an algebra gives the Stone-Weierstrass theorem (@thm:wtop-de-branges).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\overline{B}_X$ | the closed unit ball of a normed space $X$ | @sec:weak-topologies |
| $x_n \rightharpoonup x$ | $x_n$ tends weakly to $x$ | @sec:wtop-weak |
| $\overline{\operatorname{conv}} A$ | the closed convex hull of $A$ | @sec:wtop-mazur |
| $\delta_t$ | the Dirac measure at $t$, the functional $u \mapsto u(t)$ on $C(K)$ | @sec:wtop-weak-star |
| $^\circ$ | the polar set $A^\circ$ of a set $A$, in $X^*$ | @sec:wtop-weak-star |
| $\operatorname{ext} A$ | the set of the extreme points of a convex set $A$ | @sec:wtop-krein-milman |
