---
title: Notes
---

## History

H. Grassmann published the *Ausdehnungslehre* in 1844 [@grassmann1844]. In it he multiplied points, lines and planes by an outer product that changes sign when the factors change places, and he used it to describe subspaces of any dimension. The book was hard to read and found few readers; Grassmann rewrote it in 1862 with little more success. G. Peano read it and gave in 1888 the first list of axioms for a vector space, in a book on the geometric calculus that followed Grassmann.

J. Plücker described the lines of space by six coordinates in 1865 [@plucker1865]. A line through two points has the $2 \times 2$ minors of the two points, in homogeneous coordinates, as its coordinates, and they satisfy one quadratic equation. F. Klein, his student, studied the quadric of @ex:wedge-klein, and it carries his name. The Cauchy-Binet formula is older: J. Binet and A.-L. Cauchy presented it in 1812, in the same years in which the determinant got its modern form.

É. Cartan built the calculus of differential forms around 1899 on Grassmann's product, and the forms of degree $k$ became fields of alternating $k$-linear forms. W. V. D. Hodge introduced the star in the 1930s in his theory of harmonic integrals on manifolds, where it turns forms of degree $k$ into forms of degree $n - k$. The algebraic definition by a universal property, as in @def:wedge-exterior-power, was fixed by Bourbaki in the 1940s.

## Where it goes

In N2, Chapter 16, the wedge of linear forms gives the differential forms of the calculus of several variables. The determinant of @thm:wedge-det-top is the factor in the change of variables of N2, Chapter 11. On manifolds, in G4, a form of degree $k$ is a field of elements of $\Lambda^k$ of the dual of the tangent space, and the theorem of Stokes connects their integrals. The Hodge star leads there to harmonic forms and to the Laplacian on forms.

The Plücker embedding of @sec:wedge-plucker is the start of the study of Grassmannians in algebraic geometry, and of the Schubert calculus that counts subspaces with given conditions. The exterior algebra over a ring appears in A4 and A6, and so do the symmetric algebra and the polynomial ring. In physics the anticommuting product of the wedge describes fermions, and the Clifford algebras, which deform the exterior algebra by an inner product, describe spin. In computation, @exr:wedge-charpoly connects the compound matrices with the coefficients of the characteristic polynomial, and Chapter 14 explains why numerical methods do not find eigenvalues through these coefficients.

## Other books

S. Roman's *Advanced Linear Algebra* [@roman2008] treats tensor products and the exterior algebra in the spirit of this chapter, with universal properties first. P. Halmos's *Finite-Dimensional Vector Spaces* [@halmos1958] builds the determinant from alternating forms, as @sec:wedge-multilinear does. S. Lang's *Algebra* [@lang2002, Chapter XIX] gives the alternating product of modules. M. Spivak's *Calculus on Manifolds* [@spivak1965, Chapter 4] starts with a short course in multilinear algebra and goes on to forms and Stokes' theorem. H. Flanders's *Differential Forms with Applications to the Physical Sciences* [@flanders1963] shows how the wedge and the star are used in mechanics and electromagnetism. J. Harris's *Algebraic Geometry: A First Course* [@harris1992, Lecture 6] treats Grassmannians and the Plücker relations.
