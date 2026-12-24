---
title: Immersions, the h-principle and the sphere eversion
---

Paint the outer side of a sphere red and the inner side blue. Now move the sphere through space. It may pass through itself, but it must stay smooth and must never get a crease or a sharp point. Can you bring the blue side out? With a circle in the plane this is impossible, and a short proof with one integer shows it. With the sphere it is possible, but the first attempts fail. @fig:hpri-opening shows what remains if you push two halves through each other.

::: figure fig:hpri-opening {fig=g9-hpri-opening width=1.0}
Two attempts that fail. (a) A circle whose upper and lower parts are pushed through each other. Two small loops remain, and they must shrink to points before the curve is a circle again. (b) A sphere whose halves are pushed through each other, cut open. The red side is inside now, but a narrow loop runs around the whole equator.
:::

The first proof came from a general theorem, and not from a picture. The theorem says that immersions into a manifold of larger dimension are flexible: if there is no obstruction in the linear algebra of the derivatives, then there is no obstruction at all. This chapter proves the theorem by corrugation. Small fast waves give a surface the slopes that we want, and they move no point far. At the end we also write down a formula for an eversion of the sphere, and a program checks that it has no crease.

## Goals

After this chapter you can:

- compute the turning number of a closed curve, and decide whether two curves in the plane are regularly homotopic;
- describe a condition on first derivatives as a relation, and tell formal solutions from solutions;
- find a smooth loop in an open set with a given start and a given mean;
- corrugate a map in one direction, and bound the change of the map and of its derivatives;
- decide whether a relation is ample, and prove the h-principle for open ample relations;
- classify immersions by injective bundle maps, and prove that the sphere can be turned inside out;
- name other flexible problems, and one that is not flexible;
- prove by interval arithmetic that a family of maps has no crease.

## Prerequisites

From G4 you need [[immersion|immersions]] and [[submersion|submersions]] (@def:sie-immersion, @def:sie-submersion), [[smooth-homotopy|smooth homotopies]] (@def:pou-smooth-homotopy), [[smooth-partition-of-unity|partitions of unity]] (@thm:pou-partition-exists) and [[bundle-homomorphism|bundle homomorphisms]]. From G5 you need the lift of a path to the real line (@prop:fgrp-path-lifting), the [[loop-degree|degree of a loop]] (@def:fgrp-loop-degree) and [[covering-map|covering maps]]. From Chapter 1 you need closed embeddings in $\mathbb{R}^K$ (@thm:msrd-whitney), and from Chapter 2 jets (@def:trnv-jet) and the approximation of continuous maps by smooth ones (@thm:trnv-whitney-approximation). Chapters 3 to 8 are not used.

If you read on your own, take @sec:hpri-opening to @sec:hpri-immersions in order: they are the core path. In a first reading you can accept @lem:hpri-loop and the global part of the proof of @thm:hpri-ample, and come back to them after you have seen the eversion in @sec:hpri-immersions. @sec:hpri-flexible and @sec:hpri-computing can wait, and they do not depend on each other.
