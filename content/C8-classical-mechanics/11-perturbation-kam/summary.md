---
title: Summary
---

- Near an integrable system the angles are fast and the actions are slow: $\varphi' = \nu(I) + O(\varepsilon)$ and $I' = O(\varepsilon)$ (@eq:kam-equations). Power series in $\varepsilon$ with fixed frequencies have secular terms that grow with $t$.
- Averaging replaces a fast oscillation by its mean. For one fast angle the error is at most $C\varepsilon$ up to the time $T/\varepsilon$ (@thm:kam-averaging). With several angles this is only a principle, and it fails at resonances (@def:kam-averaging-principle, @ex:kam-averaging-fails).
- A pendulum with a fast vibrating pivot moves in the averaged potential $V$. The upright position is a minimum of $V$ exactly when $d^2\Omega^2 > 2g\ell$ (@prop:kam-kapitza).
- If a parameter changes slowly, the action is an adiabatic invariant (@def:kam-adiabatic-invariant, @prop:kam-adiabatic). The energy is not.
- To remove $\varepsilon H_1$ one solves the homological equation, with the small divisors $\langle z, \nu\rangle$ (@prop:kam-homological).
- Small divisors always exist (@prop:kam-dirichlet), but for almost all $\nu$ the Diophantine condition controls them (@def:kam-diophantine, @prop:kam-diophantine-measure).
- A Lindstedt series corrects the frequency in each order (@def:kam-lindstedt-series, @alg:kam-lindstedt). The Duffing oscillator has $\nu \approx 1 + \frac38\varepsilon A^2$ (@prop:kam-lindstedt-duffing).
- If $H_0$ is nondegenerate, then for small $\varepsilon$ the tori with Diophantine frequencies survive, and the rest has small measure (@def:kam-nondegenerate, @thm:kam-kam). The degenerate Kepler problem needs more.
- The kicked rotor is a map that preserves area (@def:kam-kicked-rotor, @prop:kam-section-area). Its invariant circles are walls, and they exist for small $K$ (@thm:kam-twist).
- Near a resonance the system is a pendulum with the width $4\sqrt{\varepsilon\lvert c/a\rvert}$ (@prop:kam-resonance-pendulum). When these layers overlap, large-scale chaos is likely.
- For $n = 2$ the tori divide the energy surface. For $n \ge 3$ they do not, and Arnold diffusion is possible.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $H_0$, $H_1$ | the integrable part of a Hamiltonian function, and the perturbation | @sec:kam-opening |
| $\varepsilon$ | the small parameter | @sec:kam-opening |
| $\bar f$, $\bar g$ | the mean of a function over the time, and over the torus | @sec:kam-averaging |
| $V$ | the averaged potential of the shaken pendulum | @sec:kam-averaging |
| $S$, $h_z$ | the solution of the homological equation, and a Fourier coefficient | @sec:kam-small-divisors |
| $\lvert z\rvert$ | the greatest $\lvert z_j\rvert$ of an integer vector | @sec:kam-small-divisors |
| $\gamma$, $\tau$ | the constants of the Diophantine condition | @sec:kam-small-divisors |
| $\nu_*$, $I_*$ | the frequency vector of a torus, and its action | @sec:kam-theorem |
| $K$ | the kick strength of the rotor | @sec:kam-standard-map |
| $\psi$, $J$ | the slow angle at a resonance, and its momentum | @sec:kam-resonances |
