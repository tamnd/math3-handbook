---
title: Summary
---

- $t_M(n)$ is the most steps on an input of length $n$. Register programs are charged by unit or by logarithmic cost (@def:pnp-time, @alg:pnp-steps).
- $k$ tapes cost a square, and logarithmic cost is polynomially related to time, so P does not depend on the model. Unit cost with $\mathrm{mul}$ is not polynomial (@thm:pnp-multitape, @thm:pnp-register-cost, @prop:pnp-unit-cost).
- Bounded halting is in P in unary, and decidable but not in P in binary. Presburger arithmetic needs doubly exponential time (@prop:pnp-bounded-halting-decidable, @thm:pnp-fischer-rabin).
- NP is the class of the polynomially bounded $\Sigma_1$ sets (@prop:pnp-np-sigma-one).
- A run of $T$ steps is a CNF formula with $O(T^2)$ clauses, which proves the theorem of Cook and Levin (@thm:pnp-bounded-tableau, @prop:pnp-tableau-size, @alg:pnp-tableau).
- Diagonalization relativizes, and oracles exist on both sides of P against NP (@thm:pnp-baker-gill-solovay).

| Symbol | Meaning | Section |
| --- | --- | --- |
| $t_M(n)$ | the most steps of $M$ on an input of length $n$ | @sec:pnp-time |
| $\ell(x)$ | the number of binary digits of $x$ | @sec:pnp-time |
| $\mathrm{TIME}(t)$ | the sets decided in time $O(t(n))$ on one tape | @sec:pnp-invariance |
| $\mathrm{BH}$, $\mathrm{BH}_2$ | bounded halting, the bound in unary and in binary | @sec:pnp-feasible |
| $z_{t, x, \sigma}$ | cell $x$ holds $\sigma$ after $t$ steps | @sec:pnp-cook-levin |
| $\mathrm{P}^A$, $\mathrm{NP}^A$ | P and NP with the oracle $A$ | @sec:pnp-relativize |
