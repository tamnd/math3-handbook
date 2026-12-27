---
title: Submodular functions
---

A workshop can take three projects. They bring 8, 5 and 4 thousand crowns. But the workshop must first buy machines. Project 1 needs the machines A and B, project 2 needs A, and project 3 needs B and C. The machines cost 6, 4 and 5. Look at each project without the others: the first one loses 2, the second one loses 1, and the third one loses 5. So the owner refuses all three. Was that right? @fig:subm-opening shows the projects and the machines.

::: figure fig:subm-opening {fig=c7-subm-opening width=0.95}
Three projects with their gains on the arcs from $s$, and three machines with their costs on the arcs to $t$. An arc from a project to a machine means "needs". The filled vertices are the best choice, the projects 1 and 2 with the machines A and B. The thick arcs form the cut that belongs to it.
:::

It was not right. The projects 1 and 2 share the machine A. Together they gain 13 and cost 10. The second project that uses a machine gets it for nothing. This is the property that the whole chapter is about: *the more is already there, the less extra it costs to add one thing*. A function on sets with this property is called submodular.

Such functions are everywhere in this volume. The capacity of a cut is one, and the rank of a matroid is another one. For functions on the real line, a slope that only grows makes a function convex, and convex functions have a theory of their smallest values. We shall see that submodular functions are the convex functions among the functions on sets. They can be made small by an algorithm, with a short proof that nothing smaller exists. Making them large is hard, but a greedy choice comes near the optimum.

## Goals

After this chapter you can:

- decide if a function on the subsets of a finite set is submodular;
- find the corners of its base polytope with the greedy algorithm;
- extend a function from the corners of a cube to the whole cube, and say when the extension is convex;
- prove with one vector that no set has a smaller value;
- compute a smallest set from the shortest vector of a polytope;
- find an integer modular function between two functions on sets;
- prove how good the greedy choice of $k$ elements is.

## Prerequisites

From Chapter 2 you need [[linear-program|linear programs]] and their duality (@prop:pldy-duality), faces and corners (@thm:pldy-faces), totally dual integral systems (@def:pldy-tdi), and the theorem on [[separation-problem|separation]] and optimization (@thm:pldy-gls). Chapter 7 gives the [[totally-unimodular-matrix|totally unimodular matrix]] of two chains (@ex:tuni-star-path). Chapter 8 gives the [[matroid-rank-function|rank function of a matroid]] (@def:mati-rank) and the theorem on two matroids (@thm:mati-intersection). From C4 you need [[convex-function-rn|convex functions]], the nearest point of a convex set (@thm:cvxs-projection), and the method of Frank and Wolfe (@prop:gdes-frank-wolfe). From D12 we take the choice of projects by a cut (@prop:flw-project-selection). Section 9.8 uses [[np-hard|NP-hard]] problems.
