---
title: Summary
---

- A system with $n$ degrees of freedom is a Liouville integrable system if it has $n$ integrals in involution that are independent outside a set of measure zero (@def:larn-involution, @def:larn-integrable).
- On a regular component of a level set the $n$ Hamiltonian fields of the integrals commute and span the tangent spaces (@prop:larn-commuting).
- If the component is compact, the flows give a transitive action of $\mathbb{R}^n$ with a discrete stabilizer $\Gamma$ (@prop:larn-action, @lem:larn-open-orbit, @lem:larn-stabilizer-discrete).
- Each discrete subgroup of $\mathbb{R}^n$ has a basis (@prop:larn-discrete-subgroups). So the component is a torus, and the motion is $\varphi(t) = \varphi(0) + t\nu$ (@thm:larn-tori, @thm:larn-liouville-arnold).
- If $\nu$ is nonresonant, every orbit is dense, and time averages are averages over the torus (@prop:larn-weyl). If $\nu$ is resonant, no orbit is dense.
- The form $\omega$ vanishes on the tori (@prop:larn-lagrangian). So the actions $I_j = \frac1{2\pi}\oint_{\gamma_j}p\,dq$ are well defined (@prop:larn-action-well-defined). They are coordinates across the tori (@lem:larn-actions-independent).
- Near a compact regular component there are canonical coordinates $(\varphi, I)$ with $H = E(I)$ (@thm:larn-action-angle). They fail at equilibria and separatrices.
- For $n = 1$ the period is $T = 2\pi\,dI/dE$ (@cor:larn-period). The action of the pendulum on its separatrix is $8/\pi$ (@prop:larn-pendulum).
- A central field has the actions $I_\theta = M$ and $I_r$ (@prop:larn-central-frequencies). For $-k/r$ the frequencies agree, and all bounded orbits with $M \ne 0$ are closed (@prop:larn-kepler-degenerate).
- In a nondegenerate system the resonant tori are dense, but they have measure zero (@prop:larn-resonant-dense).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $F$, $f$ | the integrals $(F_1, \dots, F_n)$, and their values | @sec:larn-level-sets |
| $M_f$, $\mathcal{T}$ | a common level set, and a regular component of it | @sec:larn-level-sets |
| $g^\tau$, $\Theta$ | the action of $\tau \in \mathbb{R}^n$, and the orbit map | @sec:larn-action |
| $\Gamma$, $v_j$ | the stabilizer of a point, and a basis of it | @sec:larn-lattices |
| $T^n$, $\varphi$ | the torus $(\mathbb{R}/2\pi\mathbb{Z})^n$, and the angle variables | @sec:larn-lattices |
| $\mathrm{GL}_n(\mathbb{Z})$ | the integer matrices with an integer inverse | @sec:larn-lattices |
| $\nu$, $\nu(I)$ | the frequency vector, and the frequency map | @sec:larn-theorem |
| $\gamma_j$, $I_j$ | a basic closed curve on a torus, and its action | @sec:larn-actions |
| $E(I)$ | the energy as a function of the actions | @sec:larn-angles |
| $\kappa$, $K(\kappa)$ | the modulus, and the complete elliptic integral | @sec:larn-examples |
| $T_r$, $\Delta\theta$ | the radial period, and the growth of the angle in it | @sec:larn-examples |
