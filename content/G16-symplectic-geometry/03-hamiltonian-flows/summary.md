---
title: Summary
---

- A field $X$ is symplectic if $i_X\omega$ is closed and Hamiltonian if it is exact (@def:hflw-symplectic-field). The quotient of the two spaces is $H^1(M)$ (@prop:hflw-exact-sequence), and $[X, Y]$ is Hamiltonian with the function $\omega(Y, X)$ (@prop:hflw-commutator).
- Products, inverses and conjugates of Hamiltonian flows are Hamiltonian flows, with the functions in @prop:hflw-group-rules. So $\operatorname{Ham}(M)$ is a normal subgroup of $\operatorname{Symp}(M)$ (@thm:hflw-ham-group).
- The flux of an isotopy is a class in $H^1(M)$. Its value on a loop is the area that the loop sweeps (@prop:hflw-flux-area). A translation of $T^{2n}$ that is not the identity is not Hamiltonian (@thm:hflw-torus-translation).
- The bracket $\{f, g\} = \omega(X_f, X_g) = X_gf$ satisfies Jacobi's identity and $[X_f, X_g] = -X_{\{f, g\}}$ (@prop:hflw-bracket-rules). It is $0$ exactly if $f$ is constant along the flow of $g$ (@prop:hflw-commuting). On a closed manifold its integral is $0$ (@prop:hflw-bracket-integral).
- The orbits on a regular level are the characteristics of the level, and the function gives only the speed (@prop:hflw-characteristics). A compact level has an invariant volume (@prop:hflw-level-volume), but it need not have a closed orbit (@ex:hflw-linear-flow).
- A Poisson manifold has a bracket and needs no form (@def:hflw-poisson-manifold). The dual of a Lie algebra has the Lie-Poisson bracket (@thm:hflw-lie-poisson), and Euler's equations are Hamiltonian for it (@ex:hflw-rigid-body).
- A symplectic isotopy near a compact set extends to a Hamiltonian flow with compact support if $i_{X_t}\omega$ is exact (@thm:hflw-extension). So two symplectic embeddings of a closed ball in $\mathbb{R}^{2n}$ differ by such a flow (@cor:hflw-ball-isotopy).

## Symbols

| Symbol | Meaning | Section |
|---|---|---|
| $\mathfrak{X}(M, \omega)$ | the space of the symplectic fields | @sec:hflw-fields |
| $\varphi_H$ | the map $\varphi_H^1$ at the time $1$ of a Hamiltonian flow | @sec:hflw-time |
| $\operatorname{Ham}(M)$ | the group of the Hamiltonian diffeomorphisms | @sec:hflw-time |
| $\operatorname{Flux}(\varphi_t)$ | the flux of an isotopy through symplectomorphisms, in $H^1(M)$ | @sec:hflw-flux |
| $\Gamma$ | the group of the fluxes of closed paths of symplectomorphisms | @sec:hflw-flux |
| $\operatorname{Symp}_0(M)$ | the group of the last maps of isotopies through symplectomorphisms | @sec:hflw-flux |
| $\{f, g\}$ | the bracket of two functions on a symplectic manifold or on a Poisson manifold | @sec:hflw-bracket |
| $\sigma_S$ | the invariant volume form of a regular level $S$ of a function | @sec:hflw-levels |
