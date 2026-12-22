---
title: Summary
---

- A line cuts the parabola $y = x^2$ in a ring of dimension $2$ over $k$. A tangent line gives $k[x]/(x^2)$, where a function that is not $0$ can have only the value $0$ (@ex:lrs-parabola, @pit:lrs-values).
- A sheaf on a basis that is closed under finite intersections extends to one sheaf, with the same stalks. Morphisms extend too (@thm:lrs-basis).
- Sheaves on the sets of an open cover glue when the isomorphisms on the overlaps satisfy the cocycle condition (@thm:lrs-glue-sheaves). Two sheaves that are isomorphic on each set of a cover need not be isomorphic (@ex:lrs-twisted).
- The support of a section is closed (@prop:lrs-support).
- The stalk of $f^{-1}\mathcal{G}$ at $x$ is $\mathcal{G}_{f(x)}$, so $f^{-1}$ is exact. The direct image $f_\ast$ is left exact, and it is exact for the inclusion of a closed subset (@prop:lrs-exact).
- A locally ringed space is a space with a sheaf of rings whose stalks are local rings. A morphism pulls a function with value $0$ at $f(x)$ back to one with value $0$ at $x$ (@prop:lrs-vanish).
- Locally ringed spaces and their morphisms glue along open sets (@thm:lrs-glue-spaces, @prop:lrs-glue-morphisms).
- The set $X_f$ is the largest open set on which $f$ has an inverse (@prop:lrs-invertible).
- The idempotents of $\Gamma(X, \mathcal{O}_X)$ correspond to the open and closed subsets of $X$ (@prop:lrs-idempotents).
- On a finite space the sections over an open set are the kernel of a matrix (@alg:lrs-sections).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $k[\varepsilon]$ | the ring $k[x]/(x^2)$, where $\varepsilon$ is the class of $x$ | @sec:lrs-opening |
| $\Gamma(U, \mathcal{F})$ | the sections of $\mathcal{F}$ over $U$ | @sec:lrs-basis |
| $s_x$ | the germ of the section $s$ at $x$ | @sec:lrs-basis |
| $\{s, \eta\}$ | the space with a closed point $s$ and an open point $\eta$ | @sec:lrs-basis |
| $\varphi_{ij}$ | an isomorphism from piece $i$ to piece $j$ | @sec:lrs-gluing |
| $\mathcal{T}$ | the twisted form of $\underline{\mathbb{Z}}$ on a circle | @sec:lrs-gluing |
| $\operatorname{supp} s$ | the support of $s$ | @sec:lrs-gluing |
| $\mathcal{O}_X$, $\mathcal{O}_{X,x}$ | the structure sheaf, and its stalk at $x$ | @sec:lrs-ringed |
| $f^\flat$, $f^\flat_x$ | the pullback of a morphism $f$, and its map on stalks | @sec:lrs-ringed |
| $\mathcal{C}_X$ | the sheaf of the continuous real functions | @sec:lrs-ringed |
| $\mathfrak{m}_x$, $\kappa(x)$ | the maximal ideal of $\mathcal{O}_{X,x}$, and the residue field, which holds the values $h(x)$ | @sec:lrs-local |
| $X_f$ | the open set of the points $x$ with $f(x) \ne 0$ | @sec:lrs-values |
| $U_x$ | the smallest open set around $x$ in a finite space | @sec:lrs-computing |
| $r_{xy}$ | the matrix of the restriction from $U_x$ to $U_y$ | @sec:lrs-computing |
