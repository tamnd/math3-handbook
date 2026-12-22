---
title: Summary
---

- A module $M$ is flat exactly when $I \otimes_A M \to M$ is injective for every finitely generated ideal $I$ (@thm:flt-ideal-criterion), and exactly when every relation $\sum_i a_i x_i = 0$ in $M$ is trivial (@thm:flt-equational).
- Over a principal ideal domain or a Dedekind domain, flat means torsion-free (@prop:flt-pid, @prop:flt-dedekind). Over $k[x, y]$ the ideal $(x, y)$ is torsion-free and not flat.
- Flatness is local (@prop:flt-local). Direct limits and localizations of flat modules are flat (@prop:flt-limits).
- A finitely generated flat module over a local ring is free (@thm:flt-local-free). For finitely presented modules flat, projective and locally free are the same, and the Fitting ideals read the rank (@prop:flt-projective).
- Flatness is kept by base change and composition (@prop:flt-base-change). A flat map is faithfully flat exactly when it is surjective on spectra (@thm:flt-faithful). Flat local homomorphisms are faithfully flat (@cor:flt-local-faithful).
- Flat maps have going down (@thm:flt-going-down). For Noetherian local rings this gives $\dim B = \dim A + \dim B/\mathfrak{m}B$ (@prop:flt-dimension-formula).
- The $I$-adic completion of a Noetherian ring is flat, and faithfully flat exactly when $I$ lies in the Jacobson radical (@prop:flt-completion).
- The family $xy = t$ is flat over the $t$-line in every characteristic. The blow-up chart $y \mapsto xu$ is not flat, although it is torsion-free (@ex:flt-dimension, @ex:flt-families).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mu_I$ | the map $I \otimes_A M \to M$, $a \otimes m \mapsto am$, for an ideal $I$ | @sec:flt-ideal-criterion |
| $M^+$ | the character module of $M$ | @sec:flt-ideal-criterion |
| $M_{\mathfrak{p}}$ | the localization of $M$ at a prime $\mathfrak{p}$ | @sec:flt-local |
| $\operatorname{Fitt}_j(M)$ | the $j$-th Fitting ideal of $M$, with $\operatorname{Fitt}_{-1}(M) = 0$ | @sec:flt-local |
| $k(\mathfrak{p})$ | the residue field at $\mathfrak{p}$ | @sec:flt-local |
| $\hat{A}$ | the $I$-adic completion of a ring $A$ | @sec:flt-completion |
| $P_{\mathfrak{p}}$ | the Hilbert polynomial of the fibre over a prime $\mathfrak{p}$ | @sec:flt-families |
