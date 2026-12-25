---
title: Summary
---

- The meromorphic functions on a compact Riemann surface $X$ form a field $\mathcal{M}(X)$. If $f$ has degree $n \geq 1$, then $\mathcal{M}(X)$ is an extension of $\mathbb{C}(f)$ of degree $n$, and it is $\mathbb{C}(x)[y]/(P)$ for an irreducible polynomial $P$ (@def:acrv-function-field, @lem:acrv-symmetric, @lem:acrv-values, @thm:acrv-finite-extension, @thm:acrv-primitive). For two functions with one common pole, linear algebra finds the equation (@alg:acrv-relation).
- A divisor $D$ is very ample if and only if $l(D - p - q) = l(D) - 2$ for all $p, q$. This holds if $\deg D \geq 2g + 1$, so $X$ has an embedding in $\mathbb{P}^{g + 1}$ (@def:acrv-very-ample, @prop:acrv-separate, @thm:acrv-very-ample).
- The image of an embedding in $\mathbb{P}^n$ is a smooth projective algebraic curve. So every compact Riemann surface is algebraic, and its meromorphic functions are the rational functions of the coordinates (@def:acrv-projective-curve, @lem:acrv-projection, @thm:acrv-algebraic, @cor:acrv-rational-functions).
- Holomorphic maps $X \to Y$ that are not constant correspond to the homomorphisms $\mathcal{M}(Y) \to \mathcal{M}(X)$ over $\mathbb{C}$. Two surfaces are biholomorphic if and only if their function fields are isomorphic over $\mathbb{C}$ (@prop:acrv-field-maps, @thm:acrv-equivalence). A surface with a function of degree $2$ has an equation $y^2 = h(x)$, where $h$ has distinct roots (@prop:acrv-hyperelliptic-equation).
- For $g \geq 2$ the canonical map is an embedding if and only if $X$ is not hyperelliptic. In the hyperelliptic case it is the function of degree $2$ followed by a rational normal curve. The surfaces of genus $3$ that are not hyperelliptic are the smooth plane quartics (@def:acrv-canonical-map, @thm:acrv-canonical, @prop:acrv-hyperelliptic-canonical, @prop:acrv-genus-three).
- On a smooth plane curve of degree $d$ the divisor $(d - 3) H$ is canonical, and the genus is $(d - 1)(d - 2)/2$. It is never $2$ (@prop:acrv-plane-genus, @prop:acrv-not-plane). A node lowers the genus by $1$. The closure of $y^2 = x^5 - 1$ has one singular point, with $\delta = 4$ (@def:acrv-delta, @prop:acrv-nodes, @prop:acrv-hyperelliptic-closure, @alg:acrv-genus).
- The surfaces of genus $1$ are the smooth plane cubics. If the origin is a flex, three points have the sum $0$ if and only if they are the points where a line meets the cubic (@prop:acrv-cubic, @prop:acrv-group-law).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{M}(X)$ | the field of the meromorphic functions on $X$ | @sec:acrv-function-field |
| $\varphi_D$ | the map to a projective space given by a basis of $L(D)$ | @sec:acrv-embedding |
| $F^*$ | the homomorphism $h \mapsto h \circ F$ of function fields | @sec:acrv-equivalence |
| $\varphi_K$ | the canonical map, given by a basis of $\Omega(X)$ | @sec:acrv-canonical |
| $\delta_q$ | the number that measures how singular a plane curve is at $q$ | @sec:acrv-canonical |
