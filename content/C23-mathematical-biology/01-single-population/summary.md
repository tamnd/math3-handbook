---
title: Summary
---

- The logistic equation $x' = rx(1 - x/K)$ has the solution $K/(1 + ce^{-rt})$, and three counts at equal steps fix $K$, $r$ and $c$ (@eq:popu-logistic-solution, @prop:popu-three-points). Pearl and Reed fitted it to the census of the United States and found a limit of about 197 million, which the census passed by 1970 (@ex:popu-census).
- A growth law $g$ gives $x' = x g(x)$. If $g$ strictly decreases and has a zero $K > 0$, every positive solution tends to $K$ monotonically (@def:popu-growth-rate, @thm:popu-carrying-capacity). A strong Allee effect adds a threshold $A$: starts below $A$ die out, and starts above it tend to $K$ (@def:popu-allee, @prop:popu-allee). The Gompertz law has no value at $0$ and is solved through $\ln x$ (@ex:popu-gompertz).
- A fixed quota $H$ above the maximum sustainable yield $rK/4$ empties the stock in finite time, before $\pi/\sqrt{a\delta}$. At the maximum yield itself, the equilibrium $K/2$ is only semistable (@def:popu-msy, @prop:popu-quota, @eq:popu-collapse-time). A fixed effort $E < r$ keeps a stable stock $K(1 - E/r)$ with the return time $1/(r - E)$ (@prop:popu-effort, @fig:popu-harvest).
- In the budworm model the equilibria solve $r = R(x)$. For $q > 3\sqrt3$ there is a band $r_- < r < r_+$ with three equilibria, bounded by the fold curve, whose two branches meet at the cusp $(3\sqrt3, 3\sqrt3/8)$ (@thm:popu-budworm-cusp, @eq:popu-fold, @fig:popu-cusp). A slow rise of $r$ past $r_+$ starts an outbreak, and the outbreak stops only below $r_-$ (@cor:popu-outbreak).
- With a rate $r(t)$ and a capacity $K(t)$ of period $T$, the substitution $y = 1/x$ makes the equation linear. If $r \ge 0$, $K > 0$ and $\bar r > 0$, there is exactly one positive periodic solution, and it attracts every positive solution (@thm:popu-periodic, @eq:popu-seasonal-fixed). For constant $r$ its mean lies between the harmonic and the arithmetic mean of $K$ (@prop:popu-variable-capacity).
- The Beverton-Holt map is tame: $1/x_n$ follows a linear recurrence (@prop:popu-beverton-holt). The Ricker map $x e^{r(1 - x)}$ sends every positive start to $1$ for $0 < r \le 2$, by the wedge of @lem:popu-ricker-wedge and the distance $\lvert x - 1 \rvert$ (@thm:popu-ricker, @fig:popu-ricker). Past $r = 2$ a cycle of period $2$ appears.
- Hutchinson's delay equation needs a history on $[-\tau, 0]$, and its solutions stay below $Ke^{r\tau}$ in the limit (@def:popu-hutchinson, @prop:popu-delay-bound). The linearization is stable exactly for $r\tau < \pi/2$ (@thm:popu-delay-roots). We prove global attraction for $r\tau \le 1$ (@thm:popu-delay-global), and we state the result of van den Berg and Jaquette up to $\pi/2$ (@thm:popu-wright, @fig:popu-delay).
- In the linear birth and death process, a line of $m$ founders dies out with probability $\min(1, \mu/\lambda)^m$ (@def:popu-birth-death, @thm:popu-extinction). The probability $p(t)$ of extinction by time $t$ solves a Riccati equation (@prop:popu-extinct-by, @fig:popu-extinction). The mean time to extinction is finite for $\lambda < \mu$ and infinite for $\lambda = \mu$ (@prop:popu-mean-extinction).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $x$ | the size of a population at time t, a real number | @sec:popu-opening |
| $r$ | the intrinsic growth rate, the per capita growth rate of a small population | @sec:popu-opening |
| $K$ | the carrying capacity of a population | @sec:popu-opening |
| $g$ | the growth law, the per capita growth rate as a function of the size | @sec:popu-growth-laws |
| $A$ | the threshold of an Allee effect | @sec:popu-growth-laws |
| $H$ | the harvest quota, a catch per unit of time | @sec:popu-harvest |
| $E$ | the fishing effort, the fraction of the stock caught per unit of time | @sec:popu-harvest |
| $q$ | the scaled carrying capacity of the budworm model | @sec:popu-budworm |
| $T$ | the period of a season; also the time to collapse or to extinction | @sec:popu-seasons |
| $R$ | the growth factor of the Beverton-Holt map at small sizes | @sec:popu-generations |
| $M$ | the size at which the Beverton-Holt map halves its growth factor | @sec:popu-generations |
| $\tau$ | the delay of a delay equation | @sec:popu-delay |
| $\alpha$ | the product of the growth rate and the delay | @sec:popu-delay |
| $\lambda$ | the birth rate of one individual; in the delay section a root of the characteristic equation | @sec:popu-birth-death |
| $\mu$ | the death rate of one individual | @sec:popu-birth-death |
| $N(t)$ | the size at time t of a population with random births and deaths | @sec:popu-birth-death |
| $p(t)$ | the probability that the line of one individual has died out by time t | @sec:popu-birth-death |
