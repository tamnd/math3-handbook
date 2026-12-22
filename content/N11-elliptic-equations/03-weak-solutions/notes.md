---
title: Notes
---

## History

Hilbert saved Dirichlet's principle around 1900 with long arguments about minimizing sequences [@hilbert1900; @hilbert1904b]. The proofs became short when the space changed. In a complete space of functions with weak derivatives the minimum exists by a theorem on Hilbert spaces, and the question of smoothness becomes a separate question.

For equations without an energy a new tool was needed. Gårding proved in 1953 that the form of an elliptic operator of any even order is coercive up to a multiple of $\lVert u \rVert^2$ [@garding1953]. For order $2$ in divergence form this is the short @lem:ewk-energy. For higher orders the proof uses the Fourier transform and continuous leading coefficients. One year later Lax and Milgram proved their theorem in a paper on parabolic equations [@laxmilgram1954]. It extends the theorem of Riesz and Fréchet to forms that are not symmetric.

Kirchhoff found the correct conditions at the free edge of a plate in 1850 [@kirchhoff1850]. He took them from the energy, as natural boundary conditions. Before him the number of conditions was in dispute.

Courant proposed in 1943 to compute with functions that are linear on triangles, in the last pages of a lecture on variational problems [@courant1943]. His example was the torsion of a hollow shaft. Engineers found the method again in the 1950s for the structures of aircraft, and Clough called it the finite element method in 1960 [@clough1960]. The estimate of part 1 of @thm:ewk-fem is due to Céa [@cea1964].

## Where it goes

Existence is finished here, and the rest of the volume is about the solutions. Chapter 4 shows that $u \in H^2$ if $A$ is Lipschitz and $f \in L^2$. Chapter 5 proves maximum principles, and with them uniqueness for $c \ge 0$ and any bounded $b$. Chapter 8 studies the exceptional numbers of @cor:ewk-spectrum. Chapter 9 shows that weak solutions with bounded measurable coefficients are Hölder continuous. @prop:ewk-stability is used there to pass from smooth coefficients to measurable ones.

Finite elements come back in the volumes on numerical mathematics. The limit of thin layers in @prop:ewk-harmonic-mean is the first case of homogenization, the theory of materials with a fine structure.

## Other books

[@evans2010, Sections 6.1 and 6.2] has the energy estimates, the Lax-Milgram theorem and the Fredholm alternative in nearly the same order. [@gilbargtrudinger2001, Sections 8.1 and 8.2] allows more terms of first order, and proves uniqueness with a maximum principle for weak solutions. [@brezis2011, Sections 8.4 and 9.5] gives many examples of boundary conditions, first in one variable.

Mathlib has the Lax-Milgram theorem as `IsCoercive.continuousLinearEquivOfBilin` [@mathlib2026]. At the time of writing we found no weak solutions on open sets there, because the space $H_0^1(U)$ is missing. The abstract steps, such as the uniqueness from a coercive form, can be stated and proved now, and the solution of @exr:ewk-lean-energy does this.
