---
title: How to use this book
---

Take a square of side 1 and add to it all points at distance at most $r$ from it. The new set is the square, four rectangles of width $r$ along its sides, and four quarters of a disc at its corners. Its area is
$$ 1 + 4r + \pi r^2 . $$
Do the same with a cube of side 1 in space. There is a slab on each of the 6 faces, a quarter of a cylinder at each of the 12 edges, and an eighth of a ball at each of the 8 corners. The volume is
$$ 1 + 6r + 3\pi r^2 + \frac{4\pi}{3} r^3 . $$
In both cases the result is a polynomial in $r$. Its first coefficient is the area or the volume, its second one is the perimeter or the surface, and its last one belongs to the disc or the ball.

Now divide each coefficient by the binomial coefficient of its place. The square gives the numbers $1, 2, \pi$, and the cube gives $1, 2, \pi, \frac{4\pi}{3}$. Look at three neighbours in such a list. The square of the middle number is at least the product of the other two:
$$ 2^2 \ge 1 \cdot \pi , \qquad \pi^2 \ge 2 \cdot \frac{4\pi}{3} . $$
The second line says $9.87 \ge 8.38$. This is not luck. Take any convex body $K$ with interior points in space, and let $c_0, c_1, c_2, c_3$ be its four numbers. Then $c_1^2 \ge c_0 c_2$ and $c_2^2 \ge c_1 c_3$.

What is this good for? Here $c_0$ is the volume $V$, $c_1$ is a third of the surface $S$, and $c_3 = \frac{4\pi}{3}$. The two inequalities give
$$ c_1^4 \ge c_0^2 c_2^2 \ge c_0^2 c_1 c_3 , \qquad \text{so} \qquad S^3 \ge 36 \pi V^2 . $$
For a ball both sides are equal. So of all convex bodies with a given volume the ball has the least surface, and we have it in one line from two inequalities between coefficients.

The inequality $c_j^2 \ge c_{j-1} c_{j+1}$ is a case of the Alexandrov-Fenchel inequality. The general form has $n$ different bodies in $\mathbb{R}^n$ and not only $K$ and a ball. It is the milestone of the book. @fig:g26-chapter-graph shows the way to it and what follows.

::: figure fig:g26-chapter-graph {fig=g26-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the four parts. The shaded Chapters 1 to 7 have sections on the shortest path to the milestone. An arrow from one chapter to another says that the second chapter uses the first. A chapter can also use chapters from which a path of arrows reaches it. Only the arrows that no other path of arrows gives are drawn. Often only a few sections of the earlier chapter are needed. For example, Chapter 7 uses only Section 4.4 of Chapter 4.
:::

## Why read it

A convex set is easy to define: with two points it contains the segment between them. This one condition has strong results. Four discs lie in the plane, and each three of them have a common point. Then all four have one. Now take twenty unit vectors with twenty positive numbers. They are the normals and areas of the facets of a convex polytope as soon as one vector sum is 0 and the vectors span the space. No other polytope has the same list, except its translates.

The method is always the same. You replace a body by a function on the sphere, its support function, which gives the largest value of a linear function on the body. The sum of two bodies becomes the sum of two functions. Volume then behaves like a polynomial, and you can compute with bodies as you compute with numbers.

Some answers go against a first guess. A coin can have the same width in all directions and not be round. A tetrahedron and a cube of the same volume cannot be cut into the same pieces, but each two polygons of the same area can. A body in $\mathbb{R}^{100}$ can be far from a ball, and yet some ellipsoid inside it, made 100 times as large, contains it.

When you finish the book, you can:

- find a common point of many convex sets by looking at a few of them at a time;
- go from a body to its support function and back, and take a limit of bodies;
- change a polytope from a list of points to a list of inequalities;
- count faces with the relations of Euler and of Dehn and Sommerville, and say how many faces a polytope with $n$ vertices can have;
- bound the volume of a sum of bodies from below, and say when the bound is exact;
- compute mixed volumes of boxes, segments and polygons, and read the surface and the mean width from Steiner's formula;
- prove that a sequence of numbers is log-concave, by writing it with mixed volumes;
- prove the isoperimetric inequality in two ways, and find its case of equality;
- find the largest ellipsoid in a body, and test it with contact points;
- find the best centre for a polar body, and bound a volume product from above and, for some bodies, from below;
- build a polytope from the normals and the areas of its facets;
- show that no regular tetrahedron can be cut into pieces that form a cube;
- compute an average over all positions of a body from a few numbers.

## Who this book is for

The book is for graduate students, and for adults who learn on their own. You know linear algebra up to the spectral theorem, compact sets in $\mathbb{R}^n$, and the Lebesgue integral with Fubini's theorem. You have seen the words "convex set" and "convex function". You have not yet added two sets or used a support function.

You need these parts of earlier books.

- From A1 Linear Algebra: Sections 5.7 and 6.3 on dimension and rank, and 7.4, 7.5, 7.7 and 7.8 on determinants. Section 11.2 has Gram determinants. Sections 12.2 to 12.6 and 13.2 are on symmetric matrices and singular values.
- From N1 Calculus: Section 8.7 on convex functions of one variable.
- From N2 Multivariable Calculus: Section 1.5 on hyperplanes, Sections 2.3 and 2.5 on compact sets, and Section 7.7 on convex functions of several variables. Read also Sections 5.5, 6.2, 8.3, 8.5 and 9.2 to 9.4 on derivatives and on extrema with constraints. Section 11.5 has the volume of the ball, and Sections 13.5 and 15.5 have area and volume from the boundary.
- From N3 Real Analysis: Section 8.6 on the Hausdorff distance, and Sections 4.4, 10.1 and 10.3 on compactness in spaces of functions. Sections 3.6 and 14.4 are on the extension of maps and on dense sets of functions.
- From N6 Measure: Sections 3.4 and 3.7 on Lebesgue measure, 6.2, 6.4 and 6.5 on limits of integrals, and 7.3, 7.4 and 7.6 on integrals by slices. Section 8.2 has the inequalities of Hölder and Jensen. Sections 9.3 and 9.5 are on signed measures, and 10.6 and 10.7 on derivatives almost everywhere. Sections 11.1 to 11.5 have changes of variables and the measure on the sphere. Sections 12.3, 12.4, 12.6 and 12.7 are on measures as functionals and on Haar measure. Section 13.3 has Hausdorff measure.

Chapter 1 and the path on polytopes below need no measure theory. The closure of this book also holds G1, F1, F3 and S24. You do not need functional analysis, optimization, differential geometry or algebraic topology. C4 Optimization proves some theorems of Chapters 1 and 3 too, and this book proves them again. Take the test @sec:g26-are-you-ready first. It takes about 60 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a question that the chapter answers, on a polygon, a disc or a cube with small numbers.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. They have the definitions, the theorems with full proofs, and worked examples. You see each theorem first in the plane, on a case that you can draw. A long proof starts with its plan. A box with the name "Pitfall" names an error that is easy to make.
5. Programs. They compute the numbers of the text, such as the facets of a polytope or a mixed volume. They are written in the language Go, in the folder `examples/G26` of the source of the book, with tests that check the numbers.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has convex hulls, the theorems of Carathéodory, Radon and Helly, extreme points and a type of convex bodies. We found no Brunn-Minkowski inequality in it and no mixed volumes. So most theorems from Chapter 5 on still wait for a proof in Mathlib. Each chapter has one exercise in Lean. A box with the name "In Lean" gives a statement as Lean reads it, and you can skip it. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from the original papers. Every exercise has a solution or a hint at the end of its chapter.

The book states some theorems without proof, because their proofs need tools that it does not have. Two examples are the theorem of Steinitz on the graphs of polytopes in space, and the smooth solution of the Minkowski problem by Cheng and Yau. The text marks each of them with the word "stated", names its source, and says that there is no proof here. No result with a full proof rests on a stated theorem.

When the text says that a question is open, it gives a date. A preprint that no referee has read is named with its date, and no proof of the book uses it.

## How to read

Draw first. Most statements of this book hold in $\mathbb{R}^n$, and most of their ideas are visible in the plane. Ask three questions at each theorem.

1. What does it say for two rectangles with parallel sides, and for a triangle and a disc? For two boxes a volume is a product, so you can check each step by hand.
2. Is it proved for polytopes first, or for smooth bodies? Then a limit gives the general case. An inequality passes to the limit. A strict inequality does not, and a case of equality does not either.
3. Does it need interior points? In this book a convex body is a nonempty compact convex set. A segment in space is a convex body of volume 0, and some theorems are false for it. The text says "with interior points" each time that a theorem needs it.

Some bodies come back in many chapters. Test each new theorem on them.

- Segments, triangles, rectangles and regular polygons.
- The disc and the ball, where most inequalities of Chapters 5 to 10 are exact.
- The Reuleaux triangle, which has the same width in all directions and is not a disc.
- The cube $[0, 1]^n$ and its polar partner, the cross-polytope.
- The simplex, the least symmetric body in many problems.
- The permutahedron, with one vertex for each order of $n$ things.
- Cyclic polytopes, which have the largest number of faces for a given number of vertices.

## Notation

The space is $\mathbb{R}^n$ with the inner product $\langle x, y \rangle$ and the norm $|x|$. The letters $K$, $L$ and $M$ are convex bodies, and $\mathcal{K}^n$ is the set of all of them. $P$ and $Q$ are polytopes. In Chapters 3 and 4 the number $d$ is the dimension of a polytope.

$B$ is the closed unit ball at 0, and $S^{n-1}$ is the unit sphere. The volume of $B$ is $\kappa_n$, and the area of the sphere is $\omega_n = n \kappa_n$. The volume of a body is $\operatorname{vol}(K)$. The $k$-dimensional volume of a set in a $k$-dimensional plane is $|A|_k$, always with the index.

$\operatorname{conv} A$, $\operatorname{aff} A$, $\operatorname{lin} A$ and $\operatorname{pos} A$ are the convex, the affine, the linear and the conical hull of a set. $\operatorname{relint} K$ is the relative interior, and $\operatorname{ext} K$ is the set of extreme points.

The support function of $K$ is $h_K(u) = \max_{x \in K} \langle x, u \rangle$, and $F(K, u)$ is the set of the points of $K$ where the maximum occurs. The sum $K + L$ has all points $x + y$ with $x \in K$ and $y \in L$, and $\lambda K$ is a dilate. $d_H$ is the Hausdorff distance.

The mixed volume of $n$ bodies is $V(K_1, \ldots, K_n)$, and $V(K[j], L[n - j])$ repeats $K$ $j$ times and $L$ $n - j$ times. $S_K$ is the surface area measure on the sphere, and $S(K)$ is the surface area. $W_j(K)$ are the quermassintegrals, and $V_j(K)$ are the intrinsic volumes. $K|E$ is the orthogonal projection of $K$ to a subspace $E$, and $u^\perp$ is the hyperplane through 0 with the normal $u$. $K^\circ$ is the polar body.

A reference such as "N6, Section 7.4" points to a section of N6.

## The four parts

Part I, Chapters 1 and 2, has the tools. Chapter 1 proves the theorems of Carathéodory, Radon and Helly and the separation of convex sets, and it writes a compact convex set as the hull of its extreme points. Chapter 2 replaces a body by its support function. It measures the distance of two bodies, and it proves that a bounded sequence of bodies has a convergent subsequence.

Part II, Chapters 3 and 4, is on polytopes. Chapter 3 goes from points to inequalities and back, and it studies what happens when the facets move. Chapter 4 counts faces. Its largest results are the relations of Euler and of Dehn and Sommerville, and the upper bound theorem.

Part III, Chapters 5 to 8, is the center of the book. Chapter 5 proves the Brunn-Minkowski inequality for the volume of a sum. Chapter 6 finds the polynomial behind it, and names its coefficients mixed volumes. Chapter 7 proves the Alexandrov-Fenchel inequality. Chapter 8 returns to the oldest question of the subject, the largest volume with a given surface, and answers it twice.

Part IV, Chapters 9 to 12, has four subjects that use the parts before. Chapter 9 finds the largest ellipsoid in a body. Chapter 10 multiplies the volume of a body by the volume of its polar. Chapter 11 builds a body from the areas of its boundary in each direction. Chapter 12 finds all continuous measures of size that add up when one cuts a body and do not change when it moves.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that the definitions and proofs of its sections use, and the program of @fig:g26-chapter-graph checks this section by section. All sections can use the letters of Section 1.2. The first section of each chapter is its opening question, and it is short, so read it as well.

- The milestone: Sections 1.2, 1.3, 1.6, 1.7, 2.2 to 2.7 and 3.2 to 3.7. Then read Sections 4.2 to 4.4, 5.2 to 5.5, 6.2 to 6.4, 6.7 and 7.2 to 7.5.
- The theorems of Helly and Tverberg: Sections 1.2 to 1.6 and 1.8.
- Polytopes and their faces: Sections 1.2, 1.3, 1.6, 1.7, 3.2 to 3.5 and 4.2 to 4.9.
- The isoperimetric inequality: Sections 1.2, 1.3, 1.6, 1.7, 2.2 to 2.7, 3.2 to 3.4 and 3.6. Then read Sections 5.2 to 5.5, 6.2 to 6.4, 6.6, 6.7 and 8.2 to 8.5.
- John's theorem and volume ratio: Sections 1.2, 1.3, 1.6, 1.7, 2.2 to 2.7, 3.2 to 3.4 and 3.6. Then read Sections 5.2 to 5.5, 6.2 to 6.4, 6.6, 6.7, 8.2 and 9.2 to 9.6.
- Polar bodies: Sections 1.2, 1.3, 1.6, 1.7, 2.2 to 2.7, 3.2 to 3.4 and 3.6. Then read Sections 5.2 to 5.5, 6.2 to 6.4, 6.6, 6.7, 8.2, 8.4, 9.2 and 10.2 to 10.6.
- The Minkowski problem and shadows: Sections 1.2, 1.3, 1.6, 1.7, 2.2 to 2.7, 3.2 to 3.4, 3.6 and 3.8. Then read Sections 5.2 to 5.5, 6.2 to 6.4, 6.6 to 6.8, 8.2 and 11.2 to 11.7.
- Hilbert's third problem: Sections 1.2, 1.3, 1.6, 1.7, 3.2 to 3.4 and 12.3.
- Hadwiger's theorem: Sections 1.2, 1.3, 1.6, 1.7, 2.2 to 2.7, 3.2 to 3.4, 3.6 and 3.8. Then read Sections 5.2 to 5.5, 6.2 to 6.4, 6.7, 11.6 and 12.2 to 12.7.
- A course of one semester: Sections 1.2 to 1.7, 2.2 to 2.7, 3.2 to 3.7 and 4.2 to 4.4. Then read Sections 5.2 to 5.5, 6.2 to 6.4, 6.6, 6.7, 7.2 to 7.5, 8.2 and 8.3.
