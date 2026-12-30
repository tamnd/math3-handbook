---
title: Summary
---

- The local discrepancy $\delta(a) = A([0, a))/n - \lvert a \rvert_\times$ compares the share of points in a box with its volume. The star discrepancy $D^*_n$ is its supremum, and the $L^2$ discrepancy $D_2$ is its $L^2$ norm. In one variable $D^*_n = \frac{1}{2n} + \max_i \lvert x_{(i)} - \frac{2i - 1}{2n} \rvert$ (@prop:qmcd-one-dimension), and in every dimension Warnock's formula gives $D_2$ with about $d n^2$ operations (@prop:qmcd-l2-formula).
- The error of the mean is at most $D^*_n$ times the variation: $V(g)$ in one variable (@thm:qmcd-koksma), and the variation $V_{\mathrm{HK}}(f)$ in the sense of Hardy and Krause in $d$ variables (@thm:qmcd-koksma-hlawka). The indicator of the triangle $\{x_1 + x_2 \le 1\}$ has infinite variation, so the bound says nothing for it.
- The radical inverse $\varphi_b$ reflects the digits of $i$ in base $b$ about the point. The van der Corput sequence has $n D^*_n \le 1 + (b - 1)(\log n/\log b + 1)$ (@prop:qmcd-van-der-corput), and the Halton sequence in coprime bases has $n D^*_n \le d + \prod_j (b_j - 1)(\log n/\log b_j + 1)$ (@thm:qmcd-halton-bound). The bound is far above the true values, and in high dimension the first points lie on lines in many projections on two coordinates.
- Roth's bound: every set of $n \ge 1$ points in the square has $D_2 \ge c \sqrt{\ln n}/n$ with $c = 1/(64 \sqrt{2 \ln 2})$ (@thm:qmcd-roth). The proof uses the Haar functions $h_R$ of the dyadic rectangles of area $2^{-m}$ (@lem:qmcd-haar). The order of $D^*_n$ for $d \ge 3$ is open.
- A $(t, m, d)$-net in base $b$ puts the right number of points in each elementary interval of volume $b^{t-m}$ (@prop:qmcd-net-exact), and so $n D^*_n = O((\log n)^{d-1})$ (@prop:qmcd-net-bound). Sobol' points are digital nets in base 2, made from direction numbers by a recurrence.
- A rank-1 lattice rule takes the points $\{k z/n\}$. Its error on a Fourier series is the sum of $\hat{f}(h)$ over the dual lattice $L^\perp$ without $0$ (@prop:qmcd-character-sum, @prop:qmcd-lattice-error). For prime $n$ the component-by-component construction gives a worst-case error in the weighted Korobov space of order close to $n^{-\alpha}$, with a constant free of $d$ when $\sum_j \gamma_j^\lambda < \infty$ (@thm:qmcd-cbc).
- A random shift makes a lattice rule unbiased, and its variance is the sum of $\lvert \hat{f}(h) \rvert^2$ over $L^\perp \setminus \{0\}$ (@prop:qmcd-random-shift). Several independent shifts give a confidence interval. Owen's scrambling keeps the net property, and for smooth $f$ its root mean square error is $O(n^{-3/2} (\log n)^{(d-1)/2})$.
- Quasi-Monte Carlo helps when the integrand has a low effective dimension, and the weights $\gamma_j$ are the tool that measures this.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $Q_n(f)$ | the mean $\frac{1}{n} \sum_{i<n} f(x_i)$ over the points of $P$ | @sec:qmcd-discrepancy |
| $A(B)$ | the number of points of $P$ in a box $B$, as in $A([0, a))$ | @sec:qmcd-discrepancy |
| $\lvert a \rvert_\times$ | the volume $a_1 \cdots a_d$ of the box $[0, a)$ | @sec:qmcd-discrepancy |
| $\delta(a)$ | the local discrepancy $A([0, a))/n - \lvert a \rvert_\times$ | @sec:qmcd-discrepancy |
| $D^*_n$ | the star discrepancy, the supremum of $\lvert \delta \rvert$ | @sec:qmcd-discrepancy |
| $D_2$ | the $L^2$ discrepancy, the $L^2$ norm of $\delta$ | @sec:qmcd-discrepancy |
| $V_{\mathrm{HK}}(f)$ | the variation in the sense of Hardy and Krause, anchored at $1$ | @sec:qmcd-koksma |
| $\varphi_b(i)$ | the radical inverse of $i$ in base $b$ | @sec:qmcd-halton |
| $s_b(n)$ | the sum of the digits of $n$ in base $b$ | @sec:qmcd-halton |
| $h_R$ | the Haar function of a dyadic rectangle $R$ | @sec:qmcd-lower |
| $m_k$ | the integers of the Sobol' recurrence, with $v_k = m_k/2^k$ | @sec:qmcd-nets |
| $z$ | the generating vector of a rank-1 lattice rule | @sec:qmcd-lattice |
| $L^\perp$ | the dual lattice $\{ h \in \mathbb{Z}^d : h \cdot z \equiv 0 \pmod n \}$ | @sec:qmcd-lattice |
| $\gamma_j$ | the weight of the coordinate $j$ in the Korobov space | @sec:qmcd-lattice |
| $r(h)$ | the weight $\prod_{j : h_j \ne 0} \lvert h_j \rvert^{2\alpha}/\gamma_j$ in the norm of the Korobov space | @sec:qmcd-lattice |
| $e_n(z)$ | the worst-case error of the lattice rule with the vector $z$ | @sec:qmcd-lattice |
| $\Delta$ | a random shift, uniform on $[0, 1)^d$ | @sec:qmcd-randomized |
| $Q_n^\Delta(f)$ | the shifted rule $\frac{1}{n} \sum_{i<n} f(\{x_i + \Delta\})$ | @sec:qmcd-randomized |
