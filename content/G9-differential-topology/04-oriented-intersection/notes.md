---
title: Notes
---

## History

Poincaré counted in 1885 the singular points of a field of directions on a closed surface of genus $p$. The nodes and foci minus the saddles are $2 - 2p$ [@poincare1885]. In our words these are the indices $1$ and $-1$. Brouwer defined the degree of a map between manifolds of any dimension [@brouwer1911]. Hopf used it in two papers that stand one after the other in the same volume of the *Mathematische Annalen*. The first one classifies the maps of a closed oriented manifold to the sphere by the degree [@hopf1927c]. The second one proves the theorem on vector fields in each dimension [@hopf1927]. Lefschetz counted the intersections of cycles, and in this way the fixed points of a map, in 1926 [@lefschetz1926].

The integral @eq:oint-gauss is older than all of this. Gauss wrote it into a note with the date 22 January 1833. The note appeared after his death, in the fifth volume of his collected works [@gauss1867]. There he calls it a main task on the border between the geometry of position and the geometry of size to count how two closed curves wind around each other.

The formula of @exr:oint-calugareanu is due to Călugăreanu [@calugareanu1961]. Fuller [@fuller1971] gave the writhe its name and its meaning as a mean value. It is the average, over all directions, of the sum of the signs of the self-crossings that one sees from this direction. He had closed DNA in mind, whose two strands form a ribbon.

## Where it goes

An exercise of Chapter 5 treats the theorem of Poincaré and Hopf for a manifold with boundary and a field that points outward there. Chapter 6 finds functions whose gradients have few zeros, and Chapter 7 cancels two zeros of opposite signs by a change of the function. Chapter 8 replaces the points of @thm:oint-hopf-degree by submanifolds with a frame of the normal bundle, and this gives all homotopy classes of maps to a sphere. Section 8.4 compares the Hopf invariant of G5 with a linking number. Chapter 9 removes two crossings of opposite signs by an isotopy of a submanifold, which needs more than a homotopy.

The proof of @thm:oint-lefschetz-count uses a manifold. The result @thm:lef-lefschetz holds for compact polyhedra but gives only the existence of a fixed point. G11 returns to the Euler number: there it is the integral of a form that is made from the curvature of the bundle. For a surface this is the theorem of Gauss and Bonnet of G3. F3 treats the winding number in the plane with complex integrals. Our @alg:oint-planar-index counts the zeros of a complex polynomial in a rectangle, with multiplicity, and uses exact fractions only.

Mathlib [@mathlib2026] has the circle integral of @exr:oint-lean-index, but no transversality of a map to a submanifold, no intersection numbers, no degree of maps between manifolds and no theorem of Poincaré and Hopf.

## Other books

Guillemin and Pollack [@guillemin1974, Chapter 3] define the oriented number in the same way, with the same rule for the preimage, and lead to the theorems of Lefschetz, Poincaré and Hopf. Milnor [@milnor1965, Sections 5 to 7] is the shortest way to the degree and to the zeros of a field. Bott and Tu [@bott1982, Sections 6 and 11] do the part with differential forms and go on to the Euler class of a bundle.
