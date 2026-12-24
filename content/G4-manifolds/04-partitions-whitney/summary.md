---
title: Summary
---

- The function $g(t) = e^{-1/t}$ for $t > 0$, and $0$ for $t \le 0$, is smooth with all derivatives $0$ at $0$ (@lem:pou-flat). From it come the smooth step $h$ (@lem:pou-step) and the bump functions $b_{r,R}$ on $\mathbb{R}^n$ (@eq:pou-bump-rn). On a manifold, each closed set $A$ inside an open set $U$ has a bump function, which is $1$ on $A$ and supported in $U$ (@def:pou-bump, @prop:pou-cutoff).
- A smooth partition of unity subordinate to an open cover is a locally finite family of smooth functions $\psi_\alpha \ge 0$ with the sum $1$ and $\operatorname{supp} \psi_\alpha \subseteq U_\alpha$ (@def:pou-partition). Each open cover of a smooth manifold has one, by a compact exhaustion and bump functions on rings (@thm:pou-partition-exists).
- Partitions of unity glue local objects into global ones. They extend smooth functions from closed sets (@prop:pou-extension), give smooth exhaustion functions (@prop:pou-exhaustion), and make each closed set the zero set of a smooth function (@prop:pou-zero-set).
- A set of measure zero in a manifold is one that has measure zero in each chart (@def:pou-measure-zero), and smooth maps between manifolds of the same dimension keep this property (@prop:pou-measure-zero-invariant). Sard's theorem says that the critical values of a smooth map have measure zero (@thm:pou-sard). So almost every value is regular.
- Each compact smooth $n$-manifold embeds in some $\mathbb{R}^N$ (@prop:pou-compact-embedding). Projections to hyperplanes along almost every direction keep it embedded down to $N = 2n + 1$, and keep an immersion down to $N = 2n$: the Whitney embedding theorem (@thm:pou-whitney). The projective plane embeds in $\mathbb{R}^4$ (@prop:pou-rp2-r4), and Boy's surface immerses it in $\mathbb{R}^3$.
- A map is transverse to a submanifold $Z$ when the image of its differential and the tangent spaces of $Z$ span the tangent space at each point of $Z$ that it meets (@def:pou-transverse). Then the preimage of $Z$ is a submanifold of the same codimension (@prop:pou-transversality). In a family of maps that is transverse to $Z$ as a whole, almost every member is transverse to $Z$ (@prop:pou-parametric).
- For $M$ compact and $N$ connected of the same dimension, the parity of the number of preimages of a regular value is the same for all regular values. It does not change under smooth homotopy (@thm:pou-mod2-degree). It is the degree modulo $2$ (@def:pou-mod2-degree).
- There is no smooth retraction of $\bar{B}^n$ onto $S^{n-1}$ (@prop:pou-no-retraction). So each continuous map $\bar{B}^n \to \bar{B}^n$ has a fixed point, which is Brouwer's theorem (@thm:pou-brouwer).
- Each smooth manifold has a smooth triangulation, unique up to subdivision (@thm:pou-triangulation). This gives the triangulations of surfaces that G3 used for the theorem of Gauss and Bonnet.
- By computer, a partition of unity on the circle is built from three bumps (@alg:pou-partition). The degree of a map of the circle is found by counting the sign changes of an angle difference (@alg:pou-degree).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{supp} f$ | the support of a function $f$, the closure of the set where $f$ is not $0$ | @sec:pou-bumps |
| $f \pitchfork Z$ | the smooth map $f$ is transverse to the submanifold $Z$ | @sec:pou-transversality |
| $\deg_2 f$ | the degree modulo $2$ of a smooth map $f$ from a compact manifold to a connected manifold of the same dimension | @sec:pou-degree-mod-2 |
