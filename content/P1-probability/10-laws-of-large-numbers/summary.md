---
title: Summary
---

- A sequence $X_n$ converges in probability to $X$ when $\mathbb{P}(|X_n - X| > \varepsilon) \to 0$ for each $\varepsilon > 0$. It converges almost surely when $X_n(\omega) \to X(\omega)$ outside an event with the probability 0, and in distribution when $F_{X_n}(x) \to F_X(x)$ at each point of continuity of $F_X$ (@def:convergence-in-probability, @def:almost-sure-convergence, @def:convergence-in-distribution).
- Almost sure convergence implies convergence in probability, which implies convergence in distribution (@prop:as-implies-probability, @prop:lln-probability-implies-distribution). The typewriter and the flip show that the converse implications fail. If $\sum_n \mathbb{P}(|X_n - X| > \varepsilon) < \infty$ for each $\varepsilon$, the convergence is almost sure (@lem:lln-fast-convergence).
- The weak law: for i.i.d. variables with the mean $\mu$ and the variance $\sigma^2$, $\mathbb{P}(|\overline{X}_n - \mu| \ge \varepsilon) \le \frac{\sigma^2}{n\varepsilon^2}$, so the sample mean converges to $\mu$ in probability (@thm:weak-law).
- Chernoff's bound $\mathbb{P}(X \ge a) \le e^{-ta} \, \mathbb{E}[e^{tX}]$ for $t \ge 0$ gives tails that decrease exponentially in $n$ (@thm:chernoff-bound). For independent variables with values in $[a, b]$, Hoeffding's inequality gives $\mathbb{P}(|\overline{X}_n - \mu| \ge \varepsilon) \le 2e^{-2n\varepsilon^2/(b - a)^2}$ (@thm:hoeffding), and error bars of the half width $(b - a)\sqrt{\ln(2/\delta)/(2n)}$.
- The strong law: for i.i.d. variables with a finite mean, $\overline{X}_n \to \mu$ almost surely (@thm:strong-law). With a finite fourth moment, the proof is Markov's inequality for $(S_n - n\mu)^4$ and the lemma of Borel and Cantelli (@thm:strong-law-fourth-moment). Frequencies converge to probabilities (@cor:lln-frequency).
- Monte Carlo integration estimates $\int_a^b g$ by $(b - a)$ times the mean of $g$ at $n$ uniform points, with an error of order $\frac{1}{\sqrt n}$ in each dimension (@alg:monte-carlo).
- The Bernstein polynomial is a mean: $B_n f(x) = \mathbb{E}[f(\frac{S_n}{n})]$ with $S_n$ binomial. The weak law, uniform in $x$, proves that $B_n f \to f$ uniformly (@prop:bernstein-polynomials).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\xrightarrow{\mathbb{P}}$ | $X_n \xrightarrow{\mathbb{P}} X$: the sequence $X_n$ converges in probability to $X$ | @sec:lln-modes |
| $\xrightarrow{\text{a.s.}}$ | $X_n \xrightarrow{\text{a.s.}} X$: the sequence $X_n$ converges almost surely to $X$ | @sec:lln-modes |
| $\xrightarrow{d}$ | $X_n \xrightarrow{d} X$: the sequence $X_n$ converges in distribution to $X$ | @sec:lln-modes |
| $\overline{X}_n$ | the sample mean $\frac1n (X_1 + \cdots + X_n)$ of the first $n$ variables | @sec:lln-weak-law |
