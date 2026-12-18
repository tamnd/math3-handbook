---
title: Summary
---

- The integral of a simple function $\varphi = \sum a_i \mathbf{1}_{A_i} \ge 0$ is $\sum a_i \mu(A_i)$, with $0 \cdot \infty = 0$ (@def:lint-simple-integral). It does not depend on the form, and it is linear and monotone (@prop:lint-well-defined, @alg:lint-simple).
- The integral of a measurable $f \ge 0$ is the supremum of $\int \varphi \, d\mu$ over simple $0 \le \varphi \le f$ (@def:lint-nonnegative). Simple functions that increase to $f$ have integrals that increase to $\int f \, d\mu$ (@thm:lint-simple-increasing), and so the integral is additive (@thm:lint-additive).
- For $\mu = \sum w_k \delta_{x_k}$ the integral is the sum $\sum w_k f(x_k)$, so series are integrals for the counting measure (@prop:lint-counting).
- A measurable $f$ is integrable when $\int |f| \, d\mu < \infty$ (@def:lint-integrable), and then $\int f = \int f^+ - \int f^-$ (@def:lint-integral). The integral is linear and monotone (@thm:lint-linear). Markov's inequality bounds $\mu\{|f| \ge t\}$ (@prop:lint-markov), integrable functions are finite almost everywhere (@prop:lint-finite-ae), and a change on a null set does not change the integral (@prop:lint-zero-ae).
- Riemann integrable functions are Lebesgue integrable with the same integral (@thm:lint-riemann), and the integral of N3 is the same too. An improper integral is a Lebesgue integral exactly when it converges absolutely (@thm:lint-improper), so $\sin x / x$ is not integrable on $(0, \infty)$ (@prop:lint-sinc). Lebesgue sums cut the range (@alg:lint-level-sum).
- The integral over a set is $\int_A f = \int f \mathbf{1}_A$ (@def:lint-set-integral). Integrals move along maps by $\int g \, d(T_*\mu) = \int g \circ T \, d\mu$, and Lebesgue measure gives the rules for shifts and dilations (@prop:lint-translation). An integrable function has a small integral over each set of small measure (@thm:lint-absolute-continuity).
- The expectation of P1 is the integral $\int X \, d\mathbb{P}$, and the step that P1 left to this volume is @thm:lint-simple-increasing (@sec:lint-link-p1).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\int f \, d\mu$ | the integral of $f$ with respect to $\mu$ | @sec:lint-nonnegative |
| $\int_A f \, d\mu$ | the integral of $f$ over a measurable set $A$ | @sec:lint-functional |
| $f^{+}$ | the positive part $\max(f, 0)$ | @sec:lint-integrable |
| $f^{-}$ | the negative part $\max(-f, 0)$ | @sec:lint-integrable |
