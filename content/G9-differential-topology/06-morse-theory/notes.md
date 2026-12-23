---
title: Notes
---

## History

Marston Morse published the inequalities for functions of $n$ variables in 1925 [@morse1925]. His book of 1934 applies the theory to the calculus of variations, with geodesics as critical points [@morse1934]. In these works the statement is about numbers: the critical points of each index are compared with the connectivity numbers of the space.

Reeb found the theorem on two critical points in 1946 [@reeb1946], see also his book on foliations [@reeb1952]. In 1949 Thom assigned a cell to each critical point: the points that flow to it along a gradient [@thom1949]. These are the open descending discs of our text. The attachment of cells up to homotopy, with a function like $F$ in the proof of @thm:mrse-cell, is the form in which Milnor's lectures spread the theory [@milnor1963]. Bott used it on spaces of paths to find the periodicity of the homotopy groups of the classical groups [@bott1959]. In the same year Andreotti and Frankel proved the theorem of Lefschetz with the squared distance [@andreottifrankel1959]. Bott reports that lectures of Thom gave the impulse for this proof [@bott1988].

Smale extended the inequalities to flows that need not come from a function [@smale1960]. His study of the discs, and of the ways in which ascending and descending discs meet, leads to the theorem of Chapter 9. Bott tells this story, up to the work of Witten, in a lecture of 1988 [@bott1988]. Forman moved the theory to cell complexes [@forman1998]. The treatment of one lower star after another in @alg:mrse-discrete-gradient is close to the method of Robins, Wood and Sheppard for digital images [@robinswoodsheppard2011].

## Where it goes

Chapter 7 makes the cells thick. A critical point of index $\lambda$ then attaches a handle $D^\lambda \times D^{n-\lambda}$, and the result is a statement up to diffeomorphism. There the matrix of the boundary map is found from the spheres $S_-(p)$ and $S_+(q)$ in a level. Chapter 9 removes pairs of critical points, and Chapter 10 uses @thm:mrse-reeb for manifolds that are not diffeomorphic to $S^7$.

T17 Topological Data Analysis starts from the sublevel sets of a function too. It follows each homology class from the value at which it appears to the value at which it dies, and this gives more than the numbers of this chapter. For infinitely many dimensions, functions whose critical points have infinite index need another theory. Floer built it on the complex @eq:mrse-flow-complex.

Mathlib [@mathlib2026] has the law of inertia for quadratic forms, Taylor's formula and CW complexes. It has no Morse functions, no gradient-like fields and no Morse inequalities. The solution of @exr:mrse-lean proves the case of one variable.

## Other books

Milnor's Part I [@milnor1963] is the classical source, and Sections 6.4, 6.5 and 6.8 follow its proofs in most points. Matsumoto [@matsumoto2002] goes slowly, with many pictures, and works with handles from the start. Nicolaescu [@nicolaescu2011] treats flows, the complex of flow lines and many functions from geometry. Hirsch [@hirsch1976, Chapter 6] and Kosinski [@kosinski1993] give the theory as a part of differential topology.
