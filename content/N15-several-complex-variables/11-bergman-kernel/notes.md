---
title: Notes
---

## History

Stefan Bergman began his dissertation in Berlin in 1920, under Richard von Mises. It was about the expansion of harmonic functions in orthogonal functions, and it was published in 1922 [@bergman1922; @sauer2026]. In 1932 he spoke on orthogonal functions for two complex variables, in his examination as a university teacher. In 1933 he lost his post under the new law of the National Socialist government [@sauer2026].

For the second half of the chapter we follow a report of Range [@range2010]. The tangential equations are already in a paper of Wirtinger from 1926. Severi proved an extension theorem for real analytic functions in 1931. Hellmuth Kneser found the extension to one side in 1936, for continuous functions near a strongly pseudoconvex point in $\mathbb{C}^2$. Lewy proved this theorem again twenty years later [@lewy1956], and he did not know the paper of Kneser. A year after that he published the equation without solutions [@lewy1957].

The theorem of Section 11.7 often has the name of Bochner, because of his paper on Hartogs' theorem [@bochner1943]. According to Range this name is an error. Fichera proved the theorem without real analytic data in 1957. Kohn and Rossi studied forms on the boundary of a domain in a complex manifold. They extended smooth CR functions from the boundary to the domain, under a condition on the Levi form [@kohnrossi1965].

Fefferman's theorem on the boundary behavior of the kernel is from 1974 [@fefferman1974]. The later proof of Bell and Ligocka for the maps uses only the regularity of the Bergman projection [@bellligocka1980].

## Where it goes

Chapter 12 uses the kernel with a weight, @prop:berg-weight. An extension theorem with a bound gives estimates of $K_\varphi(z, z)$ from below, and such estimates describe the poles of a plurisubharmonic function.

If a bounded domain has a compact quotient by a discrete group of automorphisms, how much symmetry must it have? For such a domain, if it is given by polynomial inequalities, a preprint of September 24, 2026 claims that it is biholomorphic to a bounded symmetric domain [@openai2026semialgebraic]. A preprint of September 25, 2026 is about a contractible domain of dimension three with a complete Kähler metric. All its real sectional curvatures lie between two negative constants. The preprint claims that this domain is not biholomorphic to a bounded domain [@openai2026pinched]. The two preprints are not refereed.

## Link: partial differential equations

N9 proves the theorem of Cauchy and Kovalevskaya, @thm:pcl-kovalevskaya: with real analytic data a linear equation has local solutions. @thm:berg-lewy shows that "real analytic" cannot be replaced by "smooth". For operators with constant coefficients there is no such obstacle [@malgrange1956].

## Link: Riemannian geometry

The real part of the Bergman metric is a Riemannian metric in the sense of G8, and automorphisms of the domain are isometries. On the ball it is the complex hyperbolic metric. Differential geometry has a second invariant metric, the complete Kähler-Einstein metric. The two agree on the ball. On a smooth bounded pseudoconvex domain of finite type in $\mathbb{C}^2$ they agree up to a factor only if the domain is biholomorphic to the ball [@savalexiao2023].

## Other books

Krantz [@krantz2001] treats the Bergman kernel, invariant metrics and Lewy's equation. Range [@range1986] develops the theory with integral formulas and applies it to the boundary behavior of biholomorphic maps. The extension of CR functions with the $\bar\partial$-equation is also in Hörmander's book [@hormander1990], and his paper of 1965 has estimates for the kernel at the boundary [@hormander1965]. Boas and Straube wrote a survey on the regularity of the Bergman projection at the boundary [@boasstraube1996]. The survey of Merker and Porten is about CR functions on submanifolds of every codimension [@merkerporten2006].

## Lean

Mathlib has Hilbert spaces of functions with a reproducing kernel, `RKHS`, the kernel `RKHS.kernel` and the reproducing formula `RKHS.kerFun_inner` [@mathlib2026]. The orthogonal projection to a closed subspace is `Submodule.starProjection`. We did not find the space $A^2(\Omega)$, the transformation rule, CR functions or Lewy's equation there.
