---
title: Summary
---

- The formal character $\operatorname{ch} V$ records the weights of $V$ with their multiplicities. It turns direct sums into sums and tensor products into products (@prop:wchf-character-ring), and it determines $V$ up to isomorphism (@prop:wchf-character-determines).
- The Weyl vector $\rho$ is half the sum of the positive roots, and it is the sum of the fundamental weights (@prop:wchf-rho).
- The denominator identity says that $\prod_{\alpha \in \Phi^+} (e^{\alpha/2} - e^{-\alpha/2}) = \sum_{w \in W} \varepsilon(w)e^{w\rho}$ (@prop:wchf-denominator).
- The center of $U(\mathfrak{g})$ acts on a highest weight module by scalars (@prop:wchf-center-scalar). By Harish-Chandra's theorem, $\chi_\lambda = \chi_\mu$ exactly when $\lambda + \rho$ and $\mu + \rho$ are in one orbit of $W$ (@thm:wchf-harish-chandra). We stated this without proof.
- The Casimir element of the Killing form acts as $\lvert\lambda + \rho\rvert^2 - \lvert\rho\rvert^2$ (@prop:wchf-casimir-value).
- Freudenthal's formula gives the multiplicities from the top down (@thm:wchf-freudenthal, @alg:wchf-freudenthal).
- The Weyl character formula is $\operatorname{ch} L(\lambda) = A_{\lambda + \rho}/A_\rho$ (@thm:wchf-character-formula). Its limit is the dimension formula $\dim L(\lambda) = \prod_{\alpha \in \Phi^+} (\lambda + \rho, \alpha)/(\rho, \alpha)$ (@thm:wchf-dimension, @alg:wchf-dimension).
- Kostant's formula writes a multiplicity as an alternating sum of values of $p$ (@prop:wchf-kostant).
- For a tensor product, add the weights of one factor to $\mu + \rho$ and reflect the points into the fundamental chamber with signs (@lem:wchf-tensor, @prop:wchf-tensor-sl3).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbb{Z}[\Lambda]$, $e^\mu$ | the group ring of the weight lattice, and its basis element for the weight $\mu$ | @sec:wchf-characters |
| $\operatorname{ch} V$ | the formal character of the module $V$ | @sec:wchf-characters |
| $m_\lambda(\mu)$ | the multiplicity of the weight $\mu$ in $L(\lambda)$ | @sec:wchf-characters |
| $\rho$ | the Weyl vector, half the sum of the positive roots | @sec:wchf-denominator |
| $\varepsilon(w)$ | the sign of $w$, its determinant on $E$ | @sec:wchf-denominator |
| $A_\nu$ | the alternating sum of the terms $\varepsilon(w) e^{w \nu}$ over the Weyl group | @sec:wchf-denominator |
| $D$ | the Weyl denominator | @sec:wchf-denominator |
| $Z(\mathfrak{g})$ | the center of the enveloping algebra of $\mathfrak{g}$ | @sec:wchf-infinitesimal |
| $\chi_\lambda$ | the infinitesimal character of a highest weight module of highest weight $\lambda$ | @sec:wchf-infinitesimal |
| $\mathcal{E}$ | the ring of the formal sums of $e^\mu$ with weights bounded above | @sec:wchf-character-formula |
