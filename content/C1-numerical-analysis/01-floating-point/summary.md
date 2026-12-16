---
title: Summary
---

- A floating point system $F(\beta, p, e_{\min}, e_{\max})$ holds normal and subnormal numbers (@def:flp-system). IEEE double precision has $\beta = 2$ and $p = 53$ (@ex:flp-ieee). The gap $\operatorname{ulp}(x)$ is about $\varepsilon_{\mathrm{mach}} \lvert x \rvert$, and $u = \frac{1}{2} \beta^{1 - p}$ (@def:flp-ulp, @def:flp-unit-roundoff).
- In the normal range $\operatorname{fl}(x) = x(1 + \delta)$ with $\lvert \delta \rvert \le u$ (@thm:flp-rounding), and the standard model asks the same of each operation (@def:flp-standard-model). The difference of two numbers within a factor 2 is exact (@lem:flp-sterbenz).
- Recursive, pairwise and compensated summation have the errors $\gamma_{n - 1}$, $\gamma_{\lceil \log_2 n \rceil}$ and $2u + O(nu^2)$ times $\sum \lvert x_i \rvert$ (@thm:flp-recursive-sum, @prop:flp-pairwise, @thm:flp-kahan).
- Subtraction magnifies earlier relative errors by $(\lvert x \rvert + \lvert y \rvert)/\lvert x - y \rvert$ (@eq:flp-cancel); a rewritten formula often avoids it (@prop:flp-quadratic-stable).
- The relative condition number $\kappa_f(x) = \lvert x f'(x)/f(x) \rvert$ measures the problem (@prop:flp-kappa-derivative), the backward error measures the method (@def:flp-forward-backward), and the forward error is about their product (@thm:flp-forward-backward).
- Horner's method is backward stable with $\gamma_{2n}$ (@thm:flp-horner-backward), and a running error bound comes with the value (@alg:flp-horner-running).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{fl}(x)$ | the floating point number nearest to a real number $x$ | @sec:flp-rounding |
| $u$ | the unit roundoff, $\frac{1}{2} \beta^{1 - p}$; $2^{-53}$ in double precision | @sec:flp-numbers |
| $\operatorname{ulp}(x)$ | the unit in the last place of $x$, the gap next to $x$ | @sec:flp-numbers |
| $\gamma_{n}$ | the constant $nu/(1 - nu)$ that bounds the product of $n$ rounding factors | @sec:flp-rounding |
| $\kappa_{f}(x)$ | the relative condition number of $f$ at $x$ | @sec:flp-conditioning |
