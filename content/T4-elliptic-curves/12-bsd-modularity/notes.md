---
title: Notes
---

## History

Birch and Swinnerton-Dyer ran 2-descent on the EDSAC 2 computer at Cambridge [@birch1963]. In their second paper they set the ranks of the curves $y^2 = x^3 - Dx$ beside the products of @eq:bsdm-partial-product, and stated the conjecture [@birch1965]. Tate recast it in the form of @eq:bsdm-strong, with the group Ш in place of their correction factors.

Taniyama raised the question of modularity in 1955, and Shimura made it precise. Weil linked it to the functional equations of the twists of $L(E, s)$ [@weil1967]. Coates and Wiles proved the first case of the conjecture, for curves with complex multiplication and $L(E, 1) \ne 0$ [@coates1977].

Frey proposed his curve in 1986 [@frey1986]. Serre made the link to modular forms of lower level precise in his conjectures on Galois representations modulo $p$ [@serre1987], and Ribet proved the case that Fermat needs [@ribet1990]. Gross and Zagier proved their formula for the heights of Heegner points [@gross1986], and Kolyvagin bounded Selmer groups with these points [@kolyvagin1988]. Wiles proved modularity for semistable curves, and with it Fermat's last theorem [@wiles1995], with one step done jointly with Taylor [@taylorwiles1995]. Breuil, Conrad, Diamond and Taylor removed the semistable condition in 2001 [@breuil2001]. Bhargava and Shankar bounded the average rank in 2015 [@bhargava2015].

## Other books

[@silverman2009, Appendix C] states the conjecture and the modularity theorem, with references, and [@silverman2009, Chapter VII] treats reduction types and Tamagawa numbers. [@diamond2005] builds modular forms for $\Gamma_0(N)$, the Hecke operators and the Eichler-Shimura construction, and ends with the modularity theorem in its several forms. [@cremona1997] gives the algorithms for conductors, modular symbols and leading coefficients, with tables of curves of small conductor. [@washington2008] and [@husemoller2004] each give an outline of the proof of Fermat's last theorem.

## Links

N5, Chapter 12 gave the Euler product of $\zeta$ and its continuation by the theta function, the model for Section 12.2. N5, Chapter 13 gave the modular group and its fundamental domain, the start of Section 12.4. T1, Chapter 9 stated Fermat's last theorem and proved its case $n = 4$.

In Mathlib [@mathlib2026], `WeierstrassCurve.LSeries` and `WeierstrassCurve.LFunction` are the L-series and L-function of @def:bsdm-l-function. The local factors of @prop:bsdm-local-factor are `WeierstrassCurve.localEulerFactor`. The reduction types are `WeierstrassCurve.HasGoodReduction`, `WeierstrassCurve.HasMultiplicativeReduction` and `WeierstrassCurve.HasAdditiveReduction`. Modular forms and cusp forms are `ModularForm` and `CuspForm`. The case $n = 4$ of @thm:bsdm-flt is `fermatLastTheoremFour`, for the statement `FermatLastTheoremFor`. The conductor, the modularity theorem and the conjecture are not yet in Mathlib.

## Where it goes

T16, T7, T12 and T10 continue the subject, as Section 12.6 describes. T12 also follows the proof of the modularity theorem.
