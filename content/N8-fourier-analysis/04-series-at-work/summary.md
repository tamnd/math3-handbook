---
title: Summary
---

- Wirtinger's inequality: a continuous, piecewise $C^1$ function on $\mathbb{T}$ with mean $0$ has $\lVert f \rVert_2 \le \lVert f' \rVert_2$, with equality only for $a \cos\theta + b \sin\theta$ (@thm:fwrk-wirtinger). The gap is $\sum_{|n| \ge 2} (n^2 - 1) |\hat f(n)|^2$. With zero ends on $[0, \pi]$ the extremal function is $\sin x$ (@prop:fwrk-wirtinger-interval).
- A closed curve $z$ of period $2\pi$ has $\frac{1}{2\pi} \int |z'|^2 = \sum n^2 |c_n|^2$ and the signed area $\pi \sum n |c_n|^2$ (@prop:fwrk-area). For a curve run with constant speed this gives Hurwitz's identity $L^2 - 4\pi A = 4\pi^2 \sum (n^2 - n) |c_n|^2$, and so the isoperimetric inequality $4\pi A \le L^2$, with equality only for circles (@thm:fwrk-isoperimetric).
- A sequence is uniformly distributed modulo $1$ when each interval gets its fair share of the fractional parts (@def:fwrk-uniform-distribution). By Weyl's criterion it suffices to test the waves $e^{2\pi i k x}$ (@thm:fwrk-weyl-criterion). The multiples $n\alpha$ of an irrational $\alpha$ pass by a geometric sum (@thm:fwrk-equidistribution), and so do the values of polynomials with an irrational leading coefficient (@prop:fwrk-polynomial-sequences).
- The leading digit $d$ of $2^n$ has the limiting frequency $\log_{10}(1 + \frac1d)$, so $30.1$ percent of the powers begin with $1$ (@cor:fwrk-benford).
- The heat equation on the circle is solved by multiplying the coefficients by $e^{-n^2 t}$ (@eq:fwrk-heat-series). For summable coefficients the solution is smooth for $t > 0$, takes the initial values continuously, obeys the maximum principle and is unique (@thm:fwrk-heat).
- The solution is $H_t * f$, with the heat kernel on the circle $H_t = \sum e^{-n^2 t} e^{in\theta}$ (@def:fwrk-heat-kernel). The family $(H_t)$ is a family of good kernels as $t \to 0$ (@prop:fwrk-heat-kernel-good), so $H_t * f \to f$ for every continuous $f$.
- The de la Vallée Poussin kernel $T_N = 2F_{2N+1} - F_N$ keeps the coefficients with $|n| \le N + 1$ exactly (@def:fwrk-vallee-poussin). At a point where $f$ has a derivative, $(T_N * f)'$ grows at most like $\log N$ (@prop:fwrk-vallee-poussin). Since $T_{b^n - 1}$ cuts the Weierstrass series after its term $n$, the Weierstrass function has no derivative at any point for an integer $b \ge 2$ and $ab > 1$ (@thm:fwrk-nowhere).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{A}(z)$ | the signed area of a closed curve z, one half of the integral of x y' - y x' over a period | @sec:fwrk-isoperimetric |
| $H_t$ | the heat kernel on the circle at time t, the sum of e^{-n^2 t} e^{i n theta} over all n | @sec:fwrk-heat-kernel |
| $T_N$ | the de la Vallée Poussin kernel 2 F_{2N+1} - F_N | @sec:fwrk-nowhere |
