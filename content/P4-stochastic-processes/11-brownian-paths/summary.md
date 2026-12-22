---
title: Summary
---

- The motion after a fixed time $s$ is a Brownian motion independent of $\mathcal{F}_{s+}$ (@prop:bpth-markov). So each event of $\mathcal{F}_{0+}$ has the probability $0$ or $1$ (@thm:bpth-blumenthal), and almost surely the path has infinitely many zeros in each interval $(0, \varepsilon)$ (@cor:bpth-zeros-near-zero).
- Almost surely the largest increment over a time $h$ in $[0, 1]$, divided by $\sqrt{2 h \log(1/h)}$, tends to $1$ as $h \downarrow 0$ (@thm:bpth-levy-modulus).
- Almost surely the upper limit of $B_t / \sqrt{2 t \log \log t}$ as $t \to \infty$ is $1$, and the lower limit is $-1$ (@thm:bpth-lil). At a fixed time $s$ the increments $B_{s+h} - B_s$ obey the same law with $\sqrt{2 h \log \log(1/h)}$ as $h \downarrow 0$ (@cor:bpth-local-lil).
- Almost surely the path is monotone on no interval of positive length (@prop:bpth-nowhere-monotone). Almost surely each local maximum is strict, and the times of the local maxima are countable and dense (@prop:bpth-local-maxima).
- Almost surely the path has no point of increase (@prop:bpth-no-increase, proof in outline).
- Almost surely the zero set is closed, unbounded and of Lebesgue measure $0$ (@prop:bpth-zero-set).
- Almost surely the sums of the absolute increments over steps of $2^{-n}$ up to $t$ grow like $\sqrt{2/\pi} \, t \, 2^{n/2}$ for all $t > 0$ (@prop:bpth-infinite-variation). Almost surely $\int_0^t B \, dB$ is no Riemann-Stieltjes integral (@ex:bpth-stieltjes).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $B$ | a Brownian motion | @sec:bpth-opening |
| $M(h)$ | the largest increment over a time $h$ in $[0, 1]$ | @sec:bpth-opening |
| $\mathcal{F}_{t+}$ | the right limit of the filtration of $B$ at $t$ | @sec:bpth-blumenthal |
| $g(h)$ | the function $\sqrt{2 h \log(1/h)}$ | @sec:bpth-modulus |
| $\omega(h)$ | the largest increment over a time of at most $h$ in $[0, 1]$ | @sec:bpth-modulus |
| $\psi(t)$ | the function $\sqrt{2 t \log \log t}$ | @sec:bpth-lil |
| $M_{a,b}$ | the maximum of $B$ on $[a, b]$ | @sec:bpth-nowhere |
| $S_k$ | the position of a random walk after $k$ steps | @sec:bpth-increase |
| $\mathcal{Z}$ | the zero set of $B$ | @sec:bpth-zeros |
| $V_n(t)$ | the sum of the absolute increments over steps of $2^{-n}$ up to $t$ | @sec:bpth-variation |
