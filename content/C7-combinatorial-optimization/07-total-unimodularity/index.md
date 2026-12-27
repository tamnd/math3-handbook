---
title: Total unimodularity and integer programs
---

A copy shop is open for eight hours. The owner knows how many people she needs in each hour: 2, 2, 3, 5, 4, 3, 3, 2. She can hire people for six kinds of shifts. Each shift is a block of hours without a break, and each one has its own pay. How many people should she hire for each shift, so that the pay is as small as possible? @fig:tuni-opening shows the shifts and a cheapest plan. It costs 57.

::: figure fig:tuni-opening {fig=c7-tuni-opening width=0.95}
Six shifts as bars over the eight hours of a day. The two columns on the right have the pay of one person and the number of people in a cheapest plan. The two rows at the bottom compare the people needed with the people there.
:::

Nobody can hire half a person, so the answer must consist of whole numbers. A linear program does not know this rule. It may answer with halves and thirds, and in the chapter before this one it did so for six tennis players. But for the shop something else happens. Whatever whole numbers of people the owner needs, the linear program has an optimal plan with whole numbers. Nobody asked it for whole numbers, and yet they come out.

The reason is in the table of zeros and ones that says which shift covers which hour. Each square part of this table has the determinant 0, 1 or $-1$. Such a table is called *totally unimodular*. In this chapter we learn to recognize these tables, and we see that flows, bipartite graphs and orders all have them.

Most problems are not so kind. What can we do when the linear program answers with fractions? Then the whole numbers have to be forced. One way is to round inequalities instead of solutions. Another way is to look for better inequalities by hand, and a third one puts a price on the condition that makes the problem hard. At the end a program combines the first two ways with a search tree.

Section 7.1 has two programs, one with a whole corner and one without. Section 7.2 defines the integer hull and shows that integer programs are hard. Sections 7.3 to 7.5 are about total unimodularity: the theorem of Hoffman and Kruskal, a test with two colors, and the matrices of networks. Section 7.6 rounds inequalities. Section 7.7 finds good inequalities for a knapsack and for independent sets. Section 7.8 has the bound of Lagrange with prices, and Section 7.9 puts cuts into a branching tree.

## Goals

After this chapter you can:

- decide for a small matrix if it is totally unimodular, with determinants or with two colors;
- explain why a program with such a matrix has whole solutions, and prove three min-max theorems with it;
- write the matrix of a directed tree and its paths;
- combine and round inequalities, so that a corner with fractions is cut off;
- find the smallest covers of a knapsack and lift their inequalities;
- compute a bound with prices and compare it with the linear relaxation;
- follow a run of branch and cut, and say why its answer is right.

## Prerequisites

From Chapter 1 you need the [[relaxation-of-a-problem|relaxation]] of a problem (@def:gopt-relaxation). From Chapter 2 you need duality for all forms of a program (@prop:pldy-duality), the faces of a polyhedron (@thm:pldy-faces), facets (@def:pldy-facet) and integral polyhedra (@def:pldy-integral-polyhedron). Chapter 6 has the matching polytope (@thm:mpol-matching-polytope). From D3 you need the determinants of the incidence matrix of a graph (@prop:gmx-incidence-minors), from A1 the rule of Cramer (@cor:cramer). From D12 you need flows and cuts (@def:flw-network, @def:flw-cut), the [[knapsack-problem]] and [[np-complete|NP-complete]] problems. From C4 you need the simplex method (@thm:lpsx-bland) and [[branch-and-bound]] (@alg:ncvx-branch-bound). As in Chapter 6, "corner" means [[extreme-point]].
