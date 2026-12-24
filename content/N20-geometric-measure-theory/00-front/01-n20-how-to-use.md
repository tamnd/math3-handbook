---
title: How to use this book
---

Take the four corners of a square with side 2. Two curves can join them in pairs. The two diagonals have the total length $4\sqrt2 = 5.66$, and two opposite sides have the total length 4. So the cross is not the shortest solution. In the plane two shortest curves never cross.

Now go from the plane to $\mathbb{R}^4$. Write its points as pairs $(x, y)$ with $x$ and $y$ in $\mathbb{R}^2$. The points with $|x| = |y| = 1$ form a torus. Which hypersurface with this torus as its boundary has the least volume? One candidate is the cone, the union of all segments from 0 to the torus. It has the volume 18.61, and it is not smooth at 0. Another candidate stays away from 0, and its volume is 18.39. The cone loses again, but only by about 1 percent.

In $\mathbb{R}^8$, with $x$ and $y$ in $\mathbb{R}^4$, the cone wins. No hypersurface with the same boundary has less volume than the cone over the product of these two spheres. This is a theorem of Bombieri, De Giorgi and Giusti from 1969. So a hypersurface of least area in $\mathbb{R}^8$ can have a point where it is not smooth.

Can this happen in $\mathbb{R}^7$? How large can the set of such points be in $\mathbb{R}^{20}$? This book proves the answer. The boundary of a set of least perimeter in $\mathbb{R}^n$ is smooth outside a closed set of dimension at most $n - 8$. For $n \le 7$ it is smooth everywhere. This regularity theorem is the milestone of the book, and the cone in $\mathbb{R}^8$ shows that the number 8 is right. @fig:n20-chapter-graph shows the twelve chapters of the book in four parts and how they depend on each other.

::: figure fig:n20-chapter-graph {fig=n20-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the four parts. The shaded Chapter 12 has the milestone. An arrow from one chapter to another says that the second chapter uses the first. The same holds for chapters from which a path of arrows reaches it. Only the arrows that no other path of arrows gives are drawn. A chapter often needs only a few sections of an earlier one, and the reading paths below take this into account.
:::

## Why read it

To find a surface of least area, we first need a space of surfaces in which a sequence of better and better candidates has a limit. Smooth surfaces do not form such a space. A sequence of smooth surfaces can grow thin tentacles, break into pieces, or fold until two sheets lie on each other. Geometric measure theory describes a surface by a measure or by a linear functional on differential forms. Then limits exist, and a new question comes up: is the limit still a surface?

The answer has two halves, and they are the two halves of this book. The first half studies sets and maps with almost no smoothness. A Lipschitz map has a derivative at almost every point. A set of finite length or area splits into two parts: one part has a tangent plane almost everywhere, and the other part is almost invisible from most directions. The second half finds surfaces of least area and proves that they are smooth outside a small set.

The tools serve in many other places. The coarea formula and sets of finite perimeter are used to remove noise from pictures. The theory of perimeter proves the isoperimetric inequality for all measurable sets. Rectifiable sets and their densities lead to the study of singular integrals, harmonic measure and fractal sets. Min-max theory finds minimal surfaces in curved spaces with varifolds.

When you finish the book, you can:

- compute with Hausdorff measure, and compare a measure with it by densities;
- use the area formula and the coarea formula for Lipschitz maps;
- decide whether a set of finite length or area is rectifiable, and find its tangent planes;
- prove that a set of finite perimeter has a normal at almost every point of its boundary;
- prove the isoperimetric inequality in $\mathbb{R}^n$, and say when it is an equality;
- solve Plateau's problem with integral currents, and prove with a calibration that a surface has least area;
- prove that a surface is smooth from an estimate for its distance to a plane at small scales;
- explain why sets of least perimeter are smooth in $\mathbb{R}^7$ and why this fails in $\mathbb{R}^8$.

## Who this book is for

The book is for students in the first or second year of a graduate program who have finished N11 Elliptic Equations and G4 Manifolds. Adults who study at home can use it too, since every exercise has a solution or a hint. N33 Free Boundary Problems, N34 Minimal Surfaces and Min-Max Theory, N46 Asymptotic Geometric Analysis, N52 Harmonic Measure and Rectifiability, and G44 Minimal Surfaces and Scalar Curvature start from it.

You need these parts of earlier books.

- From N6: the integral in Chapters 4 to 7, the theorem of Radon and Nikodym in Chapter 9, and Vitali's lemma and Lebesgue's theorem in Chapter 10. You also need Radon measures in Chapter 12, and Hausdorff measure and dimension in Chapter 13.
- From N11: weak derivatives and Lipschitz domains in Chapter 1, and the inequalities of Morrey and Poincaré and the compactness theorem in Chapter 2. Chapters 11 and 12 of this book also use Schauder's estimates in Chapter 6 and the eigenvalues of Chapter 8. They use the theorem of De Giorgi, Nash and Moser in Chapter 9, and the minimal surface equation in Chapter 11.
- From G4: embedded submanifolds in Chapter 3, Sard's theorem in Section 4.4, differential forms in Chapter 8, and Stokes's theorem in Chapter 9. The homotopy formula in Section 10.2 is used too.
- From A2: the exterior powers of a vector space in Chapter 12.
- From N7: weak and weak-star convergence in Chapter 7, and distributions in Chapter 12.
- From N9: harmonic functions in Chapter 3, and Rademacher's theorem in Section 9.7.
- From N3: the theorem of Arzelà and Ascoli in Section 10.3.

You do not need Riemannian geometry, the calculus of variations or singular integrals. A course on curves and surfaces such as G3 helps with the pictures, but no proof uses it. Take the test @sec:n20-are-you-ready first. It takes about 60 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem with numbers. Often it is a set that you can draw, such as a disc made of pixels, a Koch curve or three segments that meet at 120 degrees.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. A general statement is first seen on one set. Then come the definitions, the theorems with full proofs, and more examples. A long proof starts with its plan in words. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each chapter gives algorithms with programs in the language Go. Examples are the density of a Cantor measure, the perimeter of a picture, a least surface found by a linear program, and a curve of least cost in a quarter plane. The programs are in the folder `examples/N20` of the source of the book, with tests that check their numbers.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has Hausdorff measure, the covering theorem of Besicovitch and Rademacher's theorem. It has no rectifiable sets, no currents and no sets of finite perimeter, so most theorems of this book still wait for a formal proof. Each chapter has one exercise in Lean. F1, Chapter 12 teaches how to read Lean.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, many of them from the original papers. Every exercise has a solution or a hint at the end of its chapter.

Some theorems are stated without proof, because their proofs need other tools or a book of their own. The theorem of Besicovitch and Federer on projections and Almgren's theorem on surfaces of higher codimension are two of them. The text marks each of them and says where to find its proof, and no proof of this book uses them.

The subject moves fast, and some answers are younger than this book. A result that exists only as a preprint is called a claim here. The text gives its date and a link, and it says that no referee has checked it. No theorem of this book is such a claim, and no proof uses one.

## How to read

Draw first. Every theorem of this book is about sets, and most of its ideas can be seen in the plane. Ask three questions of each theorem.

First, what happens at a small scale? Take a point of the set, enlarge a small ball around it to the unit ball, and let the radius go to 0. This is a blow-up, and it is the main tool of the book. Near a smooth point the limit is a plane. The theorems on regularity say when the converse holds.

Second, where is the null set? Many statements hold "at almost every point", for Lebesgue measure or for a Hausdorff measure. Find an example in which the exceptional set is not empty, and find its dimension.

Third, what survives a limit? In the limits that this book uses, lengths and areas can drop, and they never jump up. This is lower semicontinuity. It gives the existence of a surface of least area. Look for the mass that disappears, and say where it went.

A few sets come back in many chapters. Test each new theorem on them.

- The four-corner Cantor set in the plane. It has positive finite length, and it has no tangent line.
- The Koch curve, which has infinite length and a dimension between 1 and 2.
- The graph of a Lipschitz function, which has a tangent plane at almost every point.
- The union of balls with radii $2^{-j}$ around the points of a dense sequence. Its perimeter is finite, and its topological boundary can have positive volume.
- Three segments that meet at 120 degrees in one point.
- The cone $|x| = |y|$ in $\mathbb{R}^4$ and in $\mathbb{R}^8$.

## Notation

$\mathbb{R}^n$ is the space, $m$ is the dimension of a set in it, and $s$ is a dimension that need not be a whole number. $|E|$ is the Lebesgue measure of a set $E$, and $\omega_n$ is the volume of the unit ball of $\mathbb{R}^n$. $B(x, r)$ is the open ball. "Smooth" means of class $C^\infty$. A hypersurface has the dimension $n - 1$.

$\mathcal{H}^s$ is Hausdorff measure. N6 defined it without a constant in front. This book puts the constant $\omega_s 2^{-s}$ in front, with $\omega_s = \pi^{s/2}/\Gamma(s/2 + 1)$. Then $\mathcal{H}^n$ is Lebesgue measure on $\mathbb{R}^n$, and $\mathcal{H}^m$ of a smooth surface of dimension $m$ is its area. A statement of N6 on null sets or on dimension does not change. A statement with a number in it changes by the factor, and the text says so.

$\mu \llcorner A$ is the restriction of a measure to a set, so $(\mu \llcorner A)(B) = \mu(A \cap B)$. $\Theta^s(\mu, x)$ is the density of a measure at a point. It compares $\mu(B(x, r))$ with $\omega_s r^s$ for small $r$. A star above or below the letter $\Theta$ stands for the upper or the lower density.

$P(E; U)$ is the perimeter of $E$ in the open set $U$, and $P(E)$ is the perimeter in $\mathbb{R}^n$. $\partial^* E$ is the reduced boundary, the part of the boundary where $E$ has a normal. The normal $\nu_E$ points out of $E$. Some books take the inner normal, and then the signs change.

$T$ is a current, $\partial T$ is its boundary, and $\mathbf{M}(T)$ is its mass. $V$ is a varifold, and $\lVert V \rVert$ is its weight. The mean curvature is the sum of the principal curvatures, and not their mean. So the sphere of radius $r$ in $\mathbb{R}^3$ has the mean curvature $2/r$.

A reference such as "N6, Section 13.3" points to a section of N6.

## The four parts

Part I, Chapters 1 to 3, is about measures and maps. Chapter 1 proves that Hausdorff measure agrees with volume, and it has the covering theorem of Besicovitch. Chapter 2 shows that a Lipschitz function has a derivative almost everywhere. Chapter 3 proves two formulas for the area of an image and for the areas of the level sets.

Part II, Chapters 4 and 5, studies sets of whole and of fractional dimension. Chapter 4 finds the sets that have tangent planes almost everywhere. Chapter 5 proves the theorem of Marstrand: if a measure has a positive and finite density of dimension $s$ on a set of positive measure, then $s$ is a whole number.

Part III, Chapters 6 and 7, is about perimeter. Chapter 6 defines the perimeter of any measurable set and proves De Giorgi's structure theorem. Chapter 7 proves the isoperimetric inequality with its case of equality.

Part IV, Chapters 8 to 12, is about surfaces of least area. Chapters 8 and 9 build the theory of currents and solve Plateau's problem. Chapter 10 has varifolds and the theorem of Allard, which finds the smooth part of a surface. Chapter 11 proves that the singular points of a minimizer form a small set. Chapter 12 counts its dimension and proves the milestone.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that its sections use, and the program of @fig:n20-chapter-graph checks this section by section. Chapter 5 names results of Chapters 3 and 4 only to compare with them or in an example, and a path can leave these places out.

- The shortest path to the milestone, which is also the path to N33 Free Boundary Problems: Sections 1.2 to 1.8, 2.2, 2.3, 2.5 to 2.7, 3.2 to 3.6 and 4.2 to 4.5. Then come Sections 6.2 to 6.9, 10.2 to 10.4, 10.6, 10.7, 11.2 to 11.7 and 12.2 to 12.5.
- The path to N34 Minimal Surfaces and Min-Max Theory and to G44 Minimal Surfaces and Scalar Curvature: the same sections, and Chapters 8 and 9.
- The isoperimetric inequality, which is also the path to N46 Asymptotic Geometric Analysis: Sections 1.2 to 1.8, 2.2, 2.3, 2.5 to 2.7, 3.2 to 3.7 and 4.2 to 4.5, and Chapters 6 and 7.
- Dimension and projections, which is also the path to N52 Harmonic Measure and Rectifiability: Chapters 1 to 5.
- Currents and Plateau's problem: Sections 1.2 to 1.8, 2.2, 2.3, 2.5 to 2.7, 3.2 to 3.6, 4.2 to 4.5 and 6.2 to 6.4, and Chapters 8 and 9.
- A course of one semester: Sections 1.1 to 1.8, 2.1 to 2.7, 3.1 to 3.7 and 4.1 to 4.5, Chapter 6, and Sections 7.1 to 7.5.
