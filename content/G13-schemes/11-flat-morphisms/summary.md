---
title: Summary
---

- A morphism is flat if all its local rings are flat over the local rings of the base. Flat morphisms are stable under composition and base change (@prop:flm-permanence).
- Over a regular curve a locally Noetherian scheme is flat exactly when all associated primes of its affine open sets lie over the generic point. So no component and no embedded point lies in one fibre (@prop:flm-curve).
- For a flat morphism $\dim\mathcal{O}_{X,x} = \dim\mathcal{O}_{S,s} + \dim\mathcal{O}_{X_s,x}$ (@thm:flm-dimension). For irreducible schemes over a field all nonempty fibres have the dimension $\dim X - \dim S$ (@cor:flm-equal-dimension).
- A morphism of finite type to an integral Noetherian scheme is flat over a nonempty open set (@cor:flm-generic-flat).
- A flat morphism that is locally of finite type over a locally Noetherian scheme is open (@thm:flm-open).
- Smooth means flat with smooth fibres (@thm:flm-smooth).
- Over a curve a flat family over $C \setminus \{o\}$ has exactly one flat extension, its closure. The fibre over $o$ is the flat limit (@thm:flm-limit). It can have embedded points, as for the twisted cubics (@ex:flm-cubic).
- The Hilbert polynomial is constant in a flat projective family over a connected base (@thm:flm-hilbert), and we proved this for limits (@prop:flm-limit-hilbert).
- If $A \to B$ is faithfully flat, then the Amitsur complex is exact, and a module over $A$ is a module over $B$ with a descent datum (@thm:flm-descent).
- For a finite Galois extension a descent datum is a semilinear action, and the fixed vectors give the space over $K$ (@thm:flm-galois). The projective line over $\mathbb{R}$ has one other form, a conic without real points (@ex:flm-conic).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $Z^\ast$ | the part of a family over $C \setminus \{o\}$ | @sec:flm-limits |
| $Z_o$ | the flat limit at $o$ | @sec:flm-limits |
| $(I : \pi^\infty)$ | the saturation of $I$ in the parameter $\pi$ | @sec:flm-limits |
| $P_Z$ | the Hilbert polynomial of $Z \subseteq \mathbb{P}^n_K$ | @sec:flm-hilbert |
| $B^{\otimes n}$ | the tensor product $B \otimes_A \dots \otimes_A B$ with $n$ factors | @sec:flm-descent |
| $e_i$ | the map that inserts a $1$ after $i$ factors of $B$ | @sec:flm-descent |
| $\varphi_{12}$, $\varphi_{23}$, $\varphi_{13}$ | the three pullbacks of $\varphi$ to $B^{\otimes 3}$ | @sec:flm-descent |
| $V^G$ | the vectors fixed by $G$ | @sec:flm-galois |
| $\rho_s$ | the action of $s \in G$ on $Y_L$ | @sec:flm-galois |
