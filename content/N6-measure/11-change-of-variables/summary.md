---
title: Summary
---

- A linear map $T$ of $\mathbb{R}^n$ carries measurable sets to measurable sets, and $m(T(E)) = |\det T| \, m(E)$ (@thm:cvar-linear). The proof splits $T$ into elementary maps. Rotations keep Lebesgue measure (@prop:cvar-rotation).
- For a $C^1$ map $\varphi$, the image of a small cube $Q(x, s)$ has measure at most $(|\det D\varphi(x)| + \varepsilon) s^n$ (@prop:cvar-cube-image).
- Lipschitz maps carry null sets to null sets (@thm:cvar-lipschitz-null). So $C^1$ maps carry null sets and measurable sets to sets of the same kind (@cor:cvar-c1-measurable), and the critical values of a $C^1$ map of $\mathbb{R}^n$ into $\mathbb{R}^n$ form a null set (@thm:cvar-sard).
- For a $C^1$ diffeomorphism $\varphi : U \to V$, $m(\varphi(E)) = \int_E |\det D\varphi| \, dm$, and $\int_V f \, dm = \int_U (f \circ \varphi) |\det D\varphi| \, dm$ for every $f \ge 0$ and every integrable $f$ (@thm:cvar-change-of-variables). The proof differentiates the measure $E \mapsto m(\varphi(E))$ along small cubes, and uses the inverse map for the reverse inequality.
- Counting the grid points in an image approximates its area (@alg:cvar-image-area). For the squaring map on $[0.5, 1.5] \times [0, 1]$ the area is $\frac{17}{3}$ (@ex:cvar-square-map).
- The surface measure on the sphere is $\sigma(A) = n \, m(C_A)$ (@def:cvar-surface-measure). Every Borel $f \ge 0$ satisfies $\int f \, dm = \int_0^\infty \int_{S^{n-1}} f(r\xi) \, d\sigma(\xi) \, r^{n-1} \, dr$, and $\sigma$ is invariant under rotations (@thm:cvar-polar).
- A radial function has $\int f \, dm = n \omega_n \int_0^\infty f_0(r) r^{n-1} \, dr$ (@def:cvar-radial). So $|x|^{-a}$ is integrable near $0$ exactly when $a < n$, and near infinity exactly when $a > n$ (@prop:cvar-power-integrable).
- The Gaussian integral is $\int e^{-|x|^2} \, dm = \pi^{n/2}$ (@prop:cvar-gaussian). The unit ball has the volume $\omega_n = \pi^{n/2} / \Gamma(\frac n2 + 1)$, with $\omega_n = \frac{2\pi}{n} \omega_{n-2}$ (@prop:cvar-ball-volume, @alg:cvar-ball-volume). The volume is largest for $n = 5$ and tends to $0$, and in high dimensions most of the volume lies near the sphere.
- If $X$ has the density $f$, then $\varphi(X)$ has the density $f(\varphi^{-1}(y)) \, |\det D\varphi^{-1}(y)|$ (@prop:cvar-density). The Box-Muller method turns two uniform values into two independent standard normal values (@prop:cvar-box-muller).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\det D\varphi(x)$ | the Jacobian determinant of $\varphi$ at $x$ | @sec:cvar-cubes |
| $Q(x, s)$ | the closed cube with the centre $x$ and the side $s$ | @sec:cvar-cubes |
| $\lVert A \rVert$ | the operator norm of a matrix $A$ | @sec:cvar-cubes |
| $S^{n-1}$ | the unit sphere of $\mathbb{R}^n$ | @sec:cvar-polar |
| $\omega_n$ | the volume of the unit ball of $\mathbb{R}^n$ | @sec:cvar-polar |
| $C_A$ | the cone of the points $r\xi$ with $0 < r < 1$ and $\xi \in A$ | @sec:cvar-polar |
| $\sigma$ | the surface measure on $S^{n-1}$ | @sec:cvar-polar |
| $f_0$ | the profile of a radial function $f$ | @sec:cvar-polar |
