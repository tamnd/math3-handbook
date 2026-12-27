---
title: Summary
---

- A linear space $V \subseteq C(K)$ of dimension $n$ is a Haar space if each $v \ne 0$ in it has at most $n - 1$ zeros. Exactly for these spaces each $f \in C(K)$ has one and only one best approximation (@thm:chba-haar). Polynomials, trigonometric polynomials on a circle and sums of exponential functions are examples.
- $p$ is a best approximation if and only if no $q \in V$ has the sign of $f - p$ at all points where $|f - p|$ is largest (@thm:chba-kolmogorov). At most $n + 1$ of these points and positive numbers $\lambda_i$ are enough to prove it (@prop:chba-certificate).
- For a Haar space on an interval or a circle, $p$ is best if and only if $f - p$ takes the values $\pm \lVert f - p \rVert$ with alternate signs at $n + 1$ points (@thm:chba-alternation). For $\mathcal{P}_n$ these are $n + 2$ points. Any alternate errors give a lower bound for the distance (@prop:chba-lower-bound).
- $\lVert f - q \rVert \ge \lVert f - p \rVert + \gamma \lVert p - q \rVert$ with a $\gamma > 0$ that depends on $f$ (@thm:chba-strong). So the map $P$ is continuous (@cor:chba-freud), but it is not linear (@pit:chba-nonlinear).
- The exchange method solves the problem on $n + 1$ points and puts in the point with the largest error. In each step $|h| \le \operatorname{dist}(f, V) \le M$. It converges at least like a geometric series (@thm:chba-exchange).
- If $|p| \le 1$ at the $n + 1$ extreme points of $T_n$, then $|p^{(k)}(x)| \le |T_n^{(k)}(x)|$ for $|x| \ge 1$ (@thm:chba-growth). For $a > 1$ the distance from $\frac{1}{x - a}$ to $\mathcal{P}_n$ is $\frac{(a - \sqrt{a^2 - 1})^n}{a^2 - 1}$ (@prop:chba-pole).
- The distance is the largest value of $\sum c_i f(x_i)$ over weights that vanish on $V$, with $\sum |c_i| = 1$ (@thm:chba-duality).
- In the mean, $p$ is best if $\int q \operatorname{sgn}(f - p) \, dx = 0$ for all $q \in V$ (@thm:chba-mean). For polynomials one interpolates at the zeros of $U_{n+1}$, if the error has no other changes of sign (@cor:chba-canonical).
- A rational function of the type $(n, n)$ approximates $|x|$ on $[-1, 1]$ with an error of at most $3 e^{-\sqrt n}$ for $n \ge 5$ (@thm:chba-newman). The best error is about $8 e^{-\pi \sqrt n}$, and for polynomials it is about $\frac{0.28}{n}$.
- Interpolation at the extreme points of $T_n$ is worse than the best polynomial only by a small factor (@eq:chba-near-best).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $K$, $C(K)$ | a compact metric space, and its continuous real functions with the maximum norm | @sec:chba-haar |
| $V$, $n$ | a linear space of functions, and its dimension | @sec:chba-haar |
| $\operatorname{dist}(f, V)$ | the distance from $f$ to $V$ | @sec:chba-haar |
| $\mathcal{P}_n$ | the real polynomials of degree at most $n$ | @sec:chba-opening |
| $E_n(f)$ | the distance from $f$ to $\mathcal{P}_n$ on $[-1, 1]$ | @sec:chba-opening |
| $Pf$ | the best approximation of $f$ in a Haar space | @sec:chba-strong |
| $c_i$ | weights at points $x_i$ with $\sum c_i v(x_i) = 0$ for all $v \in V$ | @sec:chba-alternation |
| $\gamma$ | the number in strong uniqueness | @sec:chba-strong |
| $h$, $\lvert h \rvert$ | the leveled error at the points of the exchange method, and its level | @sec:chba-exchange |
| $M$ | the largest error of the current approximation | @sec:chba-exchange |
| $T_n$, $U_n$ | the Chebyshev polynomials of the first and second kind | @sec:chba-growth |
| $\rho$ | $a - \sqrt{a^2 - 1}$ for a pole at $a > 1$ | @sec:chba-growth |
| $(m, n)$ | the type of a rational function, with the numerator first | @sec:chba-rational |
| $\xi$ | $e^{-1/\sqrt n}$, the quotient of the points in Newman's function | @sec:chba-rational |
| $\Lambda$ | the norm of an interpolation map | @sec:chba-computing |
