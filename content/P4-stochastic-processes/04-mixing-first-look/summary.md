---
title: Summary
---

- The distance $d(t)$ is the largest total variation distance to $\pi$ over the starts. The distance $\bar d(t)$ between two starts is submultiplicative, so a level below $\frac12$ controls all lower levels (@prop:mixt-submultiplicative, @eq:mixt-levels).
- The lazy version of a chain stays with probability at least $\frac12$. It is aperiodic, and a reversible one has no negative eigenvalues (@def:mixt-lazy, @lem:mixt-eigenvalues-range).
- If two copies of the chain agree from the time $T_{x, y}$ on, then $d(t) \le \max \mathbb{P}(T_{x, y} > t)$ (@thm:mixt-coupling-bound). The lazy walk on the cycle needs an order of $n^2$ steps, and the one on the hypercube at most $n \log n + O(n)$ (@prop:mixt-cycle, @prop:mixt-hypercube).
- At a strong stationary time the state is stationary and independent of the time. Its tail bounds the separation distance and with it $d(t)$ (@thm:mixt-sst-bound).
- The top-to-random shuffle needs about $n \log n$ steps (@prop:mixt-top-to-random). A riffle shuffle and its inverse mix at the same speed, and 13 riffles are enough for 52 cards by the birthday bound (@lem:mixt-inverse, @prop:mixt-riffle-sst).
- The formula of Bayer and Diaconis gives the exact distance: 8 riffles bring it below $\frac14$ (@prop:mixt-bayer-diaconis).
- For a reversible aperiodic chain, $t_{\mathrm{mix}}(\varepsilon)$ lies between $t_{\mathrm{rel}} - 1$ and $t_{\mathrm{rel}}$, up to the factors $\log \frac{1}{2 \varepsilon}$ and $\log \frac{1}{\varepsilon \pi_{\min}}$ (@thm:mixt-spectral-bounds).
- A set that the chain rarely leaves makes it slow, and for a reversible chain $\frac12 \Phi_*^2 \le \gamma \le 2 \Phi_*$ (@prop:mixt-bottleneck, @thm:mixt-cheeger). A Metropolis chain with two separated modes is an example.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $d(t)$ | the largest distance of the law of $X_t$ to $\pi$ | @sec:mixt-distance |
| $\bar d(t)$ | the largest distance between the laws from two starts | @sec:mixt-distance |
| $t_{\mathrm{mix}}(\varepsilon)$ | the mixing time at the level $\varepsilon$ | @sec:mixt-distance |
| $T_{x, y}$ | the time from which on two copies agree | @sec:mixt-coupling |
| $\tau$ | a strong stationary time | @sec:mixt-sst |
| $s(t)$ | the separation distance | @sec:mixt-sst |
| $a(n, r)$ | the number of orders of $n$ cards with $r$ rising sequences | @sec:mixt-riffle |
| $\langle f, g \rangle_\pi$ | the inner product of functions with the weights $\pi$ | @sec:mixt-spectral |
| $\lambda_j$ | the eigenvalues of $P$ in decreasing order | @sec:mixt-spectral |
| $\gamma, \gamma_*$ | the spectral gap and the absolute spectral gap | @sec:mixt-spectral |
| $t_{\mathrm{rel}}$ | the relaxation time $1/\gamma_*$ | @sec:mixt-spectral |
| $\pi_{\min}$ | the smallest value of $\pi$ | @sec:mixt-spectral |
| $Q(A, B)$ | the stationary flow from $A$ to $B$ | @sec:mixt-conductance |
| $\Phi(A)$ | the conductance of a set of states | @sec:mixt-conductance |
| $\Phi_*$ | the conductance of a chain | @sec:mixt-conductance |
| $\mathcal{E}(f)$ | half the mean squared change of $f$ in one stationary step | @sec:mixt-conductance |
