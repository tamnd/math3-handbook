---
title: Summary
---

- The measure $\mathcal{H}^s$ of this book is the measure of N6 times $\omega_s 2^{-s}$ (@def:hcov-hausdorff). Covers by balls give at most the factor $2^s$ more (@prop:hcov-spherical).
- Steiner symmetrization keeps the volume and does not increase the diameter (@lem:hcov-steiner). So a ball has the largest volume among all sets of its diameter (@thm:hcov-isodiametric). So $\mathcal{H}^n(A) = \mathcal{S}^n(A) = |A|$ on $\mathbb{R}^n$ (@thm:hcov-lebesgue).
- Closed balls with bounded radii and with centers in a bounded set $A$, one or more at each point of $A$, contain $9^n$ families of disjoint balls that together cover $A$ (@thm:hcov-besicovitch). So small disjoint balls fill any set up to a null set of a Radon measure (@thm:hcov-fill-radon).
- The derivative $D_\mu \nu$ exists $\mu$-almost everywhere, and it is the density of the absolutely continuous part of $\nu$ (@thm:hcov-differentiation). Almost every point is a Lebesgue point (@cor:hcov-lebesgue-points).
- Upper density $\ge t$ on $A$ gives $\mu(A) \ge t \, \mathcal{H}^s(A)$, and upper density $\le t$ gives $\mu(A) \le 2^s t \, \mathcal{H}^s(A)$ (@thm:hcov-density-comparison).
- A set of locally finite measure has upper density between $2^{-s}$ and $1$ at almost all of its points (@cor:hcov-density-bounds). For the content the lower bound holds for every set (@prop:hcov-content-density).
- A vector Radon measure is a unit vector field times its total variation (@prop:hcov-polar). It is the same thing as a locally bounded functional on $C_c(\Omega; \mathbb{R}^N)$ (@thm:hcov-vector-riesz).
- Local bounds give a weak-star convergent subsequence (@thm:hcov-weak-compactness). In the limit variation can get lost, but it cannot appear (@prop:hcov-weak-limits).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\omega_n$ | the volume of the unit ball in R^n, as \omega_n | @eq:hcov-omega |
| $\mathcal{H}^s$ | the Hausdorff measure with the constant \omega_s 2^{-s} in front of the sum of the (diam U_j)^s, so that \mathcal{H}^n is Lebesgue measure on R^n | @eq:hcov-hausdorff |
| $\mathcal{H}^s_\delta$ | the Hausdorff sums with the constant \omega_s 2^{-s}, as \mathcal{H}^s_\delta | @eq:hcov-hausdorff |
| $\mathcal{S}^s$ | the spherical Hausdorff measure of dimension s, from covers by balls only, as \mathcal{S}^s | @def:hcov-spherical |
| $A^s$ | the Steiner symmetrization of a set A in a fixed direction | @eq:hcov-steiner |
| $N(n)$ | the count 9^n of families of disjoint balls that is enough in the covering theorem of Besicovitch in R^n, as N(n) | @thm:hcov-besicovitch |
| $D_\mu \nu$ | the derivative of a Radon measure \nu by a Radon measure \mu, the limit of \nu(B(x, r))/\mu(B(x, r)) for r to 0 | @def:hcov-derivative |
| $\mu \llcorner A$ | the restriction of a measure, a form or a current to a set, as \mu \llcorner A, with (\mu \llcorner A)(B) = \mu(A \cap B) | @sec:hcov-densities |
| $\Theta^s(\mu, x)$ | the density of dimension s of a measure at a point, the limit of \mu(B(x, r))/(\omega_s r^s) for r to 0, as \Theta^s(\mu, x) | @def:hcov-density |
| $\Theta^{*s}(\mu, x)$ | the upper density of dimension s of a measure at a point, as \Theta^{*s}(\mu, x) | @eq:hcov-density |
| $\Theta_*^s(\mu, x)$ | the lower density of dimension s of a measure at a point, as \Theta_*^s(\mu, x) | @eq:hcov-density |
| $\lvert \nu \rvert$ | the total variation of a vector Radon measure, as \lvert \nu \rvert; for a set it is Lebesgue measure and for a vector the length | @eq:hcov-variation |
| $C_c(\Omega; \mathbb{R}^N)$ | the continuous maps with compact support from an open set \Omega to R^N, as C_c(\Omega; \mathbb{R}^N) | @thm:hcov-vector-riesz |
