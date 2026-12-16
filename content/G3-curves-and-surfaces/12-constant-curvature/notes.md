---
title: Notes
---

## History

Minding asked in 1839 when two surfaces can be bent onto each other, and he showed that two surfaces with the same constant curvature always can [@minding1839]. His examples of surfaces of revolution with constant negative curvature include the surface of the tractrix, the pseudosphere of this chapter (@exr:ccs-minding-source). He also asked whether a sphere can be bent, and Liebmann answered this in 1899 with the theorem of @sec:ccs-liebmann [@liebmann1899] (@exr:ccs-liebmann-source).

Beltrami showed in 1868 that the plane geometry of Lobachevsky holds on the surfaces of constant negative curvature, with the geodesics in place of the straight lines [@beltrami1868]. He wrote the metric in a disc whose geodesics are chords, found Lobachevsky's angle of parallelism, and found the area $R^2(\pi - \alpha - \beta - \gamma)$ of a triangle (@exr:ccs-beltrami-source). He saw that the pseudosphere carries only a part of this geometry. This gave the first model in which the axiom of parallels fails and the other axioms hold. The half-plane model of @sec:ccs-hyperbolic-plane is a change of coordinates of his disc.

Hilbert proved in 1901 that there is no analytic surface of constant negative curvature in space without singular points [@hilbert1901]. He used the net of asymptotic curves and the bound on the area of its quadrilaterals, as in @sec:ccs-hilbert. In the same paper he gave the proof of Liebmann's theorem by the lemma on $k_1$ and $k_2$ (@exr:ccs-hilbert-source). Chebyshev had studied the nets with opposite sides of the same length in 1878, for the cutting of clothes [@chebyshev1878]. The theorem on surfaces with constant mean curvature has a converse question. Alexandrov proved in 1962 that a compact embedded surface with constant mean curvature is a sphere [@alexandrov1962], and Wente found in 1986 an immersed torus with constant mean curvature [@wente1986]. So the hypothesis $K > 0$ of @thm:ccs-constant-mean cannot be dropped for immersed surfaces.

Efimov extended Hilbert's theorem in 1964 to complete surfaces with $K \le -\delta < 0$ [@efimov1964]. Nash in 1954 [@nash1954] and Kuiper in 1955 [@kuiper1955] showed that the situation changes for maps of class $C^1$, and Borrelli, Jabrane, Lazarus and Thibert drew a $C^1$ flat torus in 2012 [@borrelli2012] (@exr:ccs-flat-torus-source). Bobenko, Hoffmann and Sageman-Furnas built compact Bonnet pairs in 2025 [@bobenko2025].

## Where it goes

The volume on Riemannian geometry proves the theorem of Hopf and Rinow and the theorem of Hadamard and Cartan, which this chapter states, and it treats the spaces of constant curvature in all dimensions. The hyperbolic plane returns in complex analysis as the upper half-plane with the Möbius maps as its isometries, and in the study of Riemann surfaces, where most compact surfaces carry a metric with $K = -1$. The sine-Gordon equation is a classical example of an integrable equation. Its solutions with several kinks, like the one of Kuen's surface in @fig:ccs-sine-gordon, come from each other by transformations of Bäcklund and Bianchi, and they have the same surfaces with $K = -1$ as their geometric side. The corrugations of Nash and Kuiper are the first case of convex integration, a method for differential relations with many solutions.

## Other books

[@docarmo2016, Sections 4-6, 5-2 and 5-11] proves Minding's theorem, Liebmann's theorem and Hilbert's theorem, with the global asymptotic net of @lem:ccs-global-net that this chapter states. [@docarmo2016, Sections 5-3 and 5-6] proves the theorems of Hopf and Rinow and of Hadamard. [@pressley2010, Chapter 11] treats the pseudosphere and the hyperbolic plane, with its geodesics and isometries, with many examples. Mathlib has the upper half-plane as `UpperHalfPlane`, with its hyperbolic distance and the action of $SL(2, \mathbb{R})$ by isometries [@mathlib2026]. It has no surfaces in $\mathbb{R}^3$ with a curvature.
