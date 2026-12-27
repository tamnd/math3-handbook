---
title: Summary
---

- The flat plate in a stream leads to an equation with a principal value on an interval. It has infinitely many solutions. The condition that the density is finite at the rear edge picks one, and it gives the lift coefficient $2\pi\alpha$ (@ex:siec-plate, @eq:siec-lift).
- On a closed curve the equation $a\varphi + bS\varphi = f$ with constants $a^2 \ne b^2$ has the only solution $\frac{af - bSf}{a^2 - b^2}$, because $S^2 = I$. For $a^2 = b^2$ existence and uniqueness fail infinitely often (@thm:siec-constant).
- The commutator $[a, S] = aS - Sa$ is compact on $L^2(\Gamma)$ for each continuous $a$ (@lem:siec-commutator). So for continuous coefficients with $a^2 \ne b^2$ everywhere, and with a weakly singular kernel $k$, the operator $A = aI + bS + K$ has the regularizer $\frac{1}{a^2 - b^2}(aI - bS)$. It is a Fredholm operator (@thm:siec-fredholm).
- $A\varphi = f$ has a solution exactly when $\int_\Gamma f\psi \, dt = 0$ for each solution $\psi$ of the homogeneous transposed equation. The two null spaces have finite dimensions, and these can be different (@thm:siec-solvability, @ex:siec-solvability). For Hölder data the solutions in $L^2(\Gamma)$ are Hölder continuous (@prop:siec-regularity).
- On the interval $T$ maps $\frac{T_n}{\sqrt{1 - t^2}}$ to $U_{n-1}$ and $\sqrt{1 - t^2} \, U_{n-1}$ to $-T_n$ (@prop:siec-chebyshev). It maps the weighted space $\mathcal{L}$ onto itself, and the null space is spanned by $\frac{1}{\sqrt{1 - t^2}}$ (@thm:siec-finite-hilbert).
- For a Hölder function $f$ exactly one solution of $T\varphi = f$ is bounded at a given end. There is a solution that is bounded at both ends exactly when $\int \frac{f(t)}{\sqrt{1 - t^2}} \, dt = 0$ (@thm:siec-finite-hilbert). For a curved wing this gives the lift by one integral (@eq:siec-wing-lift).
- The logarithmic operator $L$ maps $\frac{T_n}{\sqrt{1 - t^2}}$ to $\frac1n T_n$ for $n \ge 1$ and to $\log 2$ for $n = 0$ (@prop:siec-log-chebyshev). Symm's equation on an interval of length $\ell$ is uniquely solvable exactly when $\ell \ne 4$ (@thm:siec-symm). The capacity of the interval is $\frac\ell4$.
- On a closed curve $S_0$ maps $L^2(\Gamma)$ onto $H^1(\Gamma)$ exactly when the capacity is not 1 (@thm:siec-symm-curve).
- A finite part integral with the kernel $\frac{1}{(t - x)^2}$ is the derivative of a principal value. The operator $N$ maps $\sqrt{1 - t^2} \, U_n$ to $-(n + 1)U_n$, and its equation has exactly one solution that is 0 at the ends (@prop:siec-hypersingular). A crack under a constant pressure opens to an ellipse, and the stress in front of the tip grows like the inverse square root of the distance (@ex:siec-crack).
- Each of the three equations on the interval is solved by a program of a few lines (@alg:siec-airfoil, @alg:siec-symm, @alg:siec-crack).

| Equation | Free constants | Conditions on $f$ |
| --- | --- | --- |
| Closed curve, $a\varphi + bS\varphi = f$ and constants with $a^2 \ne b^2$ | 0 | 0 |
| The same with functions $a$, $b$, and $K$ | $\dim \ker A$ | $\dim \ker A^{\mathsf T}$ |
| Interval, $T\varphi = f$ in $\mathcal{L}$ | 1 | 0 |
| Interval, $T\varphi = f$, bounded at one given end, $f$ Hölder | 0 | 0 |
| Interval, $T\varphi = f$, bounded at both ends, $f$ Hölder | 0 | 1 |
| Interval, $L\varphi = f$ with $\ell \ne 4$, $f$ as in @eq:siec-symm-data | 0 | 0 |
| Interval, $L\varphi = f$ with $\ell = 4$, $f$ as in @eq:siec-symm-data | 1 | 1 |
| Interval, $N\varphi = f$ with $\varphi(\pm 1) = 0$, $f$ Hölder | 0 | 0 |

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\alpha$ | in the wing problem, the angle between the plate and the stream, which has the speed $U$; elsewhere a Hölder exponent | @sec:siec-opening |
| $\gamma(x)$ | the strength of the vortex sheet on the wing | @sec:siec-opening |
| $C_L$ | the lift coefficient | @sec:siec-opening |
| $S$ | the singular Cauchy operator of Chapter 6, with $S^2 = I$ on a closed curve | @sec:siec-constant |
| $\mathcal{H}h$, $M$ | the operator with the kernel $\frac{1}{2\pi}\cot\frac{\sigma - s}{2}$ applied to $h$, and the mean of a function over a period | @sec:siec-constant |
| $[a, S]$ | the commutator $aS - Sa$ | @sec:siec-regularizer |
| $K$, $k$ | an integral operator and its kernel with a weak singularity | @sec:siec-regularizer |
| $A$, $B$ | the operator $aI + bS + K$ and its regularizer | @sec:siec-regularizer |
| $A^{\mathsf T}$ | the transposed operator for the pairing $\int_\Gamma \varphi\psi \, dt$ | @sec:siec-solvability |
| $\theta(t)$ | on a curve, the unit tangent vector at $t$ as a complex number | @sec:siec-regularizer |
| $T$ | the finite Hilbert transform, $\frac1\pi \operatorname{PV} \int_{-1}^1 \frac{\varphi(t)}{t - x} \, dt$ | @sec:siec-interval |
| $T_n$, $U_n$ | the Chebyshev polynomials of the first and of the second kind | @sec:siec-interval |
| $\mathcal{L}$ | the functions with $\int_{-1}^1 \lvert\varphi\rvert^2 \sqrt{1 - t^2} \, dt < \infty$ | @sec:siec-interval |
| $L$ | the logarithmic operator, $-\frac1\pi \int_{-1}^1 \log\lvert x - t\rvert \, \varphi(t) \, dt$ | @sec:siec-logarithm |
| $J$, $h$, $\ell$ | an interval, its half length and its length | @sec:siec-logarithm |
| $S_0$, $c(\Gamma)$ | the logarithmic operator of Chapter 5 on $\Gamma$, and the capacity | @sec:siec-logarithm |
| $H^1(\Gamma)$ | the functions on $\Gamma$ with $\sum (1 + n^2) \lvert \hat f_n \rvert^2 < \infty$ | @sec:siec-logarithm |
| $\operatorname{FP}$ | the finite part of a divergent integral | @sec:siec-hypersingular |
| $\mathcal{D}$ | the functions with $\varphi(\pm 1) = 0$ and $\varphi' \in \mathcal{L}$, with $\varphi'$ locally Hölder continuous | @sec:siec-hypersingular |
| $N$ | the operator $\frac1\pi \operatorname{FP} \int_{-1}^1 \frac{\varphi(t)}{(t - x)^2} \, dt$ | @sec:siec-hypersingular |
| $\delta$, $\sigma$, $p$, $\kappa$ | the opening of the crack, the stress, the pressure and a constant of the material | @sec:siec-hypersingular |
