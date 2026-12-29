---
title: Summary
---

- Each convex body with interior points contains exactly one ellipsoid of largest volume, and lies in exactly one ellipsoid of least volume (@thm:jhne-ellipsoid, @cor:jhne-lowner).
- The ball $B \subseteq K$ is the largest ellipsoid in $K$ if and only if contact points and weights give $\sum_i c_i u_i = 0$ and $\sum_i c_i u_i u_i^T = I$ (@thm:jhne-john).
- In this position $K \subseteq nB$, and $K \subseteq \sqrt{n} B$ if $K = -K$. So the Banach-Mazur distance to the ball is at most $\sqrt{n}$ for symmetric bodies (@thm:jhne-bounds, @prop:jhne-banach-mazur).
- The weights of a decomposition give the geometric Brascamp-Lieb inequality, with equality when all $f_i$ are the same centered Gaussian function (@thm:jhne-brascamp-lieb).
- The cube has the largest volume ratio among symmetric bodies, and the regular simplex among all bodies (@thm:jhne-ball-symmetric, @thm:jhne-ball-general). This gives the reverse isoperimetric inequality (@cor:jhne-reverse).
- Khachiyan's method finds an ellipsoid close to the least one around $m$ points in at most $8(n+1) \log m + 64(n+1)/\varepsilon$ steps (@thm:jhne-khachiyan).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{E}_K$ | the John ellipsoid of $K$ | @sec:jhne-ellipsoid |
| $u u^T$ | the matrix of the map $x \mapsto \langle x, u \rangle u$ | @sec:jhne-opening |
| $d(K, L)$ | the Banach-Mazur distance | @sec:jhne-distance |
| $\operatorname{vr}(K)$ | the volume ratio | @sec:jhne-ratio |
| $\mathcal{L}$ | the Löwner ellipsoid of the points | @sec:jhne-algorithm |
