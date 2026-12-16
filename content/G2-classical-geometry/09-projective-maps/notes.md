---
title: Notes
---

## History

Girard Desargues studied conics as the images of a circle under central projection, in a short treatise of 1639 [@field1987]. Blaise Pascal read it, and in 1640, at the age of sixteen, he printed a one-page essay on conics with the theorem of the hexagon [@pascal1640]. Charles Julien Brianchon proved the dual theorem in 1806 with poles and polars [@brianchon1806]. Jean-Victor Poncelet wrote his treatise on projective properties of figures as a prisoner of war in Russia, and printed it in 1822 [@poncelet1822]. He made central projection and polar reciprocity the main tools of geometry.

August Ferdinand Möbius gave homogeneous coordinates in his barycentric calculus of 1827, and with them the cross ratio and the projective maps of the plane [@mobius1827]. Jakob Steiner built conics from projective pencils in 1832 (@thm:pmap-steiner) [@steiner1832]. Karl Georg Christian von Staudt removed the last metric ideas in 1847: he defined projectivities by harmonic quadruples and built coordinates from incidence only [@staudt1847]. Emil Artin gave the modern account of the fundamental theorem, with semilinear maps over any division ring [@artin1957].

## Where it goes

Chapter 10 builds the hyperbolic plane from a form of signature $(2, 1)$. Chapter 12 puts it inside a conic of $\mathbb{RP}^2$ as the Klein model. There the lines are chords, the isometries are the projective maps that keep the conic, and the distance is half the logarithm of a cross ratio. Chapter 11 uses the cross ratio of four complex numbers, which is the cross ratio of $\mathbf{P}^1(\mathbb{C})$. The projective map of four points of @alg:pmap-four-points is the homography of computer vision, which rectifies photographs and joins them into panoramas.

## Other books

Richter-Gebert treats projective geometry with determinants and cross ratios as the main tools, and gives many proofs by computation of the kind used here [@richtergebert2011]. Stillwell treats projective maps and the cross ratio in a short course on four ways into geometry [@stillwell2005]. Coxeter and Greitzer give the classical theorems with figures in Chapters 3 and 6 [@coxeter1967].

Mathlib has `Projectivization.map`, the map of projective spaces given by an injective semilinear map. The group $\mathrm{PGL}_n(R)$ is `Matrix.ProjGenLinGroup`, and `PGL.mk_smul_mk` gives its action on $\mathbf{P}(K^n)$ for a field $K$. The instance `generalLinearGroup_is_two_pretransitive` says that the action moves any two distinct points to any two. We found no cross ratio, no projective conic and no statement of Pascal's theorem in it [@mathlib2026].
