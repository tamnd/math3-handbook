---
title: Summary
---

- A uniform double $U = 2^{-53} \lfloor B / 2^{11} \rfloor$ is uniform on a grid of $2^{53}$ points, and $\lvert \mathbb{E} g(U) - \int_0^1 g \rvert \le L \, 2^{-54}$ for $g$ with the Lipschitz constant $L$ (@prop:rvgn-float-uniform). It never takes the value $1$.
- The $d$-tuples of a multiplicative congruential generator lie on fewer than $(d! \, m)^{1/d}$ parallel hyperplanes (@thm:rvgn-lcg-lattice). RANDU uses $15$ planes in three dimensions.
- Inversion by sequential search costs $1 + \mathbb{E} X$ comparisons, and a guide table makes it fast (@prop:rvgn-sequential-search).
- A squeeze leaves the law of a rejection sampler unchanged and cuts the evaluations of $f$ to $M - \int s$ (@prop:rvgn-squeeze). Every log-concave density has an envelope of area $4$ (@prop:rvgn-log-concave-envelope).
- A uniform point of $C_h$ gives $V/U$ with the density $h / \int h$, and $C_h$ has the area $\frac12 \int h$ (@thm:rvgn-ratio-of-uniforms).
- The ziggurat is one rejection sampler with a proposal sampled by composition (@thm:rvgn-ziggurat). With $128$ layers a normal round accepts with the probability $0.9878$.
- A cube of a shifted normal, corrected by rejection, gives the gamma law (@thm:rvgn-marsaglia-tsang). Linear maps of normal vectors give Gaussian vectors, and normalised normal vectors give uniform points on the sphere.
- Fisher-Yates and reservoir sampling are exact, and a Poisson process comes from exponential gaps or from a Poisson count of sorted uniforms.
- Tests find only the defects that they look for. The theory assumes exact uniforms.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\varphi$ | the standard normal density | @sec:rvgn-opening |
| $\Lambda$ | the integer vectors $c$ with $c_1 + c_2 a + \dots + c_d a^{d-1} \equiv 0 \pmod m$ | @sec:rvgn-uniform |
| $\psi$ | the number $\int_{\mathbb{R}} (1 + x^2)^{-1} \, dx = 3.14159\ldots$ | @sec:rvgn-inverse |
| $s$ | a squeeze, $0 \le s \le f$ | @sec:rvgn-rejection |
| $C_h$ | the region $\{ (u, v) : 0 < u \le \sqrt{h(v/u)} \}$ | @sec:rvgn-ratio-uniforms |
| $x_i, \ r, \ v$ | the right ends, the base and the area of the ziggurat layers | @sec:rvgn-ziggurat |
| $\sigma$ | the uniform law on the sphere $S^{d-1}$ | @sec:rvgn-gamma-vectors |
| $\rho$ | the rate of a Poisson process | @sec:rvgn-combinatorial |
