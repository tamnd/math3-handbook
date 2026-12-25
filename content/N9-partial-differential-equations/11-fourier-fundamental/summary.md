---
title: Summary
---

- The transform turns $P(\partial)u = f$ into a division by the symbol $P(2\pi i\xi)$. Real zeros of the symbol and growing solutions are the obstacles (@sec:pfs-opening).
- The heat kernel for $t > 0$, and $0$ for $t \le 0$, is a forward fundamental solution of $\partial_t - \Delta$ (@prop:pfs-heat). It is the only tempered forward one, but not the only forward one.
- For $n = 1, 2, 3$ the wave kernels are a constant density, a density with an infinite edge, and a sphere. They have one transform (@thm:pfs-wave). $W$ is the only forward fundamental solution of $\Box$ (@prop:pfs-forward).
- For $n \ge 3$ the integral of the heat kernel over all times is $\Phi$, with $-\Delta\Phi = \delta$ (@prop:pfs-laplace).
- $\frac{e^{ik|x|}}{4\pi|x|}$ is a fundamental solution of $-\Delta - k^2$ on $\mathbb{R}^3$. Sommerfeld's condition selects exactly the outgoing solution (@prop:pfs-helmholtz).
- Each $P(\partial)$ with $P \ne 0$ has a fundamental solution, by an explicit formula (@thm:pfs-malgrange).
- $P(\partial)$ is hypoelliptic if and only if it has a fundamental solution that is smooth away from $0$ (@thm:pfs-hypoelliptic). The Laplacian and the heat operator are hypoelliptic, and the wave operator is not.
- Crests move with $\frac{\omega}{|k|}$ and packets with $\nabla\omega$ (@def:pfs-dispersion). For Klein-Gordon the first is larger than $1$ and the second less than $1$ (@prop:pfs-klein-gordon).
- The periodic solver is exact in time, and for data on the whole line the period causes the error (@alg:pfs-spectral).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $P(\partial)$ | the differential operator with the constant coefficients of the polynomial $P$ | @sec:pfs-opening |
| $\Box$ | the wave operator with speed 1, the second derivative in $t$ minus the Laplacian in $x$ | @sec:pfs-wave |
| $S_t(\xi)$ | $\sin(2\pi t \lvert \xi \rvert)/(2\pi \lvert \xi \rvert)$, the transform of the wave kernel | @sec:pfs-wave |
| $W_t$ | the wave kernel at the time $t$, a positive measure on $\mathbb{R}^n$ | @sec:pfs-wave |
| $W$ | the forward fundamental solution of the wave operator | @sec:pfs-wave |
| $E_k$ | the outgoing solution $e^{ik \lvert x \rvert}/(4\pi \lvert x \rvert)$ of the Helmholtz equation with a point source | @sec:pfs-helmholtz |
| $P_m$ | the part of degree $m$ of a polynomial $P$ of degree $m$ | @sec:pfs-malgrange |
| $\omega(k)$ | the frequency of a plane wave with the wave vector $k$ | @sec:pfs-dispersion |
