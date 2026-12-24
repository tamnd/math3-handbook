---
title: Summary
---

- $t_M(n)$ is a worst case; register programs have unit and logarithmic cost (@def:pnp-time).
- P does not depend on the model, but unit cost with $\mathrm{mul}$ is not polynomial (@thm:pnp-multitape, @thm:pnp-register-cost, @prop:pnp-unit-cost).
- Bounded halting is in P in unary and not in binary, and Presburger arithmetic needs doubly exponential time (@prop:pnp-bounded-halting-decidable, @thm:pnp-fischer-rabin).
- NP is the class of the polynomially bounded $\Sigma_1$ sets (@prop:pnp-np-sigma-one).
- A run of $T$ steps is a CNF formula with $O(T^2)$ clauses, which proves the theorem of Cook and Levin (@thm:pnp-bounded-tableau).
- Diagonalization relativizes, and oracles exist on both sides of P against NP (@thm:pnp-baker-gill-solovay).

| Symbol | Meaning | Section |
| --- | --- | --- |
| $t_M(n)$ | the most steps of $M$ on an input of length $n$ | @sec:pnp-time |
| $\ell(x)$ | the number of binary digits of $x$ | @sec:pnp-time |
| $\mathrm{TIME}(t)$ | the sets decided in time $O(t(n))$ on one tape | @sec:pnp-invariance |
| $\mathrm{BH}$, $\mathrm{BH}_2$ | bounded halting, the bound in unary and in binary | @sec:pnp-feasible |
| $z_{t, x, \sigma}$ | cell $x$ holds $\sigma$ after $t$ steps | @sec:pnp-cook-levin |
| $\mathrm{P}^A$, $\mathrm{NP}^A$ | $\mathrm{P}$ and $\mathrm{NP}$ with the oracle $A$ | @sec:pnp-relativize |
