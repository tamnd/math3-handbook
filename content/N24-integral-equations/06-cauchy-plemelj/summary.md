---
title: Summary
---

- On a closed curve of class $C^2$ the distance $|\tau - t|$ is comparable with the difference of the parameters, and the distance from a point on a normal is comparable with $|\sigma - s| + |\rho|$ (@lem:plem-chord-arc). So the class $C^\alpha(\Gamma)$ can be read from the parameter. An operator with a weakly singular kernel makes bounded functions Hölder continuous (@prop:plem-weak-kernel).
- For $\varphi \in C^\alpha(\Gamma)$ the integral $S\varphi(t) = \frac{1}{\pi i} \operatorname{PV} \int_\Gamma \frac{\varphi(\tau)}{\tau - t} \, d\tau$ exists if the gap is symmetric up to small errors, and $S1 = 1$. If the lengths of the two sides of the gap have a ratio with another limit than 1, an extra term with $\varphi(t)$ appears (@prop:plem-principal-value).
- The Cauchy integral $\Phi = C\varphi$ has limits on $\Gamma$ from both sides, with $\Phi^+ - \Phi^- = \varphi$ and $\Phi^+ + \Phi^- = S\varphi$ (@thm:plem-sokhotski-plemelj). For the proof one subtracts the value of $\varphi$ at the nearest point. The same subtraction makes $\Phi$ computable near $\Gamma$ (@alg:plem-near).
- For $0 < \alpha < 1$ the operator $S$ maps $C^\alpha(\Gamma)$ to itself, and $\Phi$ is Hölder continuous up to $\Gamma$ on each side (@thm:plem-privalov). For $\alpha = 1$ and for continuous functions this is false.
- $\varphi$ is the boundary value of a holomorphic function in $D$ exactly when $S\varphi = \varphi$, and of one outside $\Gamma$ with the limit 0 at $\infty$ exactly when $S\varphi = -\varphi$ (@thm:plem-boundary-values). So $S^2 = I$, and each $\varphi \in C^\alpha(\Gamma)$ with $\alpha < 1$ is a sum $P_+ \varphi + P_- \varphi$ of both kinds in exactly one way.
- $\int_\Gamma (S\varphi) \psi \, d\tau = -\int_\Gamma \varphi \, (S\psi) \, d\tau$ (@prop:plem-pairing).
- The exchange of two principal values adds the term $-\pi^2 \varphi(t, t)$ (@thm:plem-poincare-bertrand).
- On the unit circle $S$ multiplies $e^{ins}$ by 1 for $n \ge 0$ and by $-1$ for $n < 0$. In the parameter its kernel is the Hilbert kernel $\cot \frac{\sigma - s}{2}$ and a constant. On another closed curve of class $C^2$ the kernel changes by a continuous function (@prop:plem-hilbert-kernel). So $S$ is bounded on $L^2(\Gamma)$, and the formulas above hold there (@thm:plem-l2).
- On the line $S = iH$ with the Hilbert transform $H$ (@prop:plem-line). In the sense of integrals against a test function, $\frac{1}{x \mp i0} = \operatorname{PV} \frac1x \pm \pi i \delta$. The imaginary part of the boundary value of a decaying function in the upper half-plane is the Hilbert transform of its real part (@cor:plem-half-plane).
- At an end $a$ of an arc the Cauchy integral grows like $\log |z - a|$ if $\varphi(a) \ne 0$. For a density like $(t - a)^{-\gamma}$ with $0 < \gamma < 1$ it grows like $|z - a|^{-\gamma}$, with known factors on both sides and for the principal value (@prop:plem-ends).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Gamma$, $D$ | a closed curve of class $C^2$ with positive direction, and its inside | @sec:plem-hoelder |
| $\gamma$ | the parametrization of $\Gamma$, with the period $2\pi$ | @sec:plem-hoelder |
| $z_\rho(s)$ | the point $\gamma(s) + i\rho \gamma'(s)$ on the normal; it is in $D$ for small $\rho > 0$ | @sec:plem-hoelder |
| $C^\alpha(\Gamma)$ | the functions on $\Gamma$ with a Hölder condition with the exponent $\alpha$ | @sec:plem-hoelder |
| $S\varphi$ | the singular Cauchy operator, $\frac{1}{\pi i} \operatorname{PV} \int_\Gamma \frac{\varphi(\tau)}{\tau - t} \, d\tau$ | @sec:plem-principal-value |
| $C\varphi$, $\Phi$ | the Cauchy integral of $\varphi$, a function off $\Gamma$ | @sec:plem-jump |
| $\Phi^+$, $\Phi^-$ | the limits of $\Phi$ on $\Gamma$ from the left and from the right | @sec:plem-jump |
| $P_+$, $P_-$ | the projections $\frac12(I + S)$ and $\frac12(I - S)$ | @sec:plem-involution |
| $w(s, \sigma)$ | the difference between the kernel of $\Gamma$ and $\frac12 \cot \frac{\sigma - s}{2}$ | @sec:plem-circle |
| $\frac{1}{x \mp i0}$ | the limit of $\frac{1}{x \mp i\varepsilon}$ in integrals against a test function | @sec:plem-line |
