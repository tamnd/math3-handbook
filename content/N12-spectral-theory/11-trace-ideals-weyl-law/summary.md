---
title: Summary
---

- The heat trace of a square hears its area and its perimeter (@ex:trid-square-trace).
- $\mathcal{S}_p$ is the set of compact operators with $\sum_n s_n^p < \infty$ (@def:trid-schatten). Ky Fan's inequality makes it a normed ideal (@thm:trid-ideal), and Horn's inequality gives Hölder's inequality (@thm:trid-holder).
- The trace does not depend on the basis (@prop:trid-trace), and the duals of $\mathcal{S}_p$, $\mathcal{S}_1$ and the compact operators are $\mathcal{S}_q$, $B(\mathcal{H})$ and $\mathcal{S}_1$ (@thm:trid-duality).
- $\lVert f(x) T_g \rVert_{\mathcal{S}_2} = \lVert f \rVert_2 \lVert g \rVert_2$ (@prop:trid-kss-two), and the Kato-Seiler-Simon inequality extends this to $p \ge 2$ (@thm:trid-kss).
- The Birman-Schwinger principle (@thm:trid-birman-schwinger) bounds the number of bound states in $\mathbb{R}^3$ by $\lVert V \rVert_R^2/(16\pi^2)$ (@cor:trid-bs-bound).
- $(4\pi t)^{n/2} \operatorname{tr} e^{t\Delta_U} \le |U|$ (@prop:trid-heat-upper), with the error $O(\sqrt t)$ when the boundary layer is thin (@thm:trid-heat-trace).
- Karamata's theorem (@thm:trid-karamata) turns this into Weyl's law for every open set of finite measure (@thm:trid-weyl-law).
- The bathtub lemma gives the Berezin-Li-Yau inequality (@thm:trid-li-yau).
- A fit of the heat trace of the disk recovers its area and perimeter (@alg:trid-heat-fit).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $s_n(A)$ | the $n$-th singular value of $A$ | @sec:trid-schatten |
| $\mathcal{S}_p$ | the Schatten class, with its norm | @sec:trid-schatten |
| $\operatorname{tr} A$ | the trace of $A \in \mathcal{S}_1$ | @sec:trid-trace |
| $T_g$ | the Fourier multiplier with the symbol $g$ | @sec:trid-kss |
| $W$, $K_E$ | the function $\lvert V \rvert^{1/2}$ and the operator $W R_E W$ | @sec:trid-birman-schwinger |
| $\lVert V \rVert_R$ | the Rollnik norm of $V$ | @sec:trid-birman-schwinger |
| $N(\lambda)$ | the eigenvalue counting function $N(\lambda, -\Delta_U)$ of Chapter 9 | @sec:trid-heat-trace |
| $p_I(t, x, y)$ | the Dirichlet heat kernel of the interval $I$ | @sec:trid-heat-trace |
| $d(x)$ | the distance from $x$ to the complement of $U$ | @sec:trid-heat-trace |
| $\omega_n$ | the volume of the unit ball in $\mathbb{R}^n$ | @sec:trid-weyl |
| $j_{m,k}$ | the $k$-th positive zero of $J_m$ | @sec:trid-computing |
