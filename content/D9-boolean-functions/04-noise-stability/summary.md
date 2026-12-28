---
title: Summary
---

- In a $\rho$-correlated pair $(x, y)$ the coordinate pairs are independent, both points are uniform and $\mathbb{E}[x_i y_i] = \rho$. A copy with the flip rate $\delta$ has $\rho = 1 - 2\delta$ (@def:nstb-correlated).
- The noise operator multiplies the level $k$ by $\rho^k$: $T_\rho f = \sum_S \rho^{|S|} \hat{f}(S) \chi_S$, and $T_\rho T_\sigma = T_{\rho\sigma}$ (@prop:nstb-noise-operator).
- $\operatorname{Stab}_\rho[f] = \sum_k \rho^k W^k[f]$, and for Boolean $f$, $\operatorname{NS}_\delta[f] = \frac{1}{2} - \frac{1}{2} \operatorname{Stab}_{1 - 2\delta}[f]$. A fair Boolean $f$ has $\operatorname{Stab}_\rho[f] \le \rho$ for $\rho > 0$, with equality for $\rho < 1$ only at $\pm x_i$ (@prop:nstb-stability).
- Sheppard: $\Pr[X \le 0, Y \le 0] = \frac{1}{4} + \frac{1}{2\pi} \arcsin \rho$ for a normal pair (@lem:nstb-sheppard). So $\operatorname{Stab}_\rho[\mathrm{Maj}_n] \to \frac{2}{\pi} \arcsin \rho$, and each weight $W^k[\mathrm{Maj}_n]$ tends to the coefficient of $\rho^k$ in this series (@thm:nstb-majority).
- With three candidates and impartial culture, any two of the vote vectors $x, y, z$ form a $(-\frac{1}{3})$-correlated pair, and $\Pr[\text{rational}] = \frac{3}{4} - \frac{3}{4} \operatorname{Stab}_{-1/3}[f]$ (@thm:nstb-kalai). For the majority this tends to $0.91226$ (@cor:nstb-guilbaud).
- If the rules respect unanimous votes and never give a circle, they are one dictator $x_i$, for three candidates (@thm:nstb-arrow) and for $m \ge 3$ candidates (@cor:nstb-arrow-many).
- A rule that gives a circle with probability $\varepsilon$ has $W^1[f] \ge 1 - \frac{9}{2} \varepsilon$, and it agrees with the sign of its level-1 part except on a set of probability at most $\frac{9}{2} \varepsilon$ (@prop:nstb-robust).
- Every linear threshold function has $\operatorname{NS}_\delta[f] \le \sqrt{3\delta/2}$, for every number of bits (@thm:nstb-peres).
- A sequence is noise sensitive if and only if its weight leaves each bounded set of levels $1, \dots, k$ (@prop:nstb-sensitive). It is noise stable if and only if its weight stays on a bounded set of levels, uniformly. Majorities are noise stable; parities, tribes and the recursive majority are noise sensitive.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $T_\rho$ | the noise operator with the correlation $\rho$ | @sec:nstb-operator |
| $\operatorname{Stab}_\rho[f]$ | the noise stability of $f$ at the correlation $\rho$ | @sec:nstb-operator |
| $\operatorname{NS}_\delta[f]$ | the noise sensitivity of a Boolean $f$ at the flip rate $\delta$ | @sec:nstb-operator |
| $\mathrm{NAE}(a, b, c)$ | the indicator that three signs are not all equal | @sec:nstb-condorcet |
| $W^{[1, k]}[f]$ | the Fourier weight of $f$ at the levels $1$ to $k$ | @sec:nstb-sequences |
| $W^{> k}[f]$ | the Fourier weight of $f$ at the levels above $k$ | @sec:nstb-sequences |
| $R_h$ | the recursive majority of three, with $h$ rounds on $3^h$ bits | @sec:nstb-sequences |
