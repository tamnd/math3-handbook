---
title: Summary
---

- The integral of $\frac{y^s}{s}$ over a vertical segment is near $0$ for $y < 1$ and near $1$ for $y > 1$ (@lem:anxf-perron-kernel). So Perron's formula finds a sum of coefficients from the Dirichlet series, with an error (@thm:anxf-perron). For a weight of class $C^2$ the integral converges absolutely (@prop:anxf-mellin-inversion).
- $N(T)$ is $\frac{T}{2\pi} \log \frac{T}{2\pi e} + \frac78 + S(T) + O(\frac1T)$ (@thm:anxf-riemann-von-mangoldt), and $S(T) = O(\log T)$ (@prop:anxf-s-bound). For $L(s, \chi)$ see @thm:anxf-count-l.
- An interval of length $1$ contains $O(\log T)$ heights (@lem:anxf-unit-interval). Also $\frac{\zeta'}{\zeta}$ is the sum over the near zeros plus $O(\log T)$ (@prop:anxf-local-sum), and at good heights it is $O(\log^2 T)$ (@lem:anxf-good-heights).
- $\psi_0(x)$ is $x$ minus the sum of $\frac{x^\rho}{\rho}$ minus small terms (@thm:anxf-explicit). With a smooth weight the sum converges absolutely (@thm:anxf-smooth).
- A region without zeros gives an error term (@prop:anxf-region-to-error). The classical region gives $O(x e^{-c \sqrt{\log x}})$ for $\psi$, $\pi$ and $M$ (@thm:anxf-prime-number-error).
- For a character $\chi \neq \chi_0$ there is no term $x$, and the constants do not depend on $q$ (@thm:anxf-explicit-l).
- The Riemann hypothesis is equivalent to $\psi(x) = x + O(\sqrt x \log^2 x)$ (@thm:anxf-rh-error). The difference is never $o(\sqrt x)$ (@thm:anxf-oscillation). The generalized hypothesis gives an error for all progressions with $q \le x$ (@cor:anxf-grh-progressions).
- The change of the argument counts the zeros with a proof (@alg:anxf-zero-count), and a list of zeros gives $\psi(x)$ (@alg:anxf-psi-from-zeros).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\rho = \beta_\rho + i\gamma_\rho$ | a nontrivial zero | @sec:anxf-opening |
| $A_0(x)$, $\psi_0(x)$ | the sum with half of the term at $x$ | @sec:anxf-perron |
| $\langle x \rangle$ | the distance to the nearest other prime power | @sec:anxf-perron |
| $W(s)$ | the Mellin transform of the weight $w$ | @sec:anxf-perron |
| $N(T)$, $N(T, \chi)$ | the number of zeros up to the height $T$; for a character on both sides | @sec:anxf-counting |
| $S(T)$ | the argument function | @sec:anxf-counting |
| $M(x)$ | the sum of the Möbius function | @sec:anxf-error |
