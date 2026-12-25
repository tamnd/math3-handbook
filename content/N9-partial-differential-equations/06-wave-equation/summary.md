---
title: Summary
---

- On a line each solution of class $C^2$ is a sum $F(x + ct) + G(x - ct)$. d'Alembert's formula gives the only solution for the data, and on $[0, T]$ it depends on them in a stable way (@thm:pwv-dalembert). For continuous data the formula is a limit of solutions (@prop:pwv-generalized).
- The value at $(x, t)$ uses the data in $[x - ct, x + ct]$ only (@def:pwv-domains). The parallelogram rule is the equation without derivatives (@prop:pwv-parallelogram).
- A fixed end needs $g = h = g'' = 0$ there. The solution comes from the odd extension, and on $[0, L]$ it has the period $\frac{2L}{c}$ (@prop:pwv-reflection).
- Spherical means turn the wave equation into an equation in $r$ and $t$ that is right down to $r = 0$ (@prop:pwv-epd). For $n = 3$ the function $rM_u$ moves like a string (@cor:pwv-string).
- For $g \in C^3$ and $h \in C^2$, Kirchhoff's formula gives the only solution in $\mathbb{R}^3$ (@thm:pwv-kirchhoff). By descent, Poisson's formula gives the only solution in $\mathbb{R}^2$ (@thm:pwv-poisson). No condition on the growth is needed.
- In $\mathbb{R}^3$ the data act on the sphere $|y - x| = t$ only, and a sound has a sharp end. In $\mathbb{R}^2$ a wave has a tail, and in both no signal is faster than the speed $c$ (@prop:pwv-huygens).
- At a focus a solution can lose one derivative (@prop:pwv-focus). For data that are $0$ outside a ball it is at most a constant times $\frac1t$ in $\mathbb{R}^3$ (@prop:pwv-decay).
- A source of class $C^2$ gives the retarded potential: a point $y$ acts on $x$ with the delay $|y - x|$ (@thm:pwv-retarded).
- The leapfrog scheme is exact for the Courant number $\lambda = 1$, stable for $\lambda \le 1$, and unstable for $\lambda > 1$ with the growth rate $\big( \lambda + \sqrt{\lambda^2 - 1} \, \big)^2$ (@prop:pwv-leapfrog).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $M_u(x, r, t)$ | the mean of $u$ at the time $t$ over the sphere of radius $r$ with center $x$, also for $r$ at most 0 | @sec:pwv-spherical-means |
| $\gamma$ | the initial value of a radial wave as an even function of the distance from the origin | @sec:pwv-focus |
| $\eta$ | the initial speed of a radial wave as an even function of the distance from the origin | @sec:pwv-focus |
| $\delta$ | the step in space of a grid on the line | @sec:pwv-leapfrog |
| $U_j^k$ | the value that a scheme computes at $x = j\delta$ at the time $k$ times the step in time | @sec:pwv-leapfrog |
| $\lambda$ | the Courant number of the leapfrog scheme | @sec:pwv-leapfrog |
| $q$ | the growth rate of the leapfrog scheme | @sec:pwv-leapfrog |
