---
title: Summary
---

- A signed measure is a countably additive set function with real values, such as $\mu_1 - \mu_2$ or $f \cdot \mu$ for an integrable $f$ (@def:radn-signed). A set is positive when all its measurable subsets have $\nu \ge 0$ (@def:radn-positive-set).
- Each finite signed measure splits the space into a positive set $P$ and a negative set $N$, unique up to null sets (@thm:radn-hahn, @alg:radn-hahn).
- Each finite signed measure is $\nu = \nu^+ - \nu^-$ with $\nu^+ \perp \nu^-$, in exactly one way, and $|\nu| = \nu^+ + \nu^-$ (@thm:radn-jordan, @def:radn-total-variation). For $\nu = f \cdot \mu$ the parts are $f^+ \cdot \mu$ and $f^- \cdot \mu$ (@prop:radn-density-parts). On $\mathbb{R}$ it is the Jordan decomposition of a function of bounded variation (@prop:radn-distribution-jordan).
- $\nu \ll \mu$ when the null sets of $\mu$ are null for $\nu$ (@def:radn-absolutely-continuous). For a finite $\nu$ this is the same as an ε-δ condition (@thm:radn-epsilon-delta).
- If $\mu$ and $\nu$ are σ-finite and $\nu \ll \mu$, then $\nu = g \cdot \mu$, with $g = \frac{d\nu}{d\mu}$ unique almost everywhere (@thm:radn-radon-nikodym, @def:radn-derivative). Von Neumann's proof uses the Riesz representation on $L^2(\mu + \nu)$. Derivatives obey the chain rule (@prop:radn-chain-rule).
- If $\mu$ and $\nu$ are σ-finite, then $\nu = \nu_a + \nu_s$ in exactly one way, with $\nu_a \ll \mu$ and $\nu_s \perp \mu$ (@thm:radn-lebesgue-decomposition). On $\mathbb{R}$ a measure that is finite on bounded sets is $\nu_{ac} + \nu_{sc} + \nu_d$, the sum of an absolutely continuous, a singular continuous and an atomic part (@prop:radn-line-decomposition).
- If $\mu$ is σ-finite on $\mathcal{G}$, then $\mathbb{E}[f \mid \mathcal{G}]$ is the $\mathcal{G}$-measurable function with the same integrals as $f$ on the sets of $\mathcal{G}$ (@def:radn-conditional). It exists as a Radon-Nikodym derivative, and it obeys the tower rule (@thm:radn-conditional-exists, @prop:radn-tower).
- A density of a random variable is the derivative $\frac{d\mu_X}{dm}$, and $\mathbb{E}[Y \mid X]$ comes from the derivative of $B \mapsto \mathbb{E}[Y \mathbf{1}_{\{X \in B\}}]$ with respect to $\mu_X$ (@sec:radn-link-p1).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $f \cdot \mu$ | the signed measure $A \mapsto \int_A f \, d\mu$ | @sec:radn-signed |
| $\nu^+$ | the positive part of a signed measure $\nu$ | @sec:radn-jordan |
| $\nu^-$ | the negative part of a signed measure $\nu$ | @sec:radn-jordan |
| $\lvert \nu \rvert$ | the total variation measure $\nu^+ + \nu^-$ of a signed measure | @sec:radn-jordan |
| $\mu \perp \nu$ | the measures are mutually singular | @sec:radn-jordan |
| $\nu \ll \mu$ | the measure $\nu$ is absolutely continuous with respect to $\mu$ | @sec:radn-absolute |
| $\frac{d\nu}{d\mu}$ | the Radon-Nikodym derivative of $\nu$ with respect to $\mu$ | @sec:radn-theorem |
| $\nu_a$ | the absolutely continuous part of $\nu$ in its Lebesgue decomposition | @sec:radn-lebesgue-decomposition |
| $\nu_s$ | the singular part of $\nu$ in its Lebesgue decomposition | @sec:radn-lebesgue-decomposition |
| $\nu_{ac}$ | the absolutely continuous part of a measure on $\mathbb{R}$ | @sec:radn-lebesgue-decomposition |
| $\nu_{sc}$ | the singular continuous part of a measure on $\mathbb{R}$ | @sec:radn-lebesgue-decomposition |
| $\nu_d$ | the atomic part of a measure on $\mathbb{R}$ | @sec:radn-lebesgue-decomposition |
| $\mathbb{E}[f \mid \mathcal{G}]$ | the conditional expectation of $f$ given a σ-algebra | @sec:radn-conditional |
