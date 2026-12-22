---
title: Summary
---

- Laws on $C[0, 1]$ are tight if and only if the start values are tight and the laws have a uniformly small modulus (@thm:dnsk-tightness). Tightness and convergent finite-dimensional laws together give weak convergence (@prop:dnsk-fdd-tight). The second condition is not enough without the first (@ex:dnsk-tent).
- For i.i.d. steps with the mean $0$ and a variance in $(0, \infty)$, the rescaled walk converges in law to Brownian motion on $C[0, 1]$ (@thm:dnsk-donsker). The proof needs a bound for the maximum of a block that is $o(L^{-2})$ (@lem:dnsk-maximal).
- If $h$ is Borel and continuous at $B$ almost surely, then $h(\widetilde{W}_n) \Rightarrow h(B)$ (@cor:dnsk-functionals).
- The scaled maximum of the walk tends in law to $\lvert B_1 \rvert$ (@prop:dnsk-maximum). The part of the time above $0$ and the time of the last change of sign tend in law to the arcsine law (@prop:dnsk-arcsine).
- Each law with the mean $0$ and the variance $\sigma^2 \in (0, \infty)$ is the law of $B_\tau$ for the exit time $\tau$ from a random interval, with $\mathbb{E}[\tau] = \sigma^2$ (@thm:dnsk-skorokhod-embedding).
- The embedded walk is close to its Brownian path. This proves Donsker's theorem again (@prop:dnsk-donsker-embedding).
- For the same steps, almost surely $\limsup S_n / (\sigma \sqrt{2n \log \log n}) = 1$ and $\liminf = -1$ (@thm:dnsk-hartman-wintner).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\xi_k$, $S_k$ | the steps, and the walk | @sec:dnsk-opening |
| $\widetilde{W}_n$ | the rescaled walk, a random element of $C[0, 1]$ | @sec:dnsk-opening |
| $E$ | an exponential variable with the mean $1$ | @sec:dnsk-opening |
| $h$ | a real functional on $C[0, 1]$ | @sec:dnsk-space |
| $A(x)$, $g(x)$ | the time above $0$ and the last zero of a path $x$ | @sec:dnsk-space |
| $\omega_x(\delta)$ | the modulus of continuity of the path $x$ | @sec:dnsk-tightness |
| $u_{2k}$ | the probability that the simple walk is at $0$ at the time $2k$ | @sec:dnsk-uses |
| $N_n$, $L_n$ | the number of positive values among $S_1, \ldots, S_n$, and the last step that touches or crosses $0$ | @sec:dnsk-uses |
| $(U, V)$, $\tau$ | the random levels, and the exit time from $(U, V)$ | @sec:dnsk-skorokhod |
| $B^{(n)}$ | the Brownian motion $B_{nt} / \sqrt n$ | @sec:dnsk-skorokhod |
| $\psi(t)$ | $\sqrt{2 t \log \log t}$ | @sec:dnsk-lil |

The variance of a step is $\sigma^2$. The set $D_h$ of the paths at which $h$ is not continuous is defined in @sec:dnsk-space.
