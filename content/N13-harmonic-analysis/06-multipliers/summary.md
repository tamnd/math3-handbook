---
title: Summary
---

- A bounded $m$ is a multiplier on $L^p$ if $\lVert T_m f \rVert_p \le C \lVert f \rVert_p$. The norms are equal for $p$ and $p'$ and least for $p = 2$. They do not change under linear changes of $\xi$, and bounds pass to limits (@prop:hml-rules).
- $\mathcal{M}_1$ consists of the transforms of measures (@prop:hml-one). The symbol $e^{i\xi^2}$ is a multiplier only for $p = 2$ (@prop:hml-chirp).
- Cuts at half-spaces, intervals and polygons have bounds that do not depend on their size or place (@prop:hml-polygon). On the line bounded variation is enough (@prop:hml-bounded-variation).
- If $|m| \le A$ and the variation of $m$ over each dyadic interval is at most $A$, then $\lVert m \rVert_{\mathcal{M}_p} \le C_p A$ (@thm:hml-marcinkiewicz).
- In $\mathbb{R}^n$ the condition $|\partial^\beta m| \le A |\xi|^{-|\beta|}$ for $|\beta| \le [\frac n2] + 1$ is enough, or its mean square over each octave (@thm:hml-mikhlin).
- For $1 < p < \infty$ the spaces $H^{k,p}$ and $W^{k,p}$ are equal, and the derivatives $\partial_j^k$ control all others (@thm:hml-bessel-potential).
- If each variable has its own scale, derivatives of order at most one in each variable and dyadic rectangles are the right condition (@thm:hml-product). It gives the bounds for the heat equation (@eq:hml-heat-estimate).
- A multiplier that is continuous at the integers gives one on the torus, with a norm that is not larger (@thm:hml-transference). So Fourier sums over squares converge in $L^p$ (@cor:hml-square-sums).
- The power method gives true lower bounds for even $p$ (@prop:hml-lower-bound).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $T_m$ | the operator with the symbol $m$ | @sec:hml-opening |
| $\mathcal{M}_p$ | the space of the multipliers on $L^p$, with their norm | @sec:hml-rules |
| $V(m)$ | the variation of $m$ over the line | @sec:hml-half-spaces |
| $J_s$ | the operator with the symbol $(1 + \lvert \xi \rvert^2)^{s/2}$ | @sec:hml-derivatives |
| $H^{s,p}$ | the Bessel potential space of the $u$ with $J_s u \in L^p$ | @sec:hml-derivatives |
| $W^{k,p}$ | the functions with derivatives up to the order $k$ in $L^p$ | @sec:hml-derivatives |
| $\tilde T_m$ | the operator on the torus with the multipliers $m(k)$ | @sec:hml-transference |
