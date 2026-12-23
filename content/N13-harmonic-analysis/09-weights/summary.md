---
title: Summary
---

- The weight $|x|^a$ gives a bounded maximal function on $L^p$ exactly for $-n < a < n(p-1)$ (@prop:hwt-power).
- The condition $A_p$ bounds $w_Q \, (v_Q)^{p-1}$ over all cubes, with the dual weight $v = w^{1-p'}$ (@def:hwt-ap). The condition $A_1$ is $Mw \le Cw$ almost everywhere (@def:hwt-a1).
- $A_p$ is equivalent to the weak bound of $M$ on $L^p(w)$ for $1 \le p < \infty$ (@thm:hwt-weak), and to the strong bound for $1 < p < \infty$ (@thm:hwt-muckenhoupt).
- Each $A_p$ weight has the reverse Hölder property (@thm:hwt-reverse-holder). So $w$ is in $A_q$ for some $q < p$.
- The algorithm of Rubio de Francia gives majorants in $A_1$ (@lem:hwt-algorithm). Each $A_p$ weight is $w_1 w_2^{1-p}$ with $A_1$ weights $w_1$ and $w_2$ (@thm:hwt-jones).
- The logarithm of an $A_2$ weight is in BMO. For real $b \in \mathrm{BMO}$ and small $c > 0$ the function $e^{cb}$ is an $A_2$ weight (@prop:hwt-log).
- Calderón-Zygmund operators are bounded on $L^p(w)$ for $w \in A_p$ and $1 < p < \infty$ (@thm:hwt-singular). For the Hilbert transform the condition is necessary (@prop:hwt-necessary).
- Bounds on $L^r(W)$ for all $W \in A_r$ and one $r$ give bounds on $L^p(w)$ for all $w \in A_p$ and all $p$ (@thm:hwt-extrapolation), and bounds for sequences (@cor:hwt-vector).
- The norm of $M$ on $L^p(w)$ is at most $C [w]_{A_p}^{1/(p-1)}$ (@thm:hwt-buckley). A sparse operator on $L^2(w)$ has a norm at most $\frac4\eta [w]_{A_2}$ (@thm:hwt-sparse).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $w(E)$ | the integral of the weight $w$ over $E$ | @sec:hwt-opening |
| $L^p(w)$ | the space $L^p$ of the measure $w \, dx$ | @sec:hwt-opening |
| $[w]_{A_p}$ | the $A_p$ characteristic of $w$ | @sec:hwt-condition |
| $v$ | the dual weight $w^{1-p'}$ | @sec:hwt-condition |
| $M_\mu$ | the maximal function of the measure $\mu$ | @sec:hwt-weak |
| $D$, $\theta$ | the constants of @eq:hwt-a-infinity | @sec:hwt-reverse-holder |
| $\mathcal{R} h$ | the sum of the Rubio de Francia algorithm | @sec:hwt-factors |
| $M^\tau$ | the maximal function over the grid $\mathcal{D}^\tau$ | @sec:hwt-sharp |
| $\mathcal{A}_{\mathcal{S}}$ | the sparse operator of the family $\mathcal{S}$ | @sec:hwt-sharp |
