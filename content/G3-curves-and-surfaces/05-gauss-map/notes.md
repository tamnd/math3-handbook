---
title: Notes
---

## History

Euler began the theory of the curvature of surfaces in his memoir in the Berlin memoirs for 1760, printed in 1767 [@euler1767b]. He cut a surface by the planes through its normal at a point and found that the curvatures of the sections have the form $L + M\cos 2\phi + N\sin 2\phi$. So three sections determine all the others, and the sections of greatest and least curvature are perpendicular. He wrote the radius of a section in terms of the greatest and the least radius, which is @eq:gmap-euler (@exr:gmap-euler1767).

Meusnier read his memoir on the curvature of surfaces to the Paris Academy in February 1776, and it was printed in 1785 [@meusnier1785]. He credits Euler for the normal sections and adds the oblique ones. A section by a plane at the angle $\omega$ to the tangent plane has the radius $R'\sin\omega$, where $R'$ is the radius of the normal section with the same tangent. All these circles lie on one sphere, which is @thm:gmap-meusnier (@exr:gmap-meusnier1785). He also showed that the sphere is the only surface with its two principal radii equal at all points. He found the catenoid and the helicoid as surfaces with opposite equal radii, which Chapter 11 takes up.

Charles Dupin was a student of Monge at the École polytechnique. In his Développements de géométrie of 1813 he introduced the indicatrix, the conic in the tangent plane whose squared radii are the radii of curvature of the normal sections [@dupin1813]. He studied conjugate tangents and found that the sum of their radii of curvature is the same for all pairs (@exr:gmap-dupin1813). The book prints the report of the Institut on it. The report notes that the rulings of the hyperboloid and of the hyperbolic paraboloid are the asymptotes of the indicatrix. It says that Monge called the points with equal radii umbilics. Olinde Rodrigues published the theorem of @thm:gmap-rodrigues in 1815.

Gauss defined the map to the sphere and wrote the second form with the letters $D$, $D'$, $D''$. He found the measure of curvature as the ratio of areas on the sphere and on the surface [@gauss1827]. Chapter 6 starts from this ratio.

## Where it goes

Chapter 6 takes the determinant and the half trace of the shape operator, the Gauss curvature $K = k_1k_2$ and the mean curvature $H = (k_1 + k_2)/2$, and computes them for many surfaces. Chapter 7 shows that the first and the second fundamental form satisfy the equations of Gauss and of Codazzi and Mainardi, and that they determine the surface up to a rigid motion. Gauss's theorem there says that $K$ depends only on the first form, although the principal curvatures do not. Chapter 8 uses the normal curvature to define geodesics, the curves whose acceleration is normal to the surface. Minimal surfaces, with $k_1 + k_2 = 0$ at all points, are the subject of Chapter 11. In higher dimensions the shape operator of a hypersurface is a self-adjoint map of each tangent space, and the spectral theorem gives its principal curvatures in the same way.

## Other books

[@docarmo2016, Sections 3-2 and 3-3] defines the Gauss map, the second fundamental form, the normal curvature and the principal curvatures, and computes them in local coordinates. It includes the lines of curvature, the asymptotic directions, the Dupin indicatrix and the theorem on umbilics. [@pressley2010, Chapters 7 and 8] defines the second fundamental form with the same sign as here, and treats the normal curvature, Euler's theorem, Rodrigues's theorem and the umbilics. Mathlib has self-adjoint linear maps as `LinearMap.IsSymmetric`, with real eigenvalues and an orthonormal basis of eigenvectors, and the eigenvalues of Hermitian matrices as `Matrix.IsHermitian.eigenvalues` [@mathlib2026]. It has no Gauss map or second fundamental form of a surface in $\mathbb{R}^3$.
