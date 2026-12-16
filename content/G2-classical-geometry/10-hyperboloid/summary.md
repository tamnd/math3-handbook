---
title: Summary
---

- The Lorentz form $\langle x, y \rangle = x_1 y_1 + x_2 y_2 - x_3 y_3$ sorts vectors into timelike, spacelike and lightlike (@def:hyb-lorentz-form, @def:hyb-timelike). For timelike vectors the Cauchy-Schwarz inequality turns around (@thm:hyb-reverse-cauchy-schwarz).
- The hyperboloid model is the upper sheet $\langle x, x \rangle = -1$, with $\cosh d(x, y) = -\langle x, y \rangle$ (@def:hyb-hyperboloid). Its lines are cut out by planes $n^{\perp}$ with spacelike normals (@prop:hyb-line-normal), and the line through $x$ and $y$ has the normal $J(x \times y)$ (@prop:hyb-unique-line).
- The isometries are the matrices of $\mathrm{O}^+(2,1)$ (@thm:hyb-isometries), and each is a product of at most three reflections (@thm:hyb-three-reflections, @lem:hyb-swap).
- An isometry with determinant $1$ is elliptic, parabolic or a translation, as its trace is less than, equal to or greater than $3$ (@thm:hyb-classification).
- The laws of cosines and sines hold with $\cosh$ and $\sinh$ (@thm:hyb-law-cosines, @thm:hyb-law-sines), the angles fix the sides (@thm:hyb-dual-law-cosines), and the angle sum is less than $\pi$ (@thm:hyb-angle-sum).
- Two lines meet, are limiting parallel or are ultraparallel as $|\langle m, n \rangle|$ is less than, equal to or greater than $1$ (@prop:hyb-two-reflections). The angle of parallelism satisfies $\tan(\Pi(d)/2) = e^{-d}$ (@thm:hyb-angle-of-parallelism).
- $\mathbf{H}^2$ is a Hilbert plane in which Playfair's axiom fails, so the parallel postulate is independent (@thm:hyb-independence). @alg:hyb-decompose and @alg:hyb-classify compute with isometries.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\langle x, y \rangle$ | the Lorentz form | @sec:hyb-lorentz |
| $\mathbf{H}^2$ | the hyperboloid model of the hyperbolic plane | @sec:hyb-model |
| $L_n$ | the line with the unit normal $n$ | @sec:hyb-model |
| $\mathrm{O}(2,1)$ | the Lorentz group | @sec:hyb-lorentz-group |
| $\mathrm{O}^+(2,1)$ | the subgroup of the Lorentz group that keeps the upper sheet | @sec:hyb-lorentz-group |
| $r_n$ | the reflection in $L_n$ | @sec:hyb-lorentz-group |
| $R_\theta$, $B_t$, $P_s$ | the model rotation, translation and parabolic map | @sec:hyb-classification |
| $\Pi(d)$ | the angle of parallelism | @sec:hyb-parallels |
