---
title: "Regular surfaces: charts, tangent planes and orientation"
---

A sphere and a torus are surfaces, but neither of them is the image of one patch of N2 that is one to one with a continuous inverse. Both are compact, and an open set of the plane is not. This chapter defines a regular surface as a set that is covered by such patches, each of which fits the set near a point. @fig:rsf-opening shows one such chart on a torus. With this definition the sphere, every graph and every level set of a regular value are regular surfaces, and the cone is not regular at its vertex.

::: figure fig:rsf-opening {fig=g3-rsf-opening width=1.0}
A coordinate chart of the torus. The rectangle $U$ of parameters (left) is mapped onto an open piece $\mathbf{x}(U)$ of the torus (right). The grid lines of $U$ become coordinate curves.
:::

The definition makes calculus on a surface possible. Two charts differ by a smooth change of parameters, so a function on a surface is smooth when it is smooth in one chart around each point. Each point has a tangent plane, the velocities of the curves through it, and a smooth map has a differential between tangent planes. An orientation is a continuous choice of unit normal, and the Möbius band has none. A gallery of surfaces of revolution, ruled surfaces and tubes, and a section on meshes and normals by computer, end the chapter. The later chapters measure lengths, areas and curvature on the surfaces defined here.

## Goals

After this chapter you can:

- state the definition of a regular surface, and check it with charts for the sphere, the torus and the Möbius band;
- prove that graphs of smooth functions and level sets of regular values are regular surfaces, and that every regular surface is locally a graph;
- prove that a change of parameters is a diffeomorphism, and define smooth functions and smooth maps on surfaces;
- describe the tangent plane in three ways, compute it for graphs, level sets and charts, and compute the differential of a smooth map;
- prove that a surface is orientable exactly when it has an atlas with positive Jacobians, and that level sets are orientable;
- write surfaces of revolution, ruled surfaces and tubes as regular surfaces, and find where they fail to be regular;
- compute normals and meshes of a chart, test regularity on a grid and estimate areas, and say what these tests do not prove.

## Prerequisites

From N2 you need [[open-set|open sets]], [[compact-set|compact sets]] and [[path-connected]] sets (@prop:path-connected-ivt), continuity of maps on subsets of $\mathbb{R}^n$ (@def:continuous-rn), and the [[jacobian-matrix|Jacobian matrix]]. You need the inverse function theorem (@thm:inverse-function) and the [[implicit-function|implicit function theorem]] (@thm:implicit-function) with [[regular-value|regular values]] and [[tangent-space-level-set|tangent spaces]] of level sets. You also need [[diffeomorphism|diffeomorphisms]], [[regular-surface-patch|regular surface patches]], the [[torus|torus]], [[surface-of-revolution|surfaces of revolution]], the [[mobius-band|Möbius band]] and [[surface-orientation|orientations]] of surfaces (@def:orientation-surface). For tubes you need the [[frenet-frame|Frenet frame]] of a curve and its equations (@eq:cur-frenet), from N2 and Chapter 1. From A1 you need the [[cross-product|cross product]] and determinants.
