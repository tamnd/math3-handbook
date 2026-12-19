---
title: Notes
---

## History

J. Fourier described the elimination of one variable at a time from a system of linear inequalities in 1826 [@fourier1826], and he saw that a linear cost is least at a corner. H. Minkowski studied the cones and polytopes of a lattice [@minkowski1896], and H. Weyl proved in 1935 that a cone given by finitely many generators is given by finitely many inequalities, and conversely [@weyl1935]. L. Kantorovich stated the best use of machines, materials and transport as linear programs in 1939, and he solved them with resolving multipliers, the dual prices [@kantorovich1939]. F. Hitchcock stated the transportation problem in 1941 [@hitchcock1941]. A. Schrijver tells the early history of transport and flows [@schrijver2002].

G. Dantzig proposed the simplex method in 1947, for the planning problems of the United States Air Force, and his book collects the method and its variants [@dantzig1963]. In the same year J. von Neumann told him about duality, from the theory of games that started with the minimax theorem of 1928 [@vonneumann1928a]. D. Gale, H. Kuhn and A. Tucker published the duality theorem in 1951 [@gale1951]. E. Beale found the example that cycles in 1955 [@beale1955], and R. Bland gave the rule of the smallest index in 1977 [@bland1977].

V. Klee and G. Minty showed in 1972 that Dantzig's rule can take $2^n - 1$ pivots [@klee1972]. L. Khachiyan proved in 1979 that the ellipsoid method solves linear programs in polynomial time [@khachiyan1979], and N. Karmarkar gave a polynomial interior point method in 1984 [@karmarkar1984] that is also fast in practice. D. Spielman and S.-H. Teng explained in 2004 why the simplex method is fast on most problems: a small random change of the data makes the expected number of pivots polynomial [@spielman2004].

## Where it goes

Chapter 9 builds interior point methods for linear programs, which follow a central path inside the polyhedron and take a count of steps bounded by a polynomial in the size of the data. It also extends the duality of this chapter to semidefinite programs, where the variable is a positive semidefinite matrix. The volume C7 treats max-flow and min-cut as a pair of dual linear programs, and the volume C3 gives the sparse factorizations that the revised simplex method needs.

## Other books

V. Chvátal [@chvatal1983] gives a clear account of the simplex method, of degeneracy and of the dual, with many applications. D. Bertsimas and J. Tsitsiklis [@bertsimas1997] treat the geometry of polyhedra, the revised simplex method and the complexity of linear programming. G. Dantzig [@dantzig1963] is the source for the method and its history. S. Boyd and L. Vandenberghe [@boyd2004, Chapter 4] place linear programs among the convex problems.
