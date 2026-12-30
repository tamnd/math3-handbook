---
title: How to use this book
---

Eight towns are joined by twelve roads, and all the roads together are 57 km long. A driver wants to start in one town, visit each of the others once, and come home. What is the shortest tour? There are $5040/2 = 2520$ tours, so a patient person can try them all. The best one has the length 38 km. For 30 towns the number of the tours has 31 digits, and no computer can try them all.

Four other questions on the same map look alike. The shortest way between the two towns A and G is 15 km long. The cheapest network of roads that connects all the towns has 31 km. The cheapest way to put the towns in four pairs costs 18 km. And if we put the towns in two groups, at most 48 of the 57 km of road can run between the groups. Each question has finitely many candidates, and each time their number explodes. Yet the first three questions have fast algorithms, and the last one and the tour have none that we know.

There is a second question behind each of them. How do you convince a friend that no tour is shorter than 38 km, without a list of 2520 tours? Draw a circle around each town, with radius 3 around the towns A and F and radius 2 around the six others. Measure along the roads. Then no two circles overlap, since the sum of two radii is never more than the distance of the two towns. Each tour enters and leaves each circle, so its length is at least two times the sum of the radii, which is $2 \cdot 18 = 36$. Now put a moat of width 1 around the circles of C and F together. Each tour crosses this moat at least two times, and that gives at least 2 km more. So each tour has at least 38 km. The nine numbers of this proof are a solution of a linear program, the dual of the program for the tour. Most algorithms in this book find such a proof together with their answer. @fig:c7-chapter-graph shows the twelve chapters of the book in five parts and how they depend on each other.

::: figure fig:c7-chapter-graph {fig=c7-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the five parts. The shaded Chapter 12 has the milestone. An arrow from one chapter to another says that the second chapter uses the first. The same holds for chapters from which a path of arrows reaches it. Only the arrows that no other path of arrows gives are drawn. A chapter often needs only a few sections of an earlier one, and the reading paths below take this into account.
:::

## Why read it

A company has to send each parcel, plan each shift and lay each cable, and each of these is a choice from a finite list that is too long to read. This book treats such choices with one method. Write the candidates as points with coordinates 0 and 1. Take their convex hull, and describe it by linear inequalities. Then a linear program finds the best candidate, and the dual program proves that it is the best.

For some problems the inequalities are few and simple, and the method gives a fast algorithm. For the matchings of a graph there are exponentially many inequalities, and Edmonds showed in 1965 that this does not matter. For the tours of a map nobody knows all the inequalities. Even then a part of them is of use, because the linear program gives a bound, and a good algorithm can be compared with the bound. This is the way to the milestone of the book. The algorithm of Christofides and Serdyukov finds a tour that is at most 3/2 times as long as the shortest one, for each table of distances that obeys the triangle inequality.

When you finish the book, you can:

- write a combinatorial problem as a linear program over a polytope, and prove that its corners have whole coordinates or show a corner that has not;
- read a theorem of the form "the largest equals the smallest" from the dual of a linear program;
- find flows of minimum cost, all the smallest cuts of a network, and a cheapest perfect matching with its proof;
- plan the round of a postman who has to walk through each street, and explain why the tour through all towns is so much harder;
- find a set that is independent in two matroids, and minimize a submodular function;
- round the solution of a linear program or of a semidefinite program, and prove how much you lose;
- build an approximation algorithm that raises prices until enough is paid;
- prove the ratio 3/2 for the tour, and say exactly what is known below 3/2;
- compute a lower bound for a tour, and prove with it that a given tour is the shortest.

## Who this book is for

The book is for students in the first year of a graduate program who have finished C4 Optimization, D3 Graph Theory and D12 Algorithms. Adults who study at home can use it too, since every exercise has a solution or a hint. C32 Semidefinite Programming and Sums of Squares, C33 Integer Programming and C34 Mechanism Design start from it.

You need these parts of earlier books.

- From C4: polyhedra and the lemma of Farkas in Chapter 1, linear programs and the simplex method in Sections 5.1 to 5.5, and their duality in Section 5.6. Chapters 7 and 12 also use Lagrangian duality from Chapter 4 and branch and bound from Section 12.5. Chapter 11 also needs semidefinite programs from Section 9.7.
- From D3 and D1: trees, Euler walks, and the matching theorems of Hall and Kőnig, which are in D1. The algorithms of Kruskal and Dijkstra are in D1, Sections 11.4 and 16.6. The theorem of Menger is in D3, Chapter 1. The formula of Tutte and Berge and the blossoms of Edmonds are in D3, Chapter 2.
- From D12: shortest paths and spanning trees in Chapters 6 and 7, matroids in Section 7.5, dynamic programs in Chapter 8, flows and cuts in Chapter 9, and NP-complete problems in Chapter 11.
- From A1: determinants, and positive semidefinite matrices in Chapter 12.
- From P1: expected values in Sections 4.1 to 4.4. Chapter 11 also uses the normal distribution from Section 6.3.

You do not need measure theory, functional analysis or the theory of complexity beyond D12. The book does not repeat the simplex method, the blossom algorithm without costs, or the algorithms for largest flows. It recalls what they do and names the section that has them. Take the test @sec:c7-are-you-ready first. It takes about 60 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A question with numbers. Often it is a question on the map of the eight towns, or on a graph with five or six vertices that you can draw. The chapter explains the answer.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. A general notion is first seen on a small graph. Then come the definitions, the theorems with full proofs, and more examples. A long proof starts with its plan in words. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each algorithm comes with a proof that it stops, a proof that its answer is correct or close to the best, and a bound on its time. Each chapter has programs in the language Go for its main algorithms. They are in the folder `examples/C7` of the source of the book, with tests that check their numbers.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has matroids, matchings, unimodular matrices and the theorem of Birkhoff. It has no flows, no theory of submodular functions and no approximation algorithms, so many theorems of this book still wait for a formal proof there. Boxes with the name "In Lean" stand after some statements of this book. Such a box gives the name of the statement in Lean and the statement as Lean reads it, and you can skip it. Each chapter has one exercise in Lean. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, many of them from the original papers. Every exercise has a solution or a hint at the end of its chapter.

Some theorems are stated without proof, because their proofs need a book of their own. The hardness results of Chapters 10 to 12 and the lower bounds of Section 6.8 are examples. The text marks each of them and says where to find its proof. A few proofs of this book use such a theorem, mostly for a bound on the time, and each time the text says so. Examples are the theorem on separation in Section 2.8 and the methods for semidefinite programs in Section 11.5.

This subject moves fast, and some results are younger than this book. A result that exists only as a preprint is called a claim here. The text gives its date and a link, and it says that no referee has checked it. No theorem of this book is such a claim, and no proof uses one.

## How to read

Take a pencil and draw the graph. Almost every proof in this book can be seen on a graph with at most eight vertices, and the programs of `examples/C7` let you change the numbers.

Two habits help.

First, ask for the certificate. If an algorithm says that 38 is the best, ask which short table proves it. For a shortest path the table is a number for each town. For a flow it is a cut. For a matching it is a system of circles and moats. If you can check the table by hand, you do not have to trust the program.

Second, ask which numbers a theorem speaks about. The same inequalities have a best solution in fractions and a best solution in whole numbers. If the two agree, the problem is easy, and it is worth knowing why. If they do not agree, their quotient says how much an algorithm that rounds must lose.

A few objects come back in many chapters. Test each new theorem on them.

- The map of the eight towns A to H, with the lengths of its twelve roads.
- The triangle, whose best fractional matching has three edges with the value 1/2.
- The cycle with five vertices, which is far from bipartite and has a good solution in vectors.
- Two triangles joined by three paths, on which the bound for the tour is too small.
- The complete graph with four vertices, with its 16 spanning trees and its 3 perfect matchings.

## Notation

$G = (V, E)$ is a graph with $n$ vertices and $m$ edges, and $D = (V, A)$ is a digraph with the set $A$ of arcs. For a set $U$ of vertices, $\delta(U)$ is the set of the edges with exactly one end in $U$, and $E[U]$ is the set of the edges with both ends in $U$. The arcs that leave $U$ are $\delta^+(U)$, and those that enter $U$ are $\delta^-(U)$. For a vector $x$ with a coordinate for each edge, $x(F)$ is the sum of $x_e$ over the edges $e$ in $F$. The vector $\chi^F$ has the coordinate 1 on $F$ and 0 elsewhere.

Costs are $c$, capacities are $u$ and weights are $w$. D12 writes $c$ for the capacities, so take care when you compare the two books. The primal solution is $x$ and the dual solution is $y$, with $z$ if a second letter is necessary. For a polyhedron $P$, $P_I$ is the convex hull of its points with whole coordinates.

$\nu(G)$ is the largest number of edges of a matching, $\beta(G)$ the smallest number of vertices of a vertex cover and $\alpha(G)$ the largest number of independent vertices. A matroid is $M = (E, \mathcal{I})$ with the rank function $r$, and $M^*$ is its dual. For a submodular function $f$, $B(f)$ is the base polytope and $\hat{f}$ is the extension of Lovász. $X \succeq 0$ says that the symmetric matrix $X$ is positive semidefinite, and $\langle C, X \rangle$ is the sum of the products of the entries.

The ratio of an approximation algorithm is at least 1 for a problem of minimum and at most 1 for a problem of maximum. A reference such as "D12, Section 9.3" points to a section of D12.

## The five parts

Part I, Chapters 1 and 2, has the questions and the common tool. Chapter 1 says what a good algorithm is, what a certificate is, and what we do if a problem is NP-hard. Chapter 2 describes a problem by a polytope and reads theorems from the dual program.

Part II, Chapters 3 and 4, looks at the classical algorithms again. Chapter 3 finds the linear programs behind shortest paths and spanning trees. Chapter 4 adds costs to flows, and it puts all the smallest cuts of a network in one tree.

Part III, Chapters 5 and 6, is about matchings. Chapter 5 has the algorithm of Edmonds for a cheapest perfect matching, and the problem of the postman. Chapter 6 proves that its inequalities describe the matching polytope.

Part IV, Chapters 7 to 9, asks when a linear program has corners with whole coordinates. Chapter 7 has unimodular matrices, and the first cutting planes for the case that fails. Chapter 8 optimizes over one matroid and over the intersection of two. Chapter 9 treats submodular functions, which play the part of convex functions for sets.

Part V, Chapters 10 to 12, accepts an answer that is close to the best one. Chapter 10 rounds linear programs and raises prices. Chapter 11 rounds vectors with a random plane, and its cut is on average more than 87 percent of the largest one. Chapter 12 has the travelling salesman problem and the milestone.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that its sections use, and the program of @fig:c7-chapter-graph checks this section by section.

- The shortest path to the milestone: Sections 1.1 to 1.4, 1.6, 1.7, 2.1 to 2.4, 2.6 and 2.8. Then come Sections 3.5, 4.1, 4.2, 4.7, 4.8, 5.1 to 5.6 and 5.8. Last come Sections 6.1 to 6.3, 6.6 and 12.1 to 12.5.
- Approximation: Sections 1.1 to 1.4, 1.6, 1.7, 2.1 to 2.3, 3.1 to 3.3 and 5.1 to 5.6. Then come Chapters 10 and 11, and Sections 12.1 to 12.3.
- Matchings: Sections 1.1 to 1.4, 1.6 and 1.7, Chapter 2, and Sections 3.5, 4.1, 4.2 and 4.7. Then come Chapters 5 and 6.
- Matroids and submodular functions: Sections 1.1 to 1.4, 1.6, 2.1 to 2.4 and 2.6 to 2.8. Then come Sections 3.5, 4.1, 4.2, 4.7, 7.1, 7.3 and 7.5, and Chapters 8 and 9.
- The path to C32 Semidefinite Programming and Sums of Squares: Sections 1.1 to 1.4 and 1.6, and Chapter 2. Then come Sections 3.5, 5.1 to 5.6, 6.1 to 6.3, 6.8, 10.1 and 10.4, and Chapter 11.
- The path to C33 Integer Programming: Sections 1.1 to 1.4, 1.6 and 1.7, and Chapter 2. Then come Sections 3.5, 4.1, 4.2, 4.7, 4.8, 5.1 to 5.6, 5.8, 5.9, 6.1 to 6.4, 6.6 and 6.7. Last come Chapter 7 and Sections 12.1 to 12.6 and 12.9.
- The path to C34 Mechanism Design: Sections 1.1 to 1.4, 1.6, 2.1 to 2.4 and 2.6 to 2.8. Then come Sections 3.1, 3.2, 3.5, 4.1, 4.2, 4.4, 4.5, 4.7, 5.1 and 5.2. Last come Sections 7.1, 7.3, 7.5, 8.1, 8.2, 8.4 to 8.6 and 8.8, and Chapter 9.
- A course of one semester: the shortest path to the milestone. Add Sections 2.5, 2.7, 7.1 to 7.3, 7.5, 10.1, 10.2 and 11.1 to 11.3.
