---
title: Summary
---

- *Adams methods.* Integrate an interpolant of past values of $f$ over the last step. The explicit Adams-Bashforth method with $k$ steps has order $k$, and the implicit Adams-Moulton method with the same past values has order $k + 1$ and a smaller error constant (@prop:lmm-adams-coefficients). A predictor and corrector pair costs two evaluations per step and estimates its error by Milne's device @eq:lmm-milne.
- *General form.* A linear $k$-step method is given by its characteristic polynomials $\rho$ and $\sigma$ (@def:lmm-method, @def:lmm-characteristic). It has order $p$ when the constants $C_0, \dots, C_p$ vanish (@thm:lmm-order-conditions), and its error constant is $C_{p + 1}/\sigma(1)$ (@def:lmm-error-constant). The backward differentiation formulas interpolate $y$ in place of $f$ and have order $k$.
- *Consistency.* The method is consistent when $\rho(1) = 0$ and $\rho'(1) = \sigma(1)$, which is order at least 1 (@prop:lmm-consistency). Then the local error is $o(h)$.
- *Zero-stability.* The method on $y' = 0$ is a linear difference equation, whose solutions are built from $n^{l} \zeta^{n}$ for the roots $\zeta$ of $\rho$ (@thm:lmm-difference-equation). The root condition asks that all roots lie in the closed unit disc and that those on the circle are simple (@def:lmm-root-condition). It holds if and only if the powers of the companion matrix are bounded (@lem:lmm-companion-norm).
- *Dahlquist's equivalence theorem.* A method converges if and only if it is consistent and zero-stable (@thm:lmm-equivalence). A zero-stable method of order $p$ with start errors $O(h^{p})$ has the global error $O(h^{p})$ (@thm:lmm-order-convergence).
- *First barrier.* A zero-stable $k$-step method has order at most $k + 2$ for even $k$, $k + 1$ for odd $k$, and $k$ if it is explicit (@thm:lmm-first-barrier). Methods on the barrier, such as Milne-Simpson, are weakly unstable. BDF$k$ is zero-stable only for $k \le 6$ (@prop:lmm-bdf-zero-stable).
- *Practice.* Multistep methods need start values, and a change of the step or the order needs care. They pay off when evaluations of $f$ are costly and the problem is smooth. On the Kepler problem with a small eccentricity a PECE pair of order 6 beats an adaptive Runge-Kutta pair, and with a larger one the adaptive pair wins.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\rho(\zeta)$ | the first characteristic polynomial of a linear multistep method | @sec:lmm-general |
| $\sigma(\zeta)$ | the second characteristic polynomial of a linear multistep method | @sec:lmm-general |
| $C_q$ | the $q$-th constant of a linear multistep method, the coefficient of $h^q y^{(q)}(t)$ in its local error | @sec:lmm-general |
| $\tau_{n + k}$ | the local truncation error of a linear multistep method at step $n$ | @sec:lmm-general |
