---
title: Notes
---

## History

Shortest lines on surfaces came from the survey of the Earth. Johann Bernoulli and Euler had studied them on general surfaces, and Euler had found their differential equations. In 1733 Clairaut read a memoir to the Paris Academy on the line that Cassini had traced perpendicular to the meridian of Paris [@clairaut1733]. He showed that the surveyors' method of sighting from stake to stake keeps each new side in a plane perpendicular to the ground. Such a line is the shortest between its points, and on a surface of revolution it satisfies the relation of @thm:geo-clairaut (@exr:geo-clairaut1733).

Gauss's Disquisitiones of 1827 made the shortest lines a tool for the intrinsic geometry of surfaces [@gauss1827]. In Article 15 he proves that the line through the ends of shortest lines of equal length from a point meets each of them at a right angle, the lemma of @thm:geo-gauss-lemma. In Article 19 he takes these lines and their angle as coordinates, writes the metric as $dp^2 + m^2\,dq^2$, and finds $k = -m_{pp}/m$ (@exr:geo-gauss1827). In Article 20 he integrates this over a triangle of shortest lines, which Chapter 9 continues.

In 1847 Liouville published a proof of the Theorema Egregium in his journal. Bertrand found it too long for teaching, and in 1848 he gave the proof with the circumference of a small geodesic circle [@bertrand1848] (@exr:geo-bertrand1848). In the same volume Diguet computed the length and the area of the circle [@diguet1848], and Puiseux gave a third proof in a letter to Liouville [@puiseux1848]. The formula @eq:geo-liouville of the geodesic curvature in an orthogonal chart is Liouville's. He published it in his notes to the fifth edition of Monge's Application de l'analyse à la géométrie [@liouville1850]. In the same notes Liouville says that he proposed the name geodesic curvature and that Bonnet used it in his memoir in the Journal de l'École Polytechnique. Minding's theorem on surfaces of constant curvature [@minding1839] uses the polar coordinates of @sec:geo-polar-curvature.

The covariant derivative and parallel transport came much later. Christoffel's symbols of 1869 and the absolute differential calculus of Ricci and Levi-Civita in 1900 gave the formulas. In 1917 Levi-Civita saw that they describe the transport of a vector along a curve without turning, for the curved space-time of general relativity. The theorem of Hopf and Rinow, from 1931, settled when shortest curves exist on a complete surface.

## Where it goes

Chapter 9 integrates the geodesic curvature along a closed curve and $K$ over the region inside it. The local theorem of Gauss and Bonnet that results explains the angle by which parallel transport turns a vector, as in @exr:geo-holonomy. Chapter 10 makes the theorem global, and Chapter 12 proves Minding's theorem with @thm:geo-jacobi-polar. In G8 the covariant derivative becomes the Levi-Civita connection of a Riemannian manifold, and the exponential map, the lemma of Gauss and the Jacobi equation hold in any dimension. There the theorem of Hopf and Rinow gives shortest geodesics on complete manifolds. The first variation of energy is the start of the calculus of variations, and the geodesics of a surface are the paths of a free particle on it.

## Other books

[@docarmo2016, Sections 4-4, 4-6 and 4-7] treats parallel transport, the geodesic curvature, geodesics, Clairaut's relation, the exponential map, Minding's theorem and the minimizing properties of geodesics. Its Section 5-3 proves the theorem of Hopf and Rinow. [@pressley2010, Chapter 9] has the geodesic equations, the geodesics of surfaces of revolution, geodesics as shortest paths and geodesic coordinates, with many examples. Mathlib has the derivative of an inner product, which @exr:geo-lean uses, and the theorem of Picard and Lindelöf as `IsPicardLindelof` [@mathlib2026]. It does not define the geodesics of a surface.
