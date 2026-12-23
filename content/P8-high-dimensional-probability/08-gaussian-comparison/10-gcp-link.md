---
title: Gaussian processes in P4
---

## Suprema of fractional Brownian motion {#sec:gcp-p4-link link=P4}

P4 shows that every covariance function belongs to a Gaussian process (@thm:gpr-existence), and it studies the paths of such processes. The comparison theorems of this chapter need only the canonical metric.

A fractional Brownian motion with the Hurst index $H$ has $d(s, t) = \lvert s - t \rvert^H$ (@prop:gpr-fbm). For $s, t \in [0, 1]$ this number falls when $H$ grows. So by @thm:gcp-sudakov-fernique the mean of the supremum over $[0, 1]$ falls when $H$ grows. For $H = \frac12$ the process is Brownian motion. By the reflection principle (@thm:ctm-reflection) its supremum has the law of $\lvert g_1 \rvert$, and the mean is $\sqrt{2/\pi} = 0.798$. The process $t \mapsto t g_1$ has $d(s, t) = \lvert s - t \rvert$, and the supremum has the mean $1/\sqrt{2\pi} = 0.399$. This is a lower bound for every $H < 1$.

The Brownian bridge on $[0, 1]$ has $d(s, t)^2 = \lvert s - t \rvert (1 - \lvert s - t \rvert) \le \lvert s - t \rvert$. So the mean of its supremum is at most $0.798$. By @ex:ctm-bridge the supremum is at least $a$ with the probability $e^{-2a^2}$ for $a \ge 0$, so the mean is $\int_0^\infty e^{-2a^2} da = \sqrt{\pi/8} = 0.627$.
