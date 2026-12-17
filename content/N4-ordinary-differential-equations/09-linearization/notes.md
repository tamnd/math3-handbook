---
title: Notes
---

## History

Henri Poincaré's memoir on the curves defined by a differential equation [@poincare1881a] studies the equation $\frac{dx}{X} = \frac{dy}{Y}$ in the plane through its singular points, the zeros of $X$ and $Y$. He sorts them by the linear terms into the types that he calls cols, nœuds, foyers and centres, our saddles, nodes, foci and centers, and he observes that at a centre the linear terms do not decide, which is the problem of @prop:lzn-center-fails. A. M. Lyapunov's thesis of 1892, the starting point of Chapter 10, proved that the signs of the real parts of the eigenvalues decide the stability when none of them is $0$. The stable manifold theorem goes back to J. Hadamard (1901) and O. Perron (1928), who proved it with the two methods of this chapter: Hadamard by moving graphs with the flow, as in @fig:lzn-graph-transform, and Perron by an integral equation for the bounded solutions, as in the proof of @prop:lzn-planar-saddle.

The theorem of @thm:lzn-hartman-grobman was found independently by D. M. Grobman [@grobman1959] in a short note in the Doklady and by Philip Hartman [@hartman1960]. Hartman proved it first for maps near a fixed point and then for flows, and @exr:lzn-hartman-paper follows his paper. Eberhard Hopf proved the theorem on the birth of periodic orbits in 1942, for systems in any dimension, after planar cases by Poincaré and by A. A. Andronov. His paper is translated, with notes on the later developments, in the book of Marsden and McCracken [@marsden1976].

W. O. Kermack and A. G. McKendrick [@kermack1927] wrote down the SIR model in 1927. Their paper allows rates that depend on the time since infection, and in the case of constant rates it proves the threshold theorem: an epidemic grows only when the density of susceptible people exceeds $\gamma / \beta$, and it then leaves about as many below the threshold as there were above it. They compared the model with the deaths in the plague of Bombay in 1905-06 (@exr:lzn-kermack-paper).

## Where it goes

Chapter 10 replaces the linearization by Lyapunov functions, which handle equilibria such as those of @prop:lzn-center-fails, and estimate the size of the basin of attraction that @thm:lzn-attracting leaves unknown. Chapter 11 draws the phase portraits of planar systems, where the stable and unstable manifolds of the saddles separate the regions with different fates, as in @fig:lzn-competition and @fig:lzn-stable-manifold. Chapter 12 studies periodic orbits, such as those born in a Hopf bifurcation, and their stability. N10 extends hyperbolicity from equilibria to periodic orbits and to invariant sets with chaotic dynamics, where the stable and unstable manifolds of a saddle can cross, and develops bifurcation theory further. The tools of this chapter come from earlier volumes: the Jordan decomposition and the norms near the spectral radius of A2, the Jacobian matrix and the implicit function theorem of N2, and the contraction principle of N3.

## Other books

[@teschl2012, Chapter 9] treats the local behaviour near fixed points. Section 9.1 proves the stability of linear systems, Section 9.2 the stable manifold theorem in $\mathbb{R}^n$ with a Lyapunov-Perron integral equation, as in @prop:lzn-planar-saddle, and Section 9.3 the Hartman-Grobman theorem, with the proof through the time-$1$ map that @exr:lzn-hartman-paper outlines.

Mathlib has the derivative `fderiv` of a map between normed spaces, and the rules for building it, such as `HasFDerivAt.prodMk` for a map with two components, which @exr:lzn-lean uses together with `HasDerivAt.comp_hasFDerivAt` and `Real.hasDerivAt_sin`. It defines flows on topological spaces, `Flow`, and semiconjugacies and factors between them, `Flow.IsSemiconjugacy` and `Flow.IsFactorOf`, of which a conjugacy is the case of a homeomorphism. It has no linearization theorem for equilibria, no Hartman-Grobman theorem and no stable manifold theorem [@mathlib2026].
