---
title: Summary
---

- The products $\prod_{p \le X} N_p/p$ grow like $(\log X)^r$, with $r$ the rank (@eq:bsdm-heuristic, @alg:bsdm-ap, @alg:bsdm-partial-product).
- At a bad prime the reduction is split, nonsplit or additive, with $a_p = 1, -1, 0$. The conductor records it (@def:bsdm-conductor).
- The local factors give an Euler product $L(E, s)$ that converges for $\operatorname{Re} s > 3/2$ (@prop:bsdm-local-factor, @def:bsdm-l-function, @prop:bsdm-convergence). It continues with a functional equation of sign $w(E)$ (@thm:bsdm-continuation).
- The analytic rank is the order of the zero at $s = 1$, and $w(E) = (-1)^{r_{\mathrm{an}}}$ (@def:bsdm-analytic-rank). The conjecture says that the rank is $r_{\mathrm{an}}$, and predicts $L^{(r)}(E, 1)/r!$ from Ш, $\Omega_E$, $R_E$, the $c_p$ and the torsion (@eq:bsdm-strong).
- Fast series compute $L^{(r)}(E, 1)/r!$ (@alg:bsdm-l-value). For 37a, $L'(E, 1) = \Omega_E\hat{h}(P)$ to ten digits (@prop:bsdm-37-check).
- Modular forms and cusp forms of weight 2 for $\Gamma_0(N)$ have $q$-expansions (@def:bsdm-modular-form, @def:bsdm-cusp-form). The cusp form of level 11 has the coefficients of $y^2 + y = x^3 - x^2$, checked for $n < 100$ (@prop:bsdm-level-11).
- Every elliptic curve over $\mathbb{Q}$ is modular (@thm:bsdm-modularity). The Frey curve of a solution of $a^p + b^p = c^p$ is semistable with discriminant $16(abc)^{2p}$ (@prop:bsdm-frey-discriminant). With Ribet's theorem this proves Fermat's last theorem (@thm:bsdm-ribet, @thm:bsdm-flt).
- For $r_{\mathrm{an}} \le 1$ the weak form holds and Ш is finite (@thm:bsdm-gross-zagier-kolyvagin). For $r_{\mathrm{an}} \ge 2$ there is no refereed proof in general, as of December 2026.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $N$ | the conductor of an elliptic curve over $\mathbb{Q}$ | @sec:bsdm-l-function |
| $L(E, s)$ | the L-function of an elliptic curve $E$ over $\mathbb{Q}$ | @sec:bsdm-l-function |
| $\Lambda(E, s)$ | the completed L-function $(\sqrt{N}/(2\pi))^s \Gamma(s) L(E, s)$ | @sec:bsdm-l-function |
| $w(E)$ | the root number of $E$, the sign of its functional equation | @sec:bsdm-l-function |
| $r_{\mathrm{an}}$ | the analytic rank, the order of vanishing of $L(E, s)$ at $s = 1$ | @sec:bsdm-conjecture |
| $R_E$ | the regulator of $E$, the determinant of the height pairing on a basis of $E(\mathbb{Q})$ modulo torsion | @sec:bsdm-conjecture |
| $\Gamma_0(N)$ | the congruence subgroup of the matrices in $\mathrm{SL}_2(\mathbb{Z})$ with lower left entry divisible by $N$ | @sec:bsdm-modular |
| $M_2(\Gamma_0(N))$ | the space of the modular forms of weight 2 for $\Gamma_0(N)$ | @sec:bsdm-modular |
| $S_2(\Gamma_0(N))$ | the space of the cusp forms of weight 2 for $\Gamma_0(N)$ | @sec:bsdm-modular |
| $\mathbb{H}$ | the upper half-plane, the complex numbers with positive imaginary part | @sec:bsdm-modular |
| $q$ | the number $e^{2 \pi i \tau}$ | @sec:bsdm-modular |
