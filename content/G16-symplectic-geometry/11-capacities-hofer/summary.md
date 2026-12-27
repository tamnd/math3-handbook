---
title: Summary
---

- A capacity is a size of sets in $\mathbb{R}^{2n}$ that is monotone under symplectic embeddings, scales like an area, and gives $\pi$ to $B^{2n}(1)$ and $Z(1)$ (@def:hofr-capacity). The width $w_G$ is the smallest one and $c_Z$ the largest (@prop:hofr-extremal).
- All capacities give $\min_j a_j$ to $E(a)$ and $P(a)$ (@prop:hofr-ellipsoid). So two ellipsoids of the same volume can have different capacities.
- The Hofer-Zehnder capacity is the supremum of $\max H$ over functions without fast closed orbits (@def:hofr-hz-capacity). It is a capacity by @thm:nsqz-periodic (@thm:hofr-hz).
- If a band of levels has a finite capacity, then a dense set of its levels carries closed orbits (@thm:hofr-dense-orbits). A compact hypersurface of contact type in $\mathbb{R}^{2n}$ carries a closed orbit (@thm:hofr-weinstein-rn).
- A diffeomorphism that is a uniform limit of symplectic diffeomorphisms is symplectic (@thm:hofr-eliashberg-gromov). The proof compares a map with its derivative on small ellipsoids (@lem:hofr-cover).
- The Hofer norm of a Hamiltonian map is the infimum of $\int_0^1 \operatorname{osc} H_t \, dt$ (@def:hofr-hofer-norm). The distance $\lVert \varphi^{-1}\psi \rVert$ is invariant under left and right products (@cor:hofr-bi-invariant).
- A shear displaces $B^{2n}(r)$ with the energy $\pi r^2$ (@prop:hofr-displace-ball), and no map does it with less than $\frac12\pi r^2$ (@thm:hofr-energy-capacity). So the Hofer distance on $\operatorname{Ham}(\mathbb{R}^{2n})$ is a metric (@cor:hofr-nondegenerate).
- The smallest ball that contains a symplectic image of $E(1, a)$ follows a staircase with the Fibonacci numbers up to $\tau^4$, and the volume above $\frac{289}{36}$ (@thm:hofr-staircase).
- Viterbo's inequality $c(K)^n \le n!\operatorname{vol}(K)$ fails for the product of two pentagons (@thm:hofr-pentagon). For $c_{EHZ}$ on symmetric products $K \times K^\circ$ it is equivalent to Mahler's conjecture.

## Symbols

| Symbol | Meaning | Section |
|---|---|---|
| $c$ | a symplectic capacity | @sec:hofr-capacities |
| $w_G(A)$ | the Gromov width, the supremum of $\pi r^2$ over balls that embed | @sec:hofr-capacities |
| $c_Z(A)$ | the cylindrical capacity | @sec:hofr-capacities |
| $P(a)$ | the polydisc $\{ \pi\lvert z_j\rvert^2 < a_j \}$ | @sec:hofr-capacities |
| $m(H)$ | the largest value of $H$ | @sec:hofr-hofer-zehnder |
| $c_{HZ}(U)$ | the Hofer-Zehnder capacity | @sec:hofr-hofer-zehnder |
| $\operatorname{osc} f$ | the oscillation $\max f - \min f$ | @sec:hofr-norm |
| $L(H)$ | the Hofer length $\int_0^1 \operatorname{osc} H_t \, dt$ | @sec:hofr-norm |
| $\lVert \varphi \rVert$ | the Hofer norm of a Hamiltonian map | @sec:hofr-norm |
| $d(\varphi, \psi)$ | the Hofer distance $\lVert \varphi^{-1}\psi \rVert$ | @sec:hofr-norm |
| $e(A)$ | the displacement energy of a set | @sec:hofr-energy |
| $s(a)$ | the infimum of the $\mu$ such that $E(1, a)$ embeds symplectically into the ball $E(\mu, \mu)$ | @sec:hofr-staircase |
| $N(a, b)$ | the numbers $ia + jb$ in increasing order | @sec:hofr-staircase |
| $c_{EHZ}(K)$ | the Ekeland-Hofer-Zehnder capacity of a convex domain | @sec:hofr-viterbo |
| $h_T$ | the support function of $T$ | @sec:hofr-viterbo |
| $K^\circ$ | the polar body of $K$ | @sec:hofr-viterbo |
