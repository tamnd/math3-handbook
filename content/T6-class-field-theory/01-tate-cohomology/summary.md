---
title: Summary
---

- The norm $N_G$ gives a map $M_G \to M^G$ with the cokernel $\widehat{H}^0(G, M)$ and the kernel $\widehat{H}^{-1}(G, M)$ (@def:tcoh-tate-low). They join homology and cohomology (@prop:tcoh-norm-sequence).
- A complete resolution joins a free resolution $P$ and its dual at $\mathbb{Z}$ (@prop:tcoh-standard). It gives $\widehat{H}^q(G, M)$ for all $q$ (@def:tcoh-tate): $H^q$ for $q \geq 1$, $H_{-q-1}$ for $q \leq -2$ (@prop:tcoh-agree), with one long exact sequence (@thm:tcoh-long-exact).
- Induced modules have no Tate groups (@prop:tcoh-induced-trivial). So $I_G$ and $J_G$ shift the degree (@prop:tcoh-shift), and $\lvert G \rvert$ kills each Tate group (@cor:tcoh-killed). The additive group of a Galois extension is induced (@thm:tcoh-normal-basis).
- $\operatorname{cor} \circ \operatorname{res} = [G : H]$ in all degrees (@prop:tcoh-cor-res). Restriction in degree $-2$ is the transfer (@thm:tcoh-transfer).
- The Tate groups of a cyclic group have period $2$ (@thm:tcoh-periodic). The Herbrand quotient is multiplicative, is $1$ for finite modules, and depends only on $M_{\mathbb{R}}$ for a lattice (@thm:tcoh-herbrand-lattice).
- If $H^1$ and $H^2$ vanish for all subgroups, then all Tate groups vanish for all subgroups (@thm:tcoh-vanishing).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $N_G$ | the norm element $\sum_{g \in G} g$ of $\mathbb{Z}[G]$, and the map it induces | @sec:tcoh-opening |
| $\widehat{H}^q(G, M)$ | the Tate cohomology group of degree $q \in \mathbb{Z}$ | @sec:tcoh-degrees-zero |
| $J_G$ | the module $\mathbb{Z}[G]/\mathbb{Z}N_G$ | @sec:tcoh-induced |
| $N_{G/H}$ | the relative norm $\sum_{gH \in G/H} g$ on $M^H$ | @sec:tcoh-res-cor |
| $\operatorname{Ver}$ | the transfer $G^{\mathrm{ab}} \to H^{\mathrm{ab}}$ | @sec:tcoh-res-cor |
| $h(M)$ | the Herbrand quotient of a module over a cyclic group | @sec:tcoh-herbrand |
