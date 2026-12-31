---
title: Summary
---

- An error in the start of a broom grows like $e^{\lambda t}$, so no plan made in advance holds it, and a law that uses the angle and its rate does (@sec:fbck-opening).
- A control system with measurable bounded controls has exactly one maximal solution from each start, and its life ends early only by an escape (@thm:fbck-caratheodory). Linear equations with integrable data have one solution on the whole interval (@prop:fbck-linear).
- The endpoint depends continuously on the start and on the control in $L^1$ (@prop:fbck-continuity). The endpoint map is $C^1$, and its derivative comes from the linearized equation along the solution (@thm:fbck-variational).
- A linearization gives $x' = A x + B u$, and controls that are constant on steps give $x_{k+1} = A_d x_k + B_d u_k$ (@prop:fbck-sampling).
- Proportional feedback leaves an error under a constant disturbance, and integral control removes it exactly when $b \kappa > a$ and $b \kappa_I > 0$ (@prop:fbck-integral).
- The roots of a polynomial move continuously, with roots at infinity for a lost degree (@lem:fbck-roots). One step of Routh lowers the degree and keeps the property of Hurwitz (@thm:fbck-routh), and the leading principal minors of $H(p)$ decide it (@cor:fbck-hurwitz-minors).
- With $|u| \le 1$, the system $x' = a x + u$ with $a > 0$ can hold exactly the starts $|x^0| \le 1 / a$ (@prop:fbck-bounded). With a delay $\tau$, a gain for which each exponential solution decays exists exactly when $a \tau < 1$ (@prop:fbck-delay).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $J_{\max}$ | the interval of the maximal solution | @sec:fbck-systems |
| $\Phi(t, s)$ | the principal matrix of $Y' = A(t) Y$, with $\Phi(s, s) = I$ | @sec:fbck-systems |
| $E_T$ | the endpoint map, the start and the control to $x(T)$ | @sec:fbck-endpoint |
| $A_d$ | the matrix $e^{A h}$ of a sampled system | @sec:fbck-linear |
| $B_d$ | the matrix $\int_0^h e^{A s} \, ds \, B$ of a sampled system | @sec:fbck-linear |
| $\kappa_I$ | the gain of the integral term of a law | @sec:fbck-feedback |
| $H(p)$ | the matrix of coefficients of a polynomial $p$ | @sec:fbck-routh |
| $\Delta_k(p)$ | the leading principal minor of order $k$ of $H(p)$ | @sec:fbck-routh |
