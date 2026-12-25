---
title: Summary
---

- For $p = 2$ the integrals of $|D^2 u|^2$ and $(\Delta u)^2$ are equal. For $p = 1$ and $p = \infty$ no constant bounds $\lVert \partial_{12} u \rVert_p$ by $\lVert \Delta u \rVert_p$. The examples are $\Phi$ and $xy \log r$ (@prop:ecz-endpoint).
- The stopping cubes of $f$ at the height $t$ have means between $t$ and $2^n t$, and $|f| \le t$ outside. So $f = g + b$ with a bounded part $g$ and a part $b$ with the mean $0$ on each cube (@lem:ecz-stopping-cubes).
- $T$ maps $-\Delta u$ to $\partial_{ij} u$. It is bounded on $L^2$ by Plancherel's theorem, and functions with the mean $0$ have small images far away (@lem:ecz-cancellation). This gives $|\{ |Tf| > t \}| \le C \lVert f \rVert_1 / t$ (@thm:ecz-weak-bound).
- Interpolation and duality give $\lVert D^2 u \rVert_p \le C \lVert \Delta u \rVert_p$ for $1 < p < \infty$ (@thm:ecz-inequality). The same holds for constant coefficients and in the half-space (@lem:ecz-half-space).
- Freezing works if the leading coefficients are continuous. Inside, $\lVert u \rVert_{W^{2,p}(V)} \le C (\lVert u \rVert_p + \lVert f \rVert_p)$ (@thm:ecz-interior). With a boundary of class $C^2$ and trace $0$ this holds in all of $U$ (@thm:ecz-global). Without continuity uniqueness can fail (@pit:ecz-discontinuous).
- $-\Delta$ is an isomorphism of $W^{2,p}(U) \cap W_0^{1,p}(U)$ onto $L^p(U)$ for a smooth bounded $U$ (@thm:ecz-solvability). A corner with an angle above $\pi$ destroys this.
- $T$ maps bounded functions to functions of bounded mean oscillation (@prop:ecz-bounded-oscillation), and for these a small multiple has an integrable exponential (@lem:ecz-exponential).
- If the mean of $g^q$ on each ball is at most a constant times the power $q$ of the mean of $g$ on the double ball, then $g$ is in $L^{q + \varepsilon}$ (@lem:ecz-gehring). So the gradient of a weak solution is in $L^p$ for some $p > 2$, for all bounded measurable coefficients (@thm:ecz-meyers). In the plane the solutions are Hölder continuous (@cor:ecz-plane).
- On a grid, stopping cubes are a short recursion (@alg:ecz-cubes), and the fast Fourier transform gives all second derivatives from the right side (@alg:ecz-symbol).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $T$ | the operator that takes $f$ to a second derivative of the solution $u$ of $-\Delta u = f$ | @sec:ecz-weak-bound |
| $K$ | the kernel of $T$, a second derivative of the fundamental solution | @sec:ecz-weak-bound |
| $m$ | the multiplier of $T$, a function of the direction of the frequency | @sec:ecz-weak-bound |
| $f_Q$ | the mean of $f$ over the cube $Q$ | @sec:ecz-cubes |
| $\mathbb{R}^n_+$ | the open half-space of the points of $\mathbb{R}^n$ whose last coordinate is positive | @sec:ecz-inequality |
| $\omega$ | the modulus of continuity of the leading coefficients | @sec:ecz-variable |
| $\Lambda$ | a bound for the coefficients of lower order of an operator | @sec:ecz-variable |
| $M$ | a bound for a mean oscillation or the constant of a reverse Hölder inequality | @sec:ecz-oscillation |
