---
title: Notes
---

## History

Dantzig, Fulkerson and Johnson used linear programs with extra inequalities to solve a large travelling salesman problem in 1954 [@dantzigfulkersonjohnson1954]. Two papers in the same volume of 1956 are about matrices whose programs have whole corners. Hoffman and Kruskal proved the theorem of Section 7.3 [@hoffmankruskal1956], and Heller and Tompkins studied a condition with two classes of rows [@hellertompkins1956]. The coloring test for all sets of rows is from a note of Ghouila-Houri of 1962 [@ghouilahouri1962]. Camion gave other characterizations in 1965 [@camion1965]. Seymour published his decomposition in 1980 [@seymour1980].

Gomory announced his algorithm in 1958 [@gomory1958]. Chvátal's paper of 1973 looks at the same cuts as a way to prove inequalities, and it has the theorem on the rounds [@chvatal1973a]. Land and Doig had described branching in 1960 [@land1960]. Geoffrion's paper on the Lagrangian relaxation is from 1974 [@geoffrion1974]. Crowder, Johnson and Padberg solved large 0/1 programs with cover inequalities in 1983 [@crowderjohnsonpadberg1983]. Padberg and Rinaldi used the name branch and cut for their program for the traveling salesman problem in 1991 [@padbergrinaldi1991].

## Where it goes

C33 goes on with the theory of cuts and rounds and with branch and cut. It also has lattices and the algorithm of Lenstra for a fixed number of unknowns. D24 studies cutting planes as proofs: how long must a proof with rounded inequalities be? In this volume, Chapter 8 uses the matrix of two chains of sets for the intersection of two matroids. Section 12.6 applies Lagrangian prices to tours: the easy problem is a spanning tree with one more edge, and each vertex has a price. Section 12.9 solves tours by branch and cut.

## Other books

[@schrijver1986] treats total unimodularity in Chapters 19 to 21, cutting planes in Chapter 23, and branch and bound and Lagrangian relaxation in Chapter 24. [@kortevygen2018] has total unimodularity, cutting planes and Lagrangian relaxation in Chapter 5. The book of Wolsey covers branch and bound, cutting planes, strong inequalities and Lagrangian duality in Chapters 7 to 10, with many models from practice [@wolsey2020].

Mathlib has the definition `Matrix.IsTotallyUnimodular` and the operations of @lem:tuni-operations, for example `Matrix.IsTotallyUnimodular.transpose` and `Matrix.fromRows_one_isTotallyUnimodular_iff` [@mathlib2026]. It does not have the theorems of Hoffman and Kruskal or of Ghouila-Houri, as far as we found.
