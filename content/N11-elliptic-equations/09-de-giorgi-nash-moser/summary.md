---
title: Summary
---

- For a matrix $A$ that is only bounded, measurable and elliptic, a solution can be as rough as $r^\alpha \cos \theta$ with $\alpha = \sqrt{a_0 / a_1}$ (@prop:edg-sharp-exponent). No exponent can be true for all $A$ together.
- Caccioppoli's inequality holds for $(u - k)_+$ at every height $k$ (@lem:edg-caccioppoli). With Sobolev's inequality it gives a recursion $y_{j+1} \le K b^j y_j^{1+\beta}$, and $y_j \to 0$ if $y_0$ is small (@lem:edg-fast-convergence). So a subsolution is bounded by a multiple of its mean of order $2$ (@thm:edg-bounded).
- A function with finite energy pays for each step from one level to another (@lem:edg-isoperimetric). So if a subsolution $w$ has $w \le 1$, and $w \le 0$ on a part of definite size, then $w \le 1 - \eta$ in the smaller ball (@lem:edg-oscillation).
- Every weak solution is Hölder continuous, and the exponent depends only on $n$, $q$, $a_0$ and $a_1$ (@thm:edg-holder). The oscillation loses a fixed part from ball to ball.
- A supersolution $u \ge 0$ satisfies $m_p(u, B_{R/2}) \le C \inf_{B_{R/2}} u$ for $0 < p < \frac{n}{n-2}$ (@thm:edg-weak-harnack), and a solution $u \ge 0$ satisfies $\max_K u \le C \min_K u$ (@thm:edg-harnack). A solution on $\mathbb{R}^n$ that is bounded from below is constant (@cor:edg-liouville).
- If the complement of $U$ fills a fixed part of each small ball around each boundary point, then solutions with Hölder continuous boundary values are Hölder continuous on $\bar U$ (@thm:edg-boundary). Eigenfunctions are bounded in every bounded domain (@prop:edg-eigenfunctions).
- Weak solutions of $\operatorname{div} \nabla G(\nabla u) = 0$ are smooth for smooth $G$ with $a_0 I \le D^2 G \le a_1 I$ (@thm:edg-smooth).
- The Green's function for each $A$ lies between two multiples of $|x - y|^{2-n}$, and the regular boundary points are those of $\Delta$ (stated in @sec:edg-green).
- A periodic mixture on a small scale acts as one constant matrix $\bar A$ (@prop:edg-homogenization). It lies between the harmonic and the arithmetic mean, and a checkerboard of $a$ and $b$ gives $\sqrt{ab}$ (@prop:edg-checkerboard).
- A solver that balances heat with the harmonic mean on the faces works for every pattern (@alg:edg-oscillation, @alg:edg-cell).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $m_p(v, E)$ | the mean of order $p$ of a function $v$ over the set $E$ | @eq:edg-mean |
| $\delta$ | the number $1 - n/q$, where $q$ is the exponent of the data | @sec:edg-bounded |
| $N_R$ | the size of the right side $f - \operatorname{div} F$ on the ball of radius $R$, free of scale | @sec:edg-bounded |
| $\omega(r)$ | the oscillation of a function in the ball of radius $r$, its supremum minus its infimum | @sec:edg-oscillation |
| $\chi$ | the factor $n/(n - 2)$ between two powers in Moser's iteration, any number above 1 for $n = 2$ | @sec:edg-harnack |
| $\Phi_A$ | the fundamental solution of $-\operatorname{div}(A \nabla u)$ for a constant symmetric matrix $A$ | @sec:edg-green |
| $G_A(x, y)$ | the Green's function of the operator $-\operatorname{div}(A \nabla u)$ | @sec:edg-green |
| $\operatorname{cap}_A(E)$ | the capacity of the compact set $E$ for the matrix $A$, the least energy of a function that is at least 1 on $E$ | @sec:edg-green |
| $p_t(x, y)$ | the heat kernel of the operator $\operatorname{div}(A \nabla u)$ | @sec:edg-green |
| $H_{\mathrm{per}}^1$ | the functions with period 1 in each variable that are in $H^1$ of each ball | @sec:edg-homogenization |
| $\chi_e$ | the periodic correction of the linear function $e \cdot y$ in a cell of a mixture | @sec:edg-homogenization |
| $\bar A$ | the homogenized coefficient of a periodic matrix $A$ | @sec:edg-homogenization |
