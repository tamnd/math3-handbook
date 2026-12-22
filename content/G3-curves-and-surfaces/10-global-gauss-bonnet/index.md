---
title: "Triangulations, the Euler characteristic and the global Gauss-Bonnet theorem"
---

Chapter 6 found the total curvature $\iint K\,dA$ of two surfaces: $4\pi$ for a sphere of any radius, and $0$ for a torus of revolution of any size. Neither number depends on the size or the shape, and the meshes of the last section of that chapter gave the same two numbers to the last digit. This chapter explains why. The local Gauss-Bonnet theorem of Chapter 9 holds for a small region in one chart. Cut a compact surface into small triangles, apply the local theorem to each triangle and add. The geodesic curvatures of the edges cancel, the angles at the vertices add up to multiples of $2\pi$, and what is left is a count of vertices, edges and triangles. @fig:ggb-opening shows the result for three surfaces.

::: figure fig:ggb-opening {fig=g3-ggb-opening width=1.0}
A sphere, a torus and a surface with two holes. Under each surface: its Euler characteristic $\chi$ and its total curvature $\iint K\,dA = 2\pi\chi$. Each surface is drawn in one colour where $K > 0$ and in a second colour where $K < 0$, around the holes. A surface with more holes has more negative curvature.
:::

The count is the Euler characteristic $\chi = V - E + F$. Euler found that it is $2$ for each convex polyhedron. The theorem of Gauss and Bonnet says that $\iint_S K\,dA = 2\pi\chi(S)$ for each compact oriented surface. The left side is geometry: it changes at each point when the surface bends. The right side is topology: it is an integer that does not change at all. So when you dent a sphere, the curvature that the dent removes in one place comes back in another. The same theorem counts the zeros of a vector field on a surface, with their indices, and it holds exactly for a polyhedron, where it is Descartes's theorem on angle defects.

## Goals

After this chapter you can:

- define regular regions and their triangulations, and triangulate the sphere, the torus and the surfaces of higher genus;
- compute the Euler characteristic of a triangulation, prove that a subdivision does not change it, and prove Euler's formula for convex polyhedra;
- state and prove the Gauss-Bonnet theorem for a regular region and for a compact oriented surface, and use it to find total curvatures;
- deduce that the Euler characteristic does not depend on the triangulation, and draw consequences for the sign of the curvature and for closed geodesics;
- relate the genus of a surface to its Euler characteristic, and state the classification of compact orientable surfaces;
- compute the index of an isolated zero of a vector field, and prove the theorem of Poincaré and Hopf and the hairy ball theorem;
- prove the theorem of Descartes and the discrete Gauss-Bonnet theorem, and check them by computer on meshes of genus $0$ to $3$.

## Prerequisites

You need the local Gauss-Bonnet theorem (@thm:lgb-gauss-bonnet) with simple regions (@def:lgb-simple-region), curvilinear polygons (@def:lgb-curvilinear-polygon) and their exterior angles (@def:lgb-exterior-angle) from Chapter 9, and the frame lemma (@lem:lgb-frame). From Chapter 8 you need the covariant derivative along a curve, the geodesic curvature and geodesics. From Chapter 6 you need the Gauss curvature (@def:gcv-gauss-curvature), and the total curvature (@def:gcv-total-curvature) of the sphere and the torus (@prop:gcv-torus-total). You also need the elliptic point of a compact surface (@thm:gcv-compact-elliptic) and the angle defect of a mesh (@def:gcv-angle-defect). From Chapter 3 you need orientable surfaces (@def:rsf-orientable). From N2 you need Green's theorem (@thm:green-general) and the winding number of a plane curve (@def:winding-number).
