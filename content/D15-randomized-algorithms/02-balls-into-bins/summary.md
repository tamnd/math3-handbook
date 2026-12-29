---
title: Summary
---

- In the model of balls into bins, $m$ balls go into $n$ bins, each into a bin chosen uniformly and independently. Each load has the law $\operatorname{Bin}(m, \frac{1}{n})$, and the loads are dependent (@def:bins-model).
- For a sum $X$ of independent coins with mean $\mu \le \mu_H$, $\mathbb{P}(X \ge (1 + \delta)\mu_H) \le (e^\delta/(1 + \delta)^{1+\delta})^{\mu_H}$ (@thm:bins-chernoff). Simple forms: $e^{-\delta^2\mu/3}$ for $0 < \delta \le 1$, $2^{-R}$ for $R \ge 6\mu$, and $e^{-\delta^2\mu/2}$ for the lower tail (@cor:bins-chernoff-forms).
- The median of $2k + 1$ independent estimates, each good with probability at least $\frac{3}{4}$, is bad with probability at most $e^{-(2k+1)/8}$ (@prop:bins-median-trick).
- With $n$ balls in $n \ge 3$ bins, the maximum load is less than $3\ln n/\ln\ln n$ with probability at least $1 - \frac{1}{n}$ (@prop:bins-max-load-upper).
- The Poisson model of independent $\operatorname{Poisson}(m/n)$ loads, given its sum $k$, is the model with $k$ balls (@prop:bins-poisson-conditional). An expectation in the true model is at most $e\sqrt{m}$ times the one in the Poisson model, and at most $2$ times when the expectation is monotone in the number of balls (@thm:bins-poisson).
- So the maximum load is at least $\ln n/\ln\ln n$ with probability at least $1 - 2/n^2$, for $n = 1000$ and for all $n \ge 5635$ (@cor:bins-max-load-lower).
- The number of empty bins has the mean $n(1 - \frac{1}{n})^m$ and lies within $c\sqrt{m}$ of it with probability at least $1 - 2e^{-2c^2}$ (@prop:bins-empty). All bins are full after $n\ln n + cn$ balls with probability at least $1 - e^{-c}$ (@prop:bins-coupon-tail).
- With two choices and any tie rule, the maximum load of $n$ balls in $n$ bins is at most $\lceil \log_2\log_2 n \rceil + 7$ with probability at least $1 - 700\ln^4 n/n^2$ (@thm:bins-two-choices). The proof is a layered induction, with the domination of @lem:bins-domination at each layer.
- With $d$ uniform choices the maximum load is $\ln\ln n/\ln d + O(1)$, with Always-Go-Left it is $\ln\ln n/(d\ln\varphi_d) + O(1)$, and with one choice it is $(1 + o(1))\ln n/\ln\ln n$, all with high probability (@sec:bins-known).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $X_j$ | the load of the bin $j$ | @sec:bins-opening |
| $\varphi(\delta)$ | the exponent $(1 + \delta)\ln(1 + \delta) - \delta$ of the Chernoff bound | @sec:bins-chernoff |
| $\mu_H$ | an upper bound on the mean $\mu$, with $\mu_H > 0$ | @sec:bins-chernoff |
| $X^{(k)}$ | the vector of the loads of $k$ balls in $n$ bins | @sec:bins-poisson |
| $Y^{(m)}$ | $n$ independent loads with the law $\operatorname{Poisson}(m/n)$ | @sec:bins-poisson |
| $Z$ | the number of empty bins | @sec:bins-empty |
| $T$ | the number of balls until no bin is empty | @sec:bins-empty |
| $h(t)$ | the height of the ball $t$, the load of its bin just after it is placed | @sec:bins-two-choices |
| $\nu_i(t)$ | the number of bins with load at least $i$ after $t$ balls | @sec:bins-two-choices |
| $\eta_i(t)$ | the number of balls among the first $t$ with height at least $i$ | @sec:bins-two-choices |
| $\beta_i$ | the bound of the layer $i$ on $\nu_i$ | @sec:bins-two-choices |
| $p_i$ | the bound $(\beta_i/n)^2$ on the probability that a ball rises above the layer $i$ | @sec:bins-two-choices |
| $\varphi_d$ | the root in $(1, 2)$ of $x^d = 1 + x + \dots + x^{d-1}$ | @sec:bins-known |
