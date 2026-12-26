---
title: Summary
---

- An area form has no local shape (@ex:darb-cylinder), and a metric has one. A symplectic form must be closed for coordinates with constant coefficients (@ex:darb-not-closed).
- A symplectomorphism is a diffeomorphism that keeps the forms (@def:darb-symplectomorphism). Examples of symplectic manifolds are $\mathbb{R}^{2n}$, surfaces with area forms, cotangent bundles, products and symplectic submanifolds (@def:darb-symplectic-submanifold).
- $\mathbb{C}P^n$ has the form $\omega_{\mathrm{FS}}$ with $\pi^*\omega_{\mathrm{FS}} = \iota^*\omega_0$ on $S^{2n+1}$. A complex line has the area $\pi$ (@prop:darb-fubini-study). The open unit ball is $\mathbb{C}P^n$ without a hyperplane (@prop:darb-ball-in-cpn).
- On a closed symplectic manifold $[\omega]^k \ne 0$ for $0 \le k \le n$ (@thm:darb-cohomology). So $S^{2n}$ with $n \ge 2$ and $S^1 \times S^3$ have no symplectic form (@cor:darb-no-sphere).
- $M_{\mathrm{KT}} = \mathbb{R}^4/\Gamma$ is a closed symplectic manifold with $b_1 = 3$ (@prop:darb-kodaira-thurston).
- Moser's method: if $\omega_t' = d\sigma_t$ and $i_{X_t}\omega_t = -\sigma_t$, then the flow of $X_t$ satisfies $\varphi_t^*\omega_t = \omega_0$ (@lem:darb-time-derivative, @lem:darb-moser-equation).
- On a closed manifold a path of symplectic forms with a constant class is a path of one form up to diffeomorphisms (@thm:darb-moser-stability). Without compactness this is false (@exr:darb-infinite-area).
- A closed form that is $0$ on $Q$ has a primitive near $Q$ that vanishes at the points of $Q$ (@lem:darb-relative-poincare). With $Q$ a point this gives Darboux's theorem: near each point $\omega = \sum_i dq_i \wedge dp_i$ (@thm:darb-darboux).
- Two positive volume forms on a closed connected oriented manifold with the same integral are related by an isotopy (@thm:darb-moser-volume). So the genus and the area describe a closed connected surface with an area form (@cor:darb-surfaces).
- The exponential map of a metric gives a tubular neighborhood of a compact submanifold (@thm:darb-tubular). Two symplectic forms that agree on $T_xM$ for all $x \in Q$ are related near $Q$ (@thm:darb-neighborhood), and a compact group can be respected (@cor:darb-equivariant).
- A neighborhood of a compact symplectic submanifold is determined by its form and by $N^\omega Q$ (@thm:darb-symplectic-neighborhood).
- Products of Hamiltonian flows with compact support move any $k$ points of a connected symplectic manifold to any other $k$ points (@thm:darb-transitive).

## Symbols

| Symbol | Meaning | Section |
|---|---|---|
| $\operatorname{Symp}(M, \omega)$ | the group of the symplectomorphisms of $(M, \omega)$ | @sec:darb-examples |
| $\omega \oplus \omega'$ | the form $\pi_1^*\omega + \pi_2^*\omega'$ on the product $M \times M'$ | @sec:darb-examples |
| $\omega_{\mathrm{FS}}$ | the Fubini-Study form of $\mathbb{C}P^n$, for which a complex line has the area $\pi$ | @sec:darb-examples |
| $M_{\mathrm{KT}}$ | the Kodaira-Thurston manifold, the quotient of $\mathbb{R}^4$ by the group $\Gamma$ | @sec:darb-topology |
| $\varphi_H^t$ | the flow of the Hamiltonian field $X_H$ at the time $t$ | @sec:darb-tubular |
| $N^\omega Q$ | the symplectic normal bundle of a symplectic submanifold $Q$ | @sec:darb-tubular |
| $\mathcal{G}(M)$ | the group of the finite products of time-one maps of Hamiltonian flows with compact support | @sec:darb-transitive |
