---
title: Summary
---

- For a short exact sequence $0 \to \mathcal{F} \to \mathcal{G} \to \mathcal{H} \to 0$ the group $H^1(X, \mathcal{F})$ takes the obstacles to lifting sections of $\mathcal{H}$ to $\mathcal{G}$ (@eq:shfc-two-long).
- On a ringed space there are enough injective modules, and they are flasque. The groups $H^i(X, \mathcal{F})$ of an $\mathcal{O}_X$-module are modules over $\Gamma(X, \mathcal{O}_X)$, and every resolution by flasque modules computes them (@thm:shfc-injectives, @thm:shfc-compare).
- If all layers of a finite filtration have $H^i = 0$ for one fixed $i$, then so has the sheaf (@lem:shfc-filtration). So a scheme with a nilpotent ideal has the same vanishing as the closed subscheme of the ideal (@prop:shfc-thickening).
- The Godement resolution is a flasque resolution that is an exact functor of the sheaf (@prop:shfc-godement). On a Noetherian space it shows that $H^i$ commutes with filtered colimits (@thm:shfc-colimit).
- A sheaf of abelian groups on a Noetherian space of dimension $n$ has $H^i = 0$ for $i > n$ (@thm:shfc-vanishing). The bound is reached (@ex:shfc-sharp).
- The elements of $H^1(X, \mathcal{F})$ are the classes of $\mathcal{F}$-torsors, and the torsor of the lifts of $s$ has the class $\delta(s)$ (@thm:shfc-torsors). For modules they are also the extensions of $\mathcal{O}_X$ by $\mathcal{F}$ (@prop:shfc-ext-one).
- The group $\operatorname{Pic} X$ is $H^1(X, \mathcal{O}_X^\times)$. For a thickening with an ideal $\mathcal{I}$ of square zero $H^1(X, \mathcal{I})$ and $H^2(X, \mathcal{I})$ control the line bundles (@cor:shfc-picard, @prop:shfc-thickening-picard).
- The sheaf $R^if_\ast\mathcal{F}$ comes from the groups $H^i(f^{-1}(V), \mathcal{F})$ (@prop:shfc-direct-image). If it is $0$ for all $i > 0$, then $\mathcal{F}$ and $f_\ast\mathcal{F}$ have the same cohomology (@cor:shfc-leray).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $H^i(X, \mathcal{F})$ | the sheaf cohomology of degree $i$, for modules a module over $\Gamma(X, \mathcal{O}_X)$ | @sec:shfc-modules |
| $j_!\mathcal{F}$ | the extension by zero from an open set | @sec:shfc-modules |
| $x_\ast E$ | the skyscraper sheaf $E$ at the point $x$ | @sec:shfc-modules |
| $\mathcal{C}^n(\mathcal{F})$ | the terms of the Godement resolution, and $\mathcal{C}^0(\mathcal{F})$ is the sheaf of discontinuous sections | @sec:shfc-noetherian |
| $\mathcal{T}_s$ | the torsor of the lifts of a section $s$ | @sec:shfc-torsors |
| $c(\mathcal{T})$ | the class of a torsor in $H^1$ | @sec:shfc-torsors |
| $\mathcal{O}_X^\times$ | the sheaf of the units of $\mathcal{O}_X$ | @sec:shfc-torsors |
| $R^if_\ast\mathcal{F}$ | the higher direct image of degree $i$ | @sec:shfc-direct-images |
