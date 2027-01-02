---
title: Projective spaces and the Veblen-Young theorem
---

Put three straight poles on the ground so that they lean together at the top. Cut them with two different planes. Each plane gives a triangle, one corner on each pole. Now make each pair of corresponding sides longer until they meet. @fig:vebl-tent shows the three points where they meet. They lie on one line, and you need no computation to see why: this line is where the two planes meet.

::: figure fig:vebl-tent {fig=g25-vebl-tent width=0.9}
The figure of Desargues as a tent. Three poles through $C$ carry the triangles $PQR$ and $P'Q'R'$, which lie in two different planes. The sides $PQ$ and $P'Q'$ lie in one wall of the tent, so they meet, in $X$. In the same way we get $Y$ and $Z$. All three points are in both planes, so they are on the line where the planes meet.
:::

In a plane the theorem of Desargues is an extra axiom, and Moulton's plane shows that it can fail. In space it is free. This has a large consequence. By Chapter 2 the figure of Desargues makes numbers. So each space of dimension at least three that satisfies three short axioms on points and lines must be the space of a vector space. This is the theorem of Veblen and Young, and it is the main result of the chapter.

So a plane without coordinates is a phenomenon of dimension two. It cannot be a part of a larger space.

## Goals

After this chapter you can:

- check the three axioms of a projective space, and say which one fails for the points and lines of affine space;
- compute with the dimensions of subspaces, of their joins and of their meets;
- prove the theorem of Desargues in space, also for two triangles in one plane;
- build the central collineations of a space from those of its planes;
- prove that each projective space of dimension at least three is $\mathbf{P}(V)$ for a vector space $V$ over a division ring;
- split the points of a finite space into disjoint subspaces, and use this to solve a puzzle of 1850.

## Prerequisites

The chapter uses all main results of Chapter 2: Baer's theorem in the form of @cor:dsrg-all, the group of the translations with its kernel (@lem:dsrg-translations, @lem:dsrg-kernel), and the coordinates of a Desarguesian plane (@thm:dsrg-coordinates). From Chapter 1 it uses the group of the elations with one axis (@thm:plax-elation-group). From A2 it uses Zorn's lemma (@thm:fld-zorn), and from A5 the fields with $q$ elements (@thm:ffld-existence, @thm:ffld-subfields). A finite [[division-ring|division ring]] is a field (@thm:csa-little-wedderburn).
