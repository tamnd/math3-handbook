---
title: Summary
---

- A continuous right side does not give continuous second derivatives. For $u = xy \sqrt{-\log r}$ the Laplacian is continuous and $\partial_{12} u$ is not bounded (@prop:esc-counterexample). Continuous coefficients are not enough either (@ex:esc-continuous-coefficient).
- The spaces $C^{m,\gamma}(\bar U)$ are complete, each bounded sequence has a subsequence that converges for smaller exponents, and $\nabla u$ and $D^2 u$ are controlled by $[D^2 u]_\gamma$ and $\sup |u|$ (@prop:esc-rules, @prop:esc-compact, @lem:esc-interpolation).
- A function is Hölder continuous with the exponent $\gamma > 0$ if and only if $J(u, B_r(x)) \le M^2 r^{n + 2\gamma}$ for all small balls (@thm:esc-campanato). For $\gamma = 0$ the function $\log |x|$ is a counterexample.
- For constant coefficients $J(\nabla v, B_r)$ decays as $r^{n+2}$ (@lem:esc-decay). An error of the size $R^b$ with $b < n + 2$ becomes $r^b$ by iteration over scales (@lem:esc-iteration).
- Freezing the coefficients moves $(A(x_0) - A) \nabla u$ to the right side (@eq:esc-frozen). For $-\operatorname{div}(A \nabla u) = f - \operatorname{div} F$ with $A, F \in C^{0,\gamma}$ and $f \in L^\infty$ this gives $u \in C^{1,\gamma}$ (@thm:esc-divergence).
- The interior estimate is $\lVert u \rVert_{C^{2,\gamma}(\bar B_{1/2})} \le C (\sup |u| + \lVert f \rVert_{C^{0,\gamma}})$ for $Lu = f$ in $B_1$ (@thm:esc-interior). A reflection gives the same in half-balls, and a cover gives the global estimate (@thm:esc-global). The boundary must be of class $C^{2,\gamma}$. For $c \ge 0$ the term $\sup |u|$ can be left out.
- If $\lVert x \rVert \le K \lVert L_t x \rVert$ for all operators between $L_0$ and $L_1$ and $L_0$ is onto, then $L_1$ is onto (@thm:esc-continuity). So $Lu = f$ in $U$, $u = G$ on $\partial U$ has exactly one solution in $C^{2,\gamma}(\bar U)$ if $c \ge 0$ and $\partial U$ is of class $C^\infty$ (@thm:esc-solvability). For general $c$ there is an alternative (@cor:esc-fredholm).
- Data with $k$ more derivatives give a solution with $k$ more derivatives (@thm:esc-higher). Bounded weak solutions of $-\Delta u = f(u)$ with smooth $f$ are smooth (@prop:esc-semilinear).
- Integrals over two balls measure an exponent (@alg:esc-oscillation), and the method of continuity runs on a computer in steps of a length that does not depend on the grid (@alg:esc-continuation).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $L$ | an elliptic operator of the second order | @sec:esc-interior |
| $\Lambda$ | a bound for the norms of the coefficients of an operator in a Hölder space | @sec:esc-interior |
| $C^{m,\gamma}(\bar U)$ | the functions with m derivatives, those of order m Hölder continuous | @sec:esc-spaces |
| $[u]_\gamma$ | the Hölder seminorm of u with the exponent gamma | @sec:esc-spaces |
| $J(g, E)$ | the integral over E of the squared distance of g to its mean, as J(g, E) | @sec:esc-campanato |
| $J_n(g, E)$ | the least integral over E of the squared distance of g to a multiple of the last unit vector, as J_n(g, E) | @sec:esc-boundary |
| $L_t$ | the operator (1 - t) L_0 + t L_1 between two operators | @sec:esc-continuity |
