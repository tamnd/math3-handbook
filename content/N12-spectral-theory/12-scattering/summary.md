---
title: Summary
---

- A packet that hits a well splits into a transmitted and a reflected packet, and both move freely in the end (@sec:scat-opening).
- The wave operators $\Omega_\pm$ are strong limits of $e^{itH} e^{-itH_0}$ (@def:scat-wave-operator). They are isometries that carry $H_0$ to $H$, and for $H_0 = -\Delta$ their ranges lie in $\mathcal{H}_{ac}(H)$ (@thm:scat-intertwining).
- Cook's method proves existence from an integrable $\lVert V e^{-itH_0} \varphi \rVert$ (@thm:scat-cook), and the dispersive estimate gives it for $V \in L^2(\mathbb{R}^3)$ (@thm:scat-short-range). The Coulomb potential needs modified wave operators.
- Completeness means $\operatorname{ran} \Omega_\pm = \mathcal{H}_{ac}(H)$ (@def:scat-complete). It holds for trace class perturbations (@thm:scat-kato-rosenblum) and for short range potentials (@thm:scat-agmon-kato-kuroda).
- The scattering operator $S = \Omega_+^* \Omega_-$ commutes with $H_0$ (@prop:scat-commutes).
- In one dimension the Jost solutions define $t(k)$ and $r(k)$ (@def:scat-coefficients), with $|r|^2 + |t|^2 = 1$ (@prop:scat-unitarity). The point interaction, the square well and the reflectionless well $-2 \operatorname{sech}^2 x$ are solved exactly.
- Resonances are the poles of $t$ in the lower half plane (@def:scat-resonance). Near the real axis they give peaks of Breit-Wigner form (@eq:scat-breit-wigner).
- Transfer matrices compute $t$ and $r$ (@alg:scat-transfer), and a parabola fit of $1/|t|^2$ recovers the pole (@alg:scat-breit-wigner).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $H_0$, $H$ | the free operator $-\Delta$ and $H_0 + V$ | @sec:scat-opening |
| $\Omega(t)$ | the operator $e^{itH} e^{-itH_0}$ | @sec:scat-wave-operators |
| $\Omega_\pm$ | the wave operators of $(H, H_0)$ | @sec:scat-wave-operators |
| $\Omega^D_\pm$ | Dollard's modified wave operators | @sec:scat-cook |
| $S$ | the scattering operator $\Omega_+^* \Omega_-$ | @sec:scat-scattering-operator |
| $S(\lambda)$ | the scattering matrix at the energy $\lambda$ | @sec:scat-scattering-operator |
| $f_\pm(x, k)$ | the Jost solutions | @sec:scat-one-dimension |
| $W(f, g)$ | the Wronskian $f g' - f' g$ | @sec:scat-one-dimension |
| $t(k)$, $r(k)$ | the transmission and reflection coefficients | @sec:scat-one-dimension |
| $E_r$, $\Gamma$ | the energy and the width of a resonance | @sec:scat-resonances |
