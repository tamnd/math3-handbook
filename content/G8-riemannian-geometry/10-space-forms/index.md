---
title: Spaces of constant curvature
---

Take a solid dodecahedron and glue each face to the opposite face. The opposite pentagon points the other way, so a turn is necessary, and the smallest one is $\frac{1}{10}$ of a full turn (@fig:scc-opening). The gluing puts three edges together at each place. But the dihedral angle of a dodecahedron is $116.565°$, and three of them make $349.7°$. So the corners do not close, and a small gap stays open.

::: figure fig:scc-opening {fig=g8-scc-opening width=1.0}
(a) A regular dodecahedron. The lower face is moved up along the axis and turned by $36°$, so that it fits on the upper face. Its corner $1$ goes to the corner $1'$. (b) The section of three dodecahedra at an edge, with the angles $116.565°$ of $\mathbb{R}^3$. They leave a gap of $10.3°$. In $S^3$ there is a dodecahedron with angles of $120°$, and the gap is closed.
:::

On a sphere the angles are larger. In $S^3$ there is a regular dodecahedron with angles of exactly $120°$. If we glue its faces, the result is a closed manifold of dimension $3$ in which each point has a neighbourhood isometric to a ball of $S^3$. Its curvature is the constant $1$, but it is not the sphere. The sign of $R$ is that of the whole book, $R(X, Y)Z = \nabla_X \nabla_Y Z - \nabla_Y \nabla_X Z - \nabla_{[X, Y]} Z$, so spheres have positive curvature.

The question of this chapter is: which complete manifolds have constant curvature? Section 10.2 turns it into a question on groups. Each such manifold is the quotient of a sphere, of $\mathbb{R}^n$ or of $\mathbb{H}^n$ by a group of isometries. Section 10.3 collects the geometry of these three models. Sections 10.4 and 10.5 look for the groups on spheres, Sections 10.6 and 10.7 for those on $\mathbb{R}^n$. For $\mathbb{H}^n$ there is no list. Section 10.8 builds examples from polygons and polyhedra, and Section 10.9 computes the closed geodesics of one of them.

## Goals

After this chapter you can:

- write a complete manifold of constant curvature as a quotient, and decide when two quotients are isometric;
- solve triangles in the three geometries with one formula;
- rule out finite groups that cannot act freely by isometries on a sphere;
- decide which lens spaces are isometric;
- prove that a compact flat manifold has a flat torus as a finite cover;
- list the compact flat surfaces, and find the point of the upper half plane that belongs to a flat torus;
- check that a gluing of polygons or polyhedra gives a manifold of constant curvature;
- compute lengths of closed geodesics of a hyperbolic surface with exact integers.

## Prerequisites

Chapter 1 of this book: the models, quotients by groups and flat tori. Chapters 3 and 5: rigidity of isometries, fixed point sets, Jacobi fields and local isometries for constant curvature. Chapter 6: local isometries from complete manifolds are coverings. Chapter 7: the theorem of Synge, for comparison. Chapter 8: axes of isometries. From G4: the double cover $SU(2) \to SO(3)$. From G5: coverings, deck transformations, the classification of surfaces and the homology of closed manifolds.
