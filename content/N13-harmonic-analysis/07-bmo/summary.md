---
title: Summary
---

- The mean oscillation of $\log x$ over $(0, r)$ is $\frac2e$ for every $r$. A function has bounded mean oscillation if there is one bound for all cubes (@def:hbm-bmo). Constants have the seminorm $0$.
- In place of the mean any constant will do, up to a factor $2$ (@prop:hbm-equivalent). The mean over $2^j Q$ differs from the mean over $Q$ by at most $2^n j \lVert f \rVert_{\mathrm{BMO}}$.
- The part of a cube where $|f - f_Q| > \alpha$ decays exponentially in $\alpha$ (@thm:hbm-john-nirenberg). So all exponents $p < \infty$ give equivalent seminorms (@cor:hbm-lp-norms).
- A Calderón-Zygmund operator maps $L^\infty$ to BMO, when we define $Tf$ up to a constant (@thm:hbm-singular).
- If $f$ is in some $L^{p_0}$ with $p_0 \le p$, then $\lVert f \rVert_p \le C \lVert f^\# \rVert_p$ (@thm:hbm-fefferman-stein). So bounds on $L^2$ and from $L^\infty$ to BMO give bounds on $L^p$ for $2 < p < \infty$ (@thm:hbm-interpolation).
- A measure on the half-space satisfies $\int |u|^p \, d\mu \le C \lVert f \rVert_p^p$ for all Poisson extensions exactly when it is a Carleson measure (@thm:hbm-carleson). For $b \in \mathrm{BMO}$ the measure $|\nabla u|^2 \, t \, dx \, dt$ is one (@thm:hbm-bmo-carleson).
- The paraproduct $\Pi_b$ is bounded on $L^2$ for $b \in \mathrm{BMO}$ (@thm:hbm-paraproduct). The product $bf$ is the sum of $\Pi_b f$, $\Pi_f b$ and a diagonal part (@prop:hbm-product).
- The commutator $[b, T]$ is bounded on $L^p$ for $b \in \mathrm{BMO}$ (@thm:hbm-commutator), and for $T = H$ only then (@prop:hbm-commutator-converse). For $b \in \mathrm{VMO}$ it is compact (@cor:hbm-compact).
- @alg:hbm-seminorm computes the dyadic seminorm of a table, and @alg:hbm-paraproduct the three parts of a product.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathrm{BMO}$ | the space of the functions of bounded mean oscillation | @sec:hbm-space |
| $\lVert f \rVert_{\mathrm{BMO}}$ | the largest mean oscillation of $f$ over cubes | @sec:hbm-space |
| $\lVert f \rVert_{\mathrm{BMO}_d}$ | the same over dyadic cubes | @sec:hbm-space |
| $\mathcal{D}(Q)$ | the family of the dyadic cubes of a cube $Q$ | @sec:hbm-john-nirenberg |
| $Q^*$ | the cube $2 \sqrt n \, Q$ | @sec:hbm-singular |
| $f^\#$ | the sharp maximal function | @sec:hbm-sharp |
| $\mathcal{T}(B)$ | the tent over $B$ | @sec:hbm-carleson |
| $NF$ | the nontangential maximal function of $F$ | @sec:hbm-carleson |
| $\Pi_b f$ | the paraproduct | @sec:hbm-paraproduct |
| $R(b, f)$ | the diagonal part of a product | @sec:hbm-paraproduct |
| $[b, T]$ | the commutator of a function and an operator | @sec:hbm-commutator |
| $\mathrm{VMO}$ | the closure of $C_c^\infty$ in BMO | @sec:hbm-commutator |
