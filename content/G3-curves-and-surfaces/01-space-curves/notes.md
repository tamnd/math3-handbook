---
title: Notes
---

## History

Curves in space were called curves of double curvature in the eighteenth century, since they bend away from two planes at once. Michel-Ange Lancret read a memoir on them in 1802, printed in 1806 [@lancret1806]. In it he described the curves whose tangent makes a constant angle with a fixed direction, the generalized helices of @thm:scv-lancret.

The moving frame came half a century later. Jean Frédéric Frenet wrote the derivatives of the cosines of the tangent, the principal normal and the binormal in his thesis of 1847, and published a summary in 1852 [@frenet1852]. Joseph Alfred Serret found the same formulas independently and published them in 1851 [@serret1851] (@exr:scv-frenet-paper, @exr:scv-serret-paper). Frenet's paper also contains the centre of the osculating sphere of @thm:scv-spherical. Joseph Bertrand asked in 1850 which curves share their principal normals with a second curve, and found the linear relation between the curvatures of @exr:scv-bertrand [@bertrand1850].

In these papers the curvature and the torsion fix a curve because the Frenet equations fix the frame step by step. A proof of this needs a theorem on the existence and uniqueness of solutions of differential equations. Émile Picard gave the method of successive approximations in 1890 [@picard1890]. Ernst Lindelöf extended the interval on which it converges in 1894 [@lindelof1894]. Our proof of @thm:scv-linear-ode is theirs, applied to a linear system.

## Where it goes

Chapter 2 stays in the plane, where the curvature has a sign and a closed curve has a rotation index. Chapter 5 measures how a surface bends with the normal curvature of the curves on it. Chapter 7 proves the uniqueness part of a fundamental theorem for surfaces, Bonnet's theorem, the analogue of @thm:scv-fundamental, with the equations of Gauss and Codazzi as the condition on the data. Chapter 8 splits the curvature of a curve on a surface into a geodesic part and a normal part, $\kappa^2 = \kappa_g^2 + \kappa_n^2$, and solves the geodesic equations by the method of @sec:scv-numeric. N4 treats linear systems and their numerical solution in general, and G8 uses moving frames in Riemannian geometry.

## Other books

[@docarmo2016, Sections 1-5 and 1-6] states the fundamental theorem and gives the canonical form, with exercises on Bertrand curves, involutes and spherical curves. [@pressley2010, Chapter 2] treats space curves with many worked examples. [@montiel2009, Chapter 1] treats plane and space curves at a faster pace, for a reader who wants more theorems. Mathlib has the cross product `crossProduct` of vectors `Fin 3 → R` with its identities, and the orthogonal and special orthogonal groups `Matrix.orthogonalGroup` and `Matrix.specialOrthogonalGroup` [@mathlib2026].
