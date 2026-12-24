---
title: Summary
---

- An initial ordinal is an ordinal not equinumerous to a smaller ordinal, and a cardinal is an initial ordinal (@def:crd-initial-ordinal, @def:crd-cardinal). For a set $A$ with a well-order, $|A|$ is the least ordinal equinumerous to $A$, and $|A| \le |B|$ exactly when $A \preceq B$ (@prop:crd-compare).
- Hartogs' theorem gives, for each set $A$, the least ordinal $h(A)$ that does not inject into $A$, with no use of choice (@thm:crd-hartogs). The successor cardinal is $\kappa^+ = h(\kappa)$.
- The alephs are $\omega_0 = \omega$, $\omega_{\alpha + 1} = \omega_\alpha^+$ and $\omega_\lambda = \sup_{\alpha < \lambda} \omega_\alpha$ (@def:crd-aleph). They list each infinite cardinal once, in order (@prop:crd-alephs). The ordinal $\omega_1$ is the set of the countable ordinals.
- The sum and the product of cardinals are the sizes of a disjoint union and of a product (@def:crd-sum, @def:crd-product). They are commutative and associative, and multiplication distributes over addition (@prop:crd-laws). Cantor's pairing function shows $\aleph_0 \cdot \aleph_0 = \aleph_0$ (@alg:crd-cantor-pairing).
- The canonical order lists pairs of ordinals shell by shell (@def:crd-canonical-order, @prop:crd-canonical-order, @alg:crd-canonical-order). On $\omega_\alpha \times \omega_\alpha$ it has type $\omega_\alpha$, so $\kappa \cdot \kappa = \kappa$ for each infinite $\kappa$ (@thm:crd-hessenberg). Hence $\kappa + \lambda = \kappa \cdot \lambda = \max(\kappa, \lambda)$ when one is infinite and both are nonzero (@prop:crd-max).
- The power $\kappa^\lambda$ is the size of the set of functions from $\lambda$ to $\kappa$ (@def:crd-power). It satisfies $\kappa^{\lambda + \mu} = \kappa^\lambda \cdot \kappa^\mu$ and $(\kappa^\lambda)^\mu = \kappa^{\lambda \cdot \mu}$ (@prop:crd-power-laws). $|\mathcal{P}(A)| = 2^{|A|}$, and $\kappa < 2^\kappa$.
- $|\mathbb{R}| = 2^{\aleph_0} = \aleph_0^{\aleph_0} = \mathfrak{c}$, and $|\mathbb{R}^n| = \mathfrak{c}$ (@prop:crd-continuum).
- A union of $|I|$ sets of size at most $\kappa$ has size at most $|I| \cdot \kappa$. The proof chooses an enumeration of each set (@thm:crd-union-bound). The cardinal $\aleph_\omega$ is the union of countably many smaller sets.
- The beth numbers are $\beth_0 = \aleph_0$, $\beth_{\alpha + 1} = 2^{\beth_\alpha}$ and suprema at limits (@def:crd-beth). $|C(\mathbb{R})| = \beth_1$, and $|\mathbb{R}^{\mathbb{R}}| = |\mathcal{P}(\mathbb{R})| = \beth_2$ (@prop:crd-continuous-functions).
- In Mathlib, `Cardinal.mk`, `Cardinal.mul_eq_self`, `Cardinal.add_eq_max`, `Cardinal.cantor`, `Cardinal.aleph`, `Cardinal.beth`, `Cardinal.power_def` and `Cardinal.mk_real` state the facts of this chapter.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\lvert A \rvert$ | the cardinal of a set $A$, the least ordinal equinumerous to $A$ | @sec:crd-cardinals |
| $\omega_\alpha$ | the initial ordinal with index $\alpha$, the $\alpha$-th infinite cardinal as an ordinal | @sec:crd-hartogs |
| $\aleph_\alpha$ | aleph $\alpha$, the infinite cardinal with index $\alpha$ | @sec:crd-hartogs |
| $h(A)$ | the Hartogs number of $A$, the least ordinal that does not inject into $A$ | @sec:crd-hartogs |
| $\kappa^{+}$ | the successor cardinal of $\kappa$, the least cardinal larger than $\kappa$ | @sec:crd-hartogs |
| $\mathfrak{c}$ | the cardinal of the continuum, 2 to the aleph zero | @sec:crd-exponentiation |
| $\beth_\alpha$ | beth $\alpha$, the beth number with index $\alpha$ | @sec:crd-beth |
