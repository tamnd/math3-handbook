---
title: Summary
---

- The cap $\langle \xi, u \rangle \ge \varepsilon$ of the sphere $S^{n-1}$ has at most the measure $e^{-n\varepsilon^2/2}$ (@prop:cms-cap). @alg:cms-cap computes it.
- The concentration function $\alpha(t)$ bounds the measure outside the $t$-neighborhood of a set with at least half of the measure (@def:cms-concentration-function). It is the best bound for $\mu(f \ge Mf + t)$ over the $1$-Lipschitz functions (@prop:cms-equivalence). For Gaussian tails the median and the mean give the same up to a constant (@lem:cms-median-mean).
- For an $L$-Lipschitz $f$ on $\mathbb{R}^n$, $\mathbb{P}(f(g) - \mathbb{E} f(g) \ge t) \le e^{-2t^2/(\pi^2L^2)}$ in every dimension (@thm:cms-gauss).
- For a $1$-Lipschitz $f$ on the sphere, $\mathbb{P}(\lvert f(\theta) - \mathbb{E} f(\theta) \rvert \ge t) \le 2e^{-cnt^2}$ (@thm:cms-sphere).
- Caps have the smallest neighborhoods on the sphere (@thm:cms-sphere-isoperimetry), and half-spaces in Gauss space (@thm:cms-gauss-isoperimetry). This gives $\alpha(t) = 1 - \Phi(t)$ for $\gamma^n$.
- The cube of signs with the Hamming distance has fluctuations of the order $\sqrt n$ (@prop:cms-cube). Lipschitz images of Gauss space, such as the cube $[0, 1]^n$ and the ball, inherit the concentration (@prop:cms-lipschitz-image).
- A random projection to $m$ dimensions multiplies a fixed length by nearly $\sqrt{m/n}$ (@thm:cms-projection). For $N$ points and an error $\varepsilon$, a dimension of the order $\varepsilon^{-2} \log N$ is enough (@cor:cms-few-dimensions).
- The relative fluctuations of $\lVert g \rVert_p$ are at most of the order $n^{-1/2}$ for $p \le 2$ and $n^{-1/p}$ for $2 < p < \infty$ (@prop:cms-lp).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Phi$ | the distribution function of $N(0, 1)$ | @sec:cms-isoperimetry |
| $A_t$ | the open $t$-neighborhood of a set $A$ | @sec:cms-function |
| $\alpha(t)$ | the concentration function | @sec:cms-function |
| $Mf$ | a median of $f$ | @sec:cms-function |
| $P$ | the projection to a random subspace | @sec:cms-projection |
