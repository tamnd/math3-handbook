---
title: Summary
---

- The digits of $x = [0; a_1, a_2, \dots]$ are $a_n = \lfloor 1 / G^{n-1}x \rfloor$.
- The numbers with given first $n$ digits form an interval of the length $\frac{1}{q_n (q_n + q_{n-1})}$, and $G^n$ maps it onto $(0, 1)$ with bounded distortion.
- $G$ keeps the Gauss measure with the density $\frac{1}{(1 + x) \log 2}$. It is ergodic and mixing.
- For almost every $x$: the digit $k$ has the frequency $c_k$, the geometric mean of the digits tends to $K_0 = 2.6854\dots$, their arithmetic mean tends to $\infty$, and $\frac1n \log q_n \to \frac{\pi^2}{12 \log 2}$. One decimal fixes $0.9703$ digits on average.
- For a random $x$ the law of $G^n x$ tends to $\mu$ with an error of at most $\theta^n \log 2$, where $\theta = 0.7592$.
- $a_n \ge b_n$ holds infinitely often for almost every $x$ or for almost no $x$, as $\sum \frac{1}{b_n}$ diverges or converges.
- $\lvert x - \frac pq \rvert < \frac{\psi(q)}{q}$ has infinitely many solutions for almost every $x$ if $\sum \psi(q) = \infty$ and $q \psi(q)$ does not increase, and finitely many if the series converges.
- Quadratic irrationals and $e$ are exceptions. The numbers with bounded digits are the badly approximable numbers, and they form a null set.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $G$ | the Gauss map of continued fractions | @sec:gkm-opening |
| $a_n$ | digit $n$ of the continued fraction of $x$ | @sec:gkm-opening |
| $X$ | the set of the irrational numbers in $(0, 1)$ | @sec:gkm-opening |
| $p_n/q_n$ | convergent $n$ of $x$, with the numerator $p_n$ and the denominator $q_n$ | @sec:gkm-convergents |
| $I(w)$, $I_n(x)$ | interval of the numbers with the first digits $w$, and the one of rank $n$ with $x$ | @sec:gkm-convergents |
| $\psi_w$ | inverse branch of $G^n$ for the word $w$ | @sec:gkm-convergents |
| $\mu$ | the Gauss measure | @sec:gkm-gauss-measure |
| $\widehat{T}$ | for $T = G$ the natural extension $\widehat{G}$ of the Gauss map on the square, with the measure $\widehat\mu$ | @sec:gkm-gauss-measure |
| $c_k$ | Gauss measure of the points with the first digit $k$ | @sec:gkm-statistics |
| $K_0$ | Khinchin's constant | @sec:gkm-statistics |
| $d_n$ | number of digits of the continued fraction that $n$ decimals of $x$ fix, as $d_n(x)$ | @sec:gkm-statistics |
| $P$ | transfer operator for densities with respect to $\mu$ | @sec:gkm-kuzmin |
| $\theta$ | $2 \zeta(3) - \zeta(2) = 0.7592$ | @sec:gkm-kuzmin |
