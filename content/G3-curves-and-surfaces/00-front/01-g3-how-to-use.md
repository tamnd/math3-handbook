---
title: How to use this book
---

No flat map of the Earth keeps all distances. Mercator's map keeps angles and stretches Greenland to the size of Africa, and the map of Archimedes keeps areas and squashes the shapes near the poles. Gauss proved in 1827 that every map must fail in some way. A creature that lives on a surface can measure a number at each point, the Gauss curvature. A map that keeps distances keeps this number, and the sphere and the plane have different values. N2 Multivariable Calculus taught you curves and surfaces as maps from intervals and rectangles into space, and how to measure their lengths and areas. This book studies their shape: how a curve bends and twists, and how a surface curves. It asks which properties of a surface its inhabitants can detect, and how the curvature of a closed surface is tied to the number of its holes. It ends with the Gauss-Bonnet theorem: for a compact oriented surface, the integral of the Gauss curvature is $2\pi$ times the Euler characteristic. @fig:g3-chapter-graph shows the twelve chapters and how they depend on each other.

::: figure fig:g3-chapter-graph {fig=g3-front-chapter-graph width=0.95}
The twelve chapters of this book with short titles, colored by part. An arrow from one chapter to another says that the second chapter uses the first directly. The middle row builds the forms of a surface from Chapter 3 to Chapter 6, and the lower row runs from the Theorema Egregium to the global Gauss-Bonnet theorem and the surfaces of constant curvature.
:::

## Why read it

Curvature is the language of shape. Engineers use the curvature of a road and of a rail track to set speeds, and the curvature of a beam to compute its stress. Graphics programs smooth and compress the surfaces of games and films with the curvature of a mesh of triangles. A geodesic is the route of a ship or an aircraft, and the turn of a Foucault pendulum in a day is the integral of a curvature. Soap films are minimal surfaces, and the shapes of cells and of many roofs come from them. In mathematics this book is the first step toward G8 Riemannian Geometry, where the surfaces of this book become manifolds of any dimension. It is also a first step toward general relativity, where gravity is the curvature of space and time.

N2 stated the fundamental theorem of curves in a remark and left the four vertex theorem to a hard exercise. This book proves both in the text. It also proves the isoperimetric inequality (Chapter 2), the Theorema Egregium (Chapter 7) and Hilbert's theorem that no complete surface of constant negative curvature lies in space (Chapter 12).

When you finish the book, you can:

- compute the curvature and the torsion of a curve in any parameter, and rebuild a curve from its curvature and torsion;
- compute the rotation index of a closed plane curve, and prove the theorem of turning tangents, the isoperimetric inequality and the four vertex theorem;
- prove that a level set or a graph is a regular surface, find its tangent planes, and decide whether it is orientable;
- compute the first fundamental form of a surface and with it lengths, angles and areas, and recognize isometries and conformal maps;
- compute the shape operator, the principal curvatures and directions, the Gauss curvature and the mean curvature;
- prove the Theorema Egregium, and compute the Gauss curvature from the first fundamental form only;
- write and solve the equations of geodesics, use Clairaut's relation, and prove that geodesics are locally the shortest curves;
- prove the local and the global Gauss-Bonnet theorems, and use them for geodesic triangles, parallel transport and the zeros of vector fields;
- recognize minimal surfaces, and build them from the Weierstrass-Enneper formulas;
- prove Liebmann's theorem on spheres and Hilbert's theorem on surfaces of constant negative curvature.

## Who this book is for

The book is for students in the second year of university who have finished N2 Multivariable Calculus and A2 Advanced Linear Algebra. It is also for adults who learn on their own and want the geometry that physics, engineering and computer graphics use. You can read it with a group of friends: the pictures and the computations of each section are good to share and to check together.

From N2 you need Chapter 3 on curves, and Chapters 4 to 8 on derivatives, the Hessian matrix and the inverse and implicit function theorems. You also need Chapters 12 and 13 of N2 on line integrals, winding numbers and Green's theorem, and Chapter 14 on parametrized surfaces. From A1 Linear Algebra you need the dot and cross products (Chapter 1), determinants (Chapter 7), orthogonal matrices (Chapter 10) and the spectral theorem for symmetric matrices (Chapter 12). From A2 you need self-adjoint operators (Section 8.6) and bilinear and quadratic forms (Chapter 10). This book does not teach these topics again. Each chapter starts with a short paragraph that recalls the results that it uses, with a reference, and then goes on.

Take the test @sec:g3-are-you-ready first. It takes about 60 minutes. Each answer names the section of N2, A1 or A2 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section starts with a picture of a curve or a surface, computed from a formula, and then gives definitions, theorems with full proofs, and more examples. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Some sections give an algorithm, with a program in the language Go. The programs are in the folder `examples/G3` of the source of the book, with tests that check them. They compute the Frenet frame of a curve, rebuild a curve from its curvature and find the rotation index of a closed curve. They also build meshes of surfaces, compute the principal curvatures and the Gauss curvature, solve the equations of geodesics, and add up the angle defects of a closed mesh.
6. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
7. Notes: the history of the ideas, where they go in later mathematics, and other books.
8. A summary.
9. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from the original papers. Every exercise has a solution or a hint at the end of its chapter.

Boxes with the name "In Lean" stand after many statements of this book. Such a box gives the name of the statement in Lean and the statement as Lean reads it, and you can skip it. Some theorems of the book are also proved in Lean, a computer program that checks every step of a proof, in the Lean library of the series, and each chapter has one exercise in Lean. F1 teaches how to read Lean, from Section 1.6 on. The Lean library Mathlib does not yet have the curvature of a surface, so most theorems of this book have no formal proof yet.

## How to read

Draw the picture. Before you read a proof, draw the curve or the surface of the statement, or let a computer draw it from its formula. Then mark the vectors that the proof uses: the tangent, the normal, the principal directions. Then compute the quantity of the theorem on two examples, a sphere and a saddle, and see what the statement says for them. Most figures of the book are such pictures, and the helix, the sphere, the cylinder, the torus, the saddle and the catenoid appear many times.

Many computations of this book are long, and an error of sign is easy to make. Check each result on the sphere of radius $r$, where every curvature is known. A computer algebra program or the Go programs of the book can check the algebra, but do the first examples by hand.

## Notation

The book uses the notation of N2 for curves. A curve is $\boldsymbol{\alpha}$ or $\boldsymbol{\beta}$, $s$ is the arc length, $\mathbf{T}$, $\mathbf{N}$ and $\mathbf{B}$ are the tangent, the principal normal and the binormal, and $\kappa$ and $\tau$ are the curvature and the torsion. Chapter 2 writes $\kappa_s$ for the signed curvature of a plane curve. A surface is $S$, and a parametrization is $\mathbf{x}\colon U \to S$ with the coordinates $(u, v)$, with the partial derivatives $\mathbf{x}_u$ and $\mathbf{x}_v$. The tangent plane at $p$ is $T_pS$, and the unit normal is $N$. The context keeps the normal of a surface apart from the principal normal $\mathbf{N}$ of a curve.

The new symbols are these. Chapter 4 writes $I$ for the first fundamental form, with the coefficients $E$, $F$ and $G$. Chapter 5 writes $dN_p$ for the differential of the Gauss map, $II$ for the second fundamental form with the coefficients $e$, $f$ and $g$, $k_n$ for the normal curvature, and $k_1 \ge k_2$ for the principal curvatures. Chapter 6 writes $K$ for the Gauss curvature and $H$ for the mean curvature. Chapter 7 writes $\Gamma^k_{ij}$ for the Christoffel symbols. Chapter 8 writes $Dw/dt$ for the covariant derivative of a vector field $w$ along a curve, $\kappa_g$ for the geodesic curvature and $\exp_p$ for the exponential map. Chapter 10 writes $\chi(S)$ for the Euler characteristic and $g$ for the genus, which the context keeps apart from the coefficient $g$ of the second form. A reference such as "N2, Section 3.5" points to a section of N2.

## The four parts

Part I, Chapters 1 and 2, studies curves. Chapter 1 proves that the curvature and the torsion determine a space curve up to a rigid motion. Chapter 2 studies closed plane curves as a whole: their rotation index, the isoperimetric inequality and the four vertex theorem. Part II, Chapters 3 to 6, defines regular surfaces and their tangent planes, and measures lengths and areas on them with the first fundamental form. Then it measures how they bend with the Gauss map, the second fundamental form and the Gauss and mean curvatures. Part III, Chapters 7 to 10, studies the geometry that the inhabitants of a surface can see: the Theorema Egregium, geodesics, parallel transport and the Gauss-Bonnet theorem. It proves the last one first for a small region and then for a whole compact surface. Part IV, Chapters 11 and 12, studies two families of surfaces: minimal surfaces, which soap films make, and the surfaces of constant curvature, with the pseudosphere, the hyperbolic plane and Hilbert's theorem.

## Reading paths

You can read the book in order. The paths below are shorter, and each one leads to a group of later books.

- The core path, for one semester: Chapters 1 and 3 to 10.
- The short path to the milestone: Chapters 3 to 7, Sections 8.1 to 8.3, Section 2.3, and Chapters 9 and 10.
- The plane path, toward G26 Convex Geometry and olympiad geometry: Chapters 1 and 2.
- The path toward G8 Riemannian Geometry: Chapters 3 to 10 and 12.
- The computing path, toward meshes and computer graphics: Sections 1.7, 2.7, 3.7, 6.7, 8.8, 10.7 and 11.6, each after the sections before it in its chapter.
