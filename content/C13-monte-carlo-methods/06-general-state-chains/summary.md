---
title: Summary
---

- A chain on a general space is given by a Markov kernel $P$. A law $\pi$ with $\pi P = \pi$ is invariant, and a reversible law is invariant (@prop:gssc-reversible-invariant). The AR(1) chain has the invariant law $\mathcal{N}(0, 1)$ (@prop:gssc-ar1-invariant), but it never returns to a point.
- A small set $C$ carries a minorization $P^m(x, \cdot) \ge \varepsilon \nu$ for $x \in C$ (@def:gssc-small-set). Compact sets are small for AR(1) (@prop:gssc-ar1-small), and small sets exist for every φ-irreducible chain on a countably generated space (@thm:gssc-small-sets-exist).
- Nummelin's splitting adds a coin at each visit to $C$. The split chain has the atom $\alpha = C \times \{1\}$, its first coordinate is the original chain, and after each visit to $\alpha$ it starts again from $\check{\nu}$ (@thm:gssc-nummelin-split).
- The regeneration times cut the path into i.i.d. cycles after the first (@prop:gssc-cycles-iid).
- Under (H1) to (H3), the mean visits in one cycle give the unique invariant probability, and the chain is Harris recurrent (@thm:gssc-invariant-from-cycles). The mean cycle length is $1/(\varepsilon \pi(C))$.
- The ergodic theorem for Harris chains: path averages converge to $\pi(f)$ for every $f \in L^1(\pi)$ and every start (@thm:gssc-ergodic-theorem). A drift function gives (H2) and (H3) (@lem:gssc-return-time, @prop:gssc-ar1-drift).
- Doeblin's condition, a minorization on the whole space, gives $d_{TV}(\mu P^n, \pi) \le (1 - \varepsilon)^{\lfloor n/m \rfloor}$ by coupling (@thm:gssc-doeblin). AR(1) does not satisfy it.
- The laws themselves converge for aperiodic Harris chains (@thm:gssc-orey, without proof). A periodic chain has convergent averages but laws that do not converge.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\tau_A^+$ | the return time $\inf\{n \ge 1 : X_n \in A\}$ of a set $A$ | @sec:gssc-kernels |
| $R$ | the residual kernel $(P(x, \cdot) - \varepsilon \nu)/(1 - \varepsilon)$ on a small set | @sec:gssc-splitting |
| $\check{P}$ | the split kernel on $E \times \{0, 1\}$ | @sec:gssc-splitting |
| $\check{X}_n$ | the split chain $(X_n, Y_n)$ | @sec:gssc-splitting |
| $\alpha$ | the atom $C \times \{1\}$ of the split chain | @sec:gssc-splitting |
| $L_k$ | the length of the $k$-th cycle | @sec:gssc-regeneration |
| $d_{TV}(\mu, \mu')$ | the total variation distance $\sup_B \lvert \mu(B) - \mu'(B) \rvert$ | @sec:gssc-doeblin |
