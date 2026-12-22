---
title: Summary
---

- Dyadic cubes are disjoint or nested, so the largest cubes with a mean above $\alpha$ are disjoint. This gives the weak bound with the constant $1$ and the $L^p$ bound with the constant $p'$, for each Radon measure (@prop:hmx-dyadic-cubes, @thm:hmx-dyadic).
- The distribution function gives the integral of each power of $|f|$ (@eq:hmx-power). Weak $L^p$ is the space of the functions with $d_f(\alpha) \le C \alpha^{-p}$ (@def:hmx-weak-lp), and on sets of finite measure it lies in $L^q$ for each $q < p$ (@prop:hmx-kolmogorov).
- The set where the means over centred cubes are above $4^n \alpha$ lies in the doubles of the stopping cubes (@prop:hmx-compare). With $2^n$ shifted grids there is a comparison at each point (@lem:hmx-shifted-grids).
- On the line the weak bound for one-sided means is an equality (@lem:hmx-rising-sun). So the constant $2$ is enough for all intervals.
- A bounded set is covered by $N_n$ families of disjoint balls, chosen from one ball around each of its points (@thm:hmx-besicovitch). So the centred maximal function of each Radon measure has the usual bounds (@thm:hmx-radon), and Radon measures can be differentiated by each other (@cor:hmx-differentiation). Uncentred balls do not work for each measure.
- For $f = 0$ outside a ball $B$, $Mf$ is integrable on $B$ exactly if $|f| \log^+ |f|$ is integrable (@thm:hmx-llogl).
- With $w$ on the left and $Mw$ on the right, $M$ is bounded for each weight $w$ (@thm:hmx-weighted).
- Means over rectangles parallel to the axes are bounded on $L^p$ for $p > 1$ (@thm:hmx-strong), and they have no weak bound at $p = 1$. For rectangles in all directions there is no bound for $p \le 2$ (@prop:hmx-all-directions).
- A convolution with $k_t$ is at most $\lVert \psi \rVert_1 Mf$, if $\psi$ is a radial majorant of $k$ (@thm:hmx-majorant). The Poisson extension of $f \in L^p$ has the nontangential limit $f(x)$ at each Lebesgue point (@thm:hmx-fatou).
- For a table of $N$ numbers, $M_d f$ and the set $\{M_+ f > \alpha\}$ take a time proportional to $N$ (@alg:hmx-dyadic, @alg:hmx-rising-sun).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $Mf$ | the centred maximal function on balls | @sec:hmx-opening |
| $\widetilde{M}f$ | the uncentred maximal function on balls | @sec:hmx-opening |
| $\mathcal{D}$, $\mathcal{D}_k$ | the dyadic cubes, and those of side 2^(-k) | @sec:hmx-dyadic |
| $M_d f$, $M_d^\mu f$ | the dyadic maximal function, for Lebesgue measure and for a measure mu | @sec:hmx-dyadic |
| $d_f$ | the distribution function of f | @sec:hmx-weak-spaces |
| $L^{p,\infty}$ | weak L^p, with the number in the norm signs with index p, infinity | @sec:hmx-weak-spaces |
| $M_c f$ | the maximal function on centred cubes | @sec:hmx-comparison |
| $\mathcal{D}^\tau$, $M^\tau f$ | a shifted dyadic grid and its maximal function | @sec:hmx-comparison |
| $M_+ f$, $M_- f$ | the one-sided maximal functions on the line | @sec:hmx-comparison |
| $M_\mu f$ | the centred maximal function for a measure mu | @sec:hmx-besicovitch |
| $w(E)$ | the integral of the weight w over E | @sec:hmx-endpoint |
| $M_s f$ | the strong maximal function | @sec:hmx-strong |
| $P_t$ | the Poisson kernel of the half-space | @sec:hmx-kernels |
| $u(x, t)$ | the Poisson extension of f | @sec:hmx-kernels |
