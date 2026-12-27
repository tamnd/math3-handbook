---
title: Summary
---

- A moment map collects Hamiltonians $\mu_\xi$ of the fields of an action, and we ask that $\xi \mapsto \mu_\xi$ is linear (@def:momt-moment-map). It exists if $H^1(M; \mathbb{R}) = 0$ or $\mathfrak{g} = [\mathfrak{g}, \mathfrak{g}]$ (@prop:momt-existence). For a compact group a mean makes it equivariant (@thm:momt-equivariant). If $\omega = -d\lambda$, an action that keeps $\lambda$ has the moment map $\lambda(\xi_M)$ (@prop:momt-exact).
- A linear action has the moment map $\frac12\omega_0(\xi z, z)$ (@prop:momt-linear). For $U(n)$ it is $zz^*$, and for the torus it is $(\pi\lvert z_j\rvert^2)$ (@ex:momt-unitary, @ex:momt-torus). On $\mathbb{C}P^n$ the group $U(n + 1)$ has the moment map $zz^*/\lvert z\rvert^2$ (@prop:momt-projective).
- Each coadjoint orbit has a symplectic form, and its inclusion in $\mathfrak{g}^*$ is a moment map (@thm:momt-kks). For a connected group the orbits are the symplectic leaves of $\mathfrak{g}^*$ (@thm:momt-leaves). An equivariant moment map is a Poisson map (@prop:momt-poisson-map).
- The orbits of $U(n)$ are the sets of Hermitian matrices with one spectrum (@prop:momt-unitary-orbits). The diagonal, times $\pi$, is the moment map of the torus (@prop:momt-diagonal).
- A homogeneous space with an equivariant moment map covers one coadjoint orbit (@thm:momt-homogeneous).
- Translations of a torus have no moment map (@ex:momt-torus-translations). Those of $\mathbb{R}^{2n}$ have one, but none is equivariant (@prop:momt-heisenberg). The error $c$ decides this (@lem:momt-cocycle).
- If $H$ is invariant, $\mu$ is constant along the flow of $H$ (@thm:momt-noether). The kernel of $d\mu_x$ is the symplectic complement of the tangent space of the orbit, and its image is the annihilator of $\mathfrak{g}_x$ (@prop:momt-differential). A torus that acts effectively with a moment map has at most half the dimension of $M$ (@thm:momt-torus-dimension).

## Symbols

| Symbol | Meaning | Section |
|---|---|---|
| $\xi_M$ | the vector field on $M$ of an element $\xi$ of the Lie algebra | @sec:momt-definition |
| $\mu$ | the moment map, from $M$ to $\mathfrak{g}^*$ | @sec:momt-definition |
| $\mu_\xi$ | the function $\langle\mu, \xi\rangle$, a Hamiltonian of $\xi_M$ | @sec:momt-definition |
| $g \cdot \eta$ | the coadjoint action, $\eta \circ \operatorname{Ad}_{g^{-1}}$ | @sec:momt-definition |
| $\mathcal{O}$ | a coadjoint orbit | @sec:momt-coadjoint |
| $\mathcal{O}_\lambda$ | the Hermitian matrices with the eigenvalues $\lambda_1 \ge \dots \ge \lambda_n$ | @sec:momt-unitary-orbits |
| $c(\xi, \zeta)$ | the error $\{\mu_\xi, \mu_\zeta\} - \mu_{[\xi, \zeta]}$ | @sec:momt-obstruction |
| $\mathfrak{g}_x$ | the Lie algebra of the stabilizer of $x$ | @sec:momt-image |
