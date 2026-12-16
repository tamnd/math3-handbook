---
title: Summary
---

- A map is conformal at $a$ if its derivative keeps angles and their sense (@def:conf-conformal). A map with an invertible derivative is conformal exactly when it is complex differentiable, with $f'(a) \ne 0$ (@thm:conf-holomorphic-conformal).
- Two regions are conformally equivalent if a bijective holomorphic map joins them (@def:conf-equivalent), and its inverse is holomorphic (@prop:conf-inverse). The plane is not conformally equivalent to the disc.
- A Möbius map $\frac{az + b}{cz + d}$ is a bijection of $\hat{\mathbb{C}}$, its matrix is fixed up to a factor, and composition is the matrix product (@def:conf-mobius, @thm:conf-mobius-group). It maps circles in $\hat{\mathbb{C}}$ to circles in $\hat{\mathbb{C}}$ (@thm:conf-circles).
- One Möbius map sends three given points to three given points (@prop:conf-three-points, @alg:conf-three-points). The cross-ratio is invariant, and it is real exactly for four points on a circle (@def:conf-cross-ratio, @thm:conf-cross-ratio). Möbius maps keep symmetric points (@def:conf-symmetric-points, @thm:conf-symmetry).
- The Cayley transform $\frac{z - i}{z + i}$ maps $\mathbb{H}$ onto $\mathbb{D}$ (@def:conf-cayley). The automorphisms of $\mathbb{D}$ are $e^{i\theta} \frac{z - a}{1 - \bar a z}$ (@thm:conf-disc-automorphisms), and those of $\mathbb{H}$ are the real matrices of determinant $1$ (@prop:conf-half-plane-automorphisms).
- The Schwarz lemma: a holomorphic $f \colon \mathbb{D} \to \mathbb{D}$ with $f(0) = 0$ has $|f(z)| \le |z|$ and $|f'(0)| \le 1$, with equality only for turns (@thm:conf-schwarz-lemma). The Schwarz-Pick lemma removes the condition $f(0) = 0$ (@thm:conf-schwarz-pick), and holomorphic maps of the disc do not increase the hyperbolic distance (@def:conf-hyperbolic-distance, @cor:conf-hyperbolic-contraction).
- A Möbius map other than the identity has one or two fixed points, and the trace decides its type: parabolic, elliptic, hyperbolic or loxodromic (@thm:conf-types).
- Powers map sectors onto sectors, the exponential maps strips onto half planes, the sine maps a half strip onto $\mathbb{H}$. Joukowski's map $z + \frac1z$ takes the outside of the disc onto the plane minus $[-2, 2]$ (@prop:conf-joukowski).
- A conformal map of $\mathbb{H}$ onto a polygon has the derivative $A \prod (z - x_k)^{-\alpha_k}$ (@thm:conf-schwarz-christoffel). For a rectangle the sides are elliptic integrals, which the program computes (@alg:conf-schwarz-christoffel).
- Harmonic functions stay harmonic under holomorphic maps (@prop:conf-harmonic-composition), so conformal maps move Dirichlet problems from one region to another (@cor:conf-dirichlet-transfer).
