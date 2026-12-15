---
title: Summary
---

1. A growing model $Q(t) = a \cdot b^t$ with $b > 1$ doubles in the same time $T$ from every start. Its doubling time is $T = \log_b 2 = \frac{\log 2}{\log b}$, and $Q(t) = a \cdot 2^{t/T}$.
2. A decaying model with $0 < b < 1$ halves in the same time $H$ from every start. Its half-life is $H = \frac{\log 2}{\log \frac1b}$, and $Q(t) = a \left(\frac12\right)^{t/H}$. For $Q(t) = a\,e^{-kt}$, $H = \frac{\ln 2}{k}$.
3. If $Q$ grows by the factor $F$ in the time $D$, then $T = \frac{D \log 2}{\log F}$. After $n$ half-lives the fraction $\frac{1}{2^n}$ is left, never 0.
4. Doses $D$ at each half-life give the amounts $D\left(2 - \frac{1}{2^{n-1}}\right)$, which rise toward $2D$.
5. For $r > -1$ with $r \ne 0$, $\frac{r}{1 + r} < \ln(1 + r) < r$. So the doubling time at $p$ % is between $\frac{69.3}{p}$ and $\frac{69.3}{p} + 0.693$.
6. The rule of 70: the doubling time at $p$ % is about $\frac{70}{p}$, with an error less than 0.7 periods for $p \ge 1$. With continuous growth at the rate $r$, $T = \frac{\ln 2}{r}$ exactly.
7. Carbon-14 has the half-life of about 5730 years. A sample that keeps the fraction $f$ is $5730 \log_2 \frac1f$ years old. The method works up to about 50 000 years.
8. A semi-log graph puts the value $Q$ at the height $\log Q$. Exponential data lie on a line with the slope $\log b$. A rise of $\log 2$ is one doubling, so $T = \frac{\log 2}{m}$ for a line with the slope $m > 0$.
