---
title: Summary
---

- The residue of $f$ at an isolated singularity $a$ is the coefficient $c_{-1}$ of its Laurent series, and $\oint_{C(a, r)} f \, dz = 2\pi i \operatorname{Res}(f, a)$ (@def:res-residue).
- At a simple pole the residue is $\lim (z - a) f(z)$, and for $f = \frac{g}{h}$ with a simple zero of $h$ it is $\frac{g(a)}{h'(a)}$ (@prop:res-simple-pole). At a pole of order $m$ it comes from $m - 1$ derivatives of $(z - a)^m f$ (@prop:res-higher-pole), or from a short series.
- The residue theorem (@thm:res-residue-theorem): $\oint_\Gamma f \, dz = 2\pi i \sum n(\Gamma, a) \operatorname{Res}(f, a)$. With the residue at $\infty$ (@def:res-residue-infinity), the residues of a rational function add up to $0$ (@thm:res-sphere-sum).
- Integrals of $R(\cos \theta, \sin \theta)$ over a period become integrals over the unit circle (@prop:res-trigonometric).
- For a rational function with $\deg Q \ge \deg P + 2$, the integral over the line is $2\pi i$ times the residues in the upper half plane, since the arc integral tends to $0$ (@prop:res-arc-estimate, @prop:res-rational).
- Jordan's lemma (@thm:res-jordan-lemma) bounds the arc integral of $f(z) e^{iaz}$ by $\frac{\pi}{a} M(R)$, and gives Fourier integrals of rational functions.
- A pole on the line is avoided by a small half circle, which gives $-\pi i$ times its residue when it runs clockwise (@lem:res-small-arc). This proves $\int_0^\infty \frac{\sin x}{x} \, dx = \frac{\pi}{2}$ (@prop:res-dirichlet-integral) and defines principal values (@def:res-principal-value).
- A rectangle moves the Gaussian integral to a parallel line, and gives its Fourier transform (@prop:res-gaussian-fourier).
- The keyhole contour around a branch cut gives $\int_0^\infty \frac{x^{a-1}}{1 + x} \, dx = \frac{\pi}{\sin \pi a}$ (@prop:res-keyhole).
- The function $\pi \cot \pi z$ has the residue $1$ at each integer and is bounded on the squares $C_N$, so $\sum f(n)$ is minus the sum of the residues of $\pi f(z) \cot \pi z$ at the poles of $f$ (@thm:res-series-sum). This gives $\sum \frac{1}{n^2} = \frac{\pi^2}{6}$ (@prop:res-basel).
- A sector of angle $\frac{\pi}{4}$ gives the Fresnel integrals $\sqrt{\pi/8}$ (@prop:res-fresnel).
- A residue can be computed numerically by the trapezoid rule on a small circle, and real integrals can be checked by quadrature (@alg:res-numeric).
