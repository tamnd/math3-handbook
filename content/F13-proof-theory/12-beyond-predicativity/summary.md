---
title: Summary
---

- A monotone operator has a least fixed point. It is the union of the stages, and it is the intersection of all closed sets (@prop:impd-stages). The second view is not predicative.
- $\mathsf{ID}_1$ has a sign for each fixed point of a positive formula. The schema for the accessible part is transfinite induction for all formulas (@def:impd-id1).
- $\psi(\alpha)$ is the first ordinal that one cannot build with $\Omega$, sums, powers of $\omega$, and $\psi(\xi)$ for $\xi < \alpha$ that is built already (@def:impd-psi). It is always countable.
- $\psi$ counts the epsilon numbers, then with each $\Omega$ a value of $\varphi_2$, with each $\Omega^2$ one of $\varphi_3$, and so on. $\psi(\Omega^{\Omega}) = \Gamma_0$ (@thm:impd-psi-values).
- The names form a primitive recursive order (@thm:impd-notation). A program does not need an uncountable ordinal (@alg:impd-compare).
- $\mathsf{ID}_1$ proves transfinite induction up to each ordinal below $\psi(\varepsilon_{\Omega + 1})$, with jumps above $\Omega$ and the accessible part below (@thm:impd-lower).
- It proves no more, since derivations of positive formulas collapse to countable heights (@thm:impd-collapsing and @thm:impd-upper, not proved here).
- $\Pi^1_1\text{-}\mathsf{CA}_0$ has all finite repetitions of such definitions (@thm:impd-pi11, not proved here). It does not prove Friedman's theorem on trees with gaps.
- An ordinal measures one side of a theory. For full second-order arithmetic there are only claims in preprints (@sec:impd-table).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $I^{\alpha}$, $I^{< \alpha}$ | stage $\alpha$, union of the stages below $\alpha$ | @sec:impd-inductive |
| $I_A$, $\mathsf{ID}_1$ | sign of the least fixed point of $A$, theory with these signs | @sec:impd-inductive |
| $\Omega$ | the first uncountable ordinal; as a notation, a sign | @sec:impd-collapsing |
| $C(\alpha)$, $\psi(\alpha)$ | what can be built, and the first ordinal that cannot | @sec:impd-collapsing |
| $D_{\zeta}$ | what $\Omega$ and the ordinals below $\zeta$ give with sums and powers | @sec:impd-collapsing |
| $E_{\gamma}$ | epsilon numbers closed under $\varphi_{1 + \delta}$ for $\delta < \gamma$ | @sec:impd-collapsing |
| $K(a)$ | the outer values of $\psi$ in $a$ | @sec:impd-notation |
| $W$, $M$ | accessible notations below $\Omega$, notations built from them | @sec:impd-lower |
| $\mathcal{H} \vdash^{\alpha}_{\rho} \Gamma$ | derivation controlled by an operator | @sec:impd-upper |
| $\trianglelefteq$ | embedding with the condition on gaps | @sec:impd-pi11 |
