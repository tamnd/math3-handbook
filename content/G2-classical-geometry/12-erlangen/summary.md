---
title: Summary
---

- A Klein geometry is a set with a transitive group, and its theorems speak of the invariants of the group (@def:erl-klein-geometry, @def:erl-invariant). The larger the group, the fewer the invariants.
- The Euclidean, similarity, affine and projective groups form a chain, and a theorem of a larger group holds for each smaller one (@thm:erl-hierarchy). A proof of an invariant property may start from one figure of each orbit (@prop:erl-transfer).
- A homogeneous space is the set of the cosets of a stabilizer (@thm:erl-homogeneous). The three metric planes are $\mathrm{E}(2) / \mathrm{O}(2)$, $\mathrm{O}(3) / \mathrm{O}(2)$ and $\mathrm{O}^+(2,1) / \mathrm{O}(2)$ (@ex:erl-three-quotients), and in each the distance is a complete invariant of pairs (@prop:erl-invariants-pairs).
- In the Klein model the hyperbolic plane is the inside of a conic, its motions are the projective maps that keep the conic, and $d_K = \tfrac12 |\log (A, B; P, Q)|$ (@thm:erl-klein-distance, @thm:erl-klein-isometric). A conic with no real points gives the elliptic distance (@prop:erl-elliptic-cayley-klein), and the Euclidean distance is a limit (@prop:erl-euclidean-limit).
- The reflection $r_v(x) = x - 2 B(x, v) / B(v, v) \, v$ of a form moves $x$ to $y$ when $v = x - y$ (@def:erl-form-reflection, @lem:erl-reflection-moves-vector). One proof writes each isometry of $S^2$, $\mathrm{E}^2$ and $\mathbf{H}^2$ as at most three reflections (@thm:erl-three-reflections).
- Each element of $\mathrm{O}(B)$, for a nondegenerate form on $\mathbb{R}^n$, is a product of at most $n$ reflections, and $-I$ needs $n$ (@thm:erl-cartan-dieudonne). @alg:erl-three-reflections decomposes an isometry of each of the three planes with one formula.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $(X, G)$ | a Klein geometry | @sec:erl-program |
| $\mathrm{Sim}(2)$ | the group of the similarities of the plane | @sec:erl-program |
| $G / H$ | the set of the left cosets of $H$ in $G$ | @sec:erl-homogeneous |
| $D$, $C$ | the Klein model and its boundary conic | @sec:erl-cayley-klein |
| $\kappa$ | the central projection from $\mathbf{H}^2$ to the Klein model | @sec:erl-cayley-klein |
| $d_K$ | the Cayley-Klein distance | @sec:erl-cayley-klein |
| $\mathrm{O}(B)$ | the group of the linear maps that keep the form $B$ | @sec:erl-three-reflections |
| $r_v$ | the reflection of a form in an anisotropic vector $v$ | @sec:erl-three-reflections |
