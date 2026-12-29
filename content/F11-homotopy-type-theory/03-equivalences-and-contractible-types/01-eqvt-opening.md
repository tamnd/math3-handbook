---
title: The same shape
---

Draw the capital letters with lines of no width, as in @fig:eqvt-letters. A letter O can be bent into a letter D: flatten one side of the ring and keep the hole. A letter Y can be shrunk to a point: pull each arm into the center along itself. Sort the capital letters by shape in this sense before you read on. G5 does the same in @ex:htpy-letters and finds three groups. They are 19 letters that shrink to a point, the 6 letters A, D, O, P, Q and R, which deform to a circle, and the letter B.

The word "deform" has a precise meaning in topology. A map $f : X \to Y$ is a homotopy equivalence when there is a map $g : Y \to X$ such that $g \circ f$ is homotopic to $\mathrm{id}_X$ and $f \circ g$ is homotopic to $\mathrm{id}_Y$ (@def:htpy-equivalence). For the letter Y and a point, let $f$ send each point of Y to the point and let $g$ send the point to the center of Y. Then $f \circ g$ is the identity of the point. The map $g \circ f$ sends all of Y to the center, and the deformation that pulls the arms in is a homotopy from $\mathrm{id}$ to $g \circ f$. So Y is a contractible space (@def:htpy-contractible).

## The question for types

In type theory a homotopy between two maps is a family of paths (@def:pths-homotopy). So the definition of topology has a direct copy for types. A map $f : A \to B$ is an equivalence when we give a map $g : B \to A$ and two homotopies
$$\eta : g \circ f \sim \mathrm{id}_A, \qquad \varepsilon : f \circ g \sim \mathrm{id}_B.$$
Chapter 1 gave such data for $\mathrm{succ}$ and $\mathrm{pred}$ on $\mathbb{Z}$ (@prop:mltt-int-successor), and Chapter 2 gave them for the paths in a Σ-type (@thm:pths-sigma-paths). For finite sets the copy holds no surprise. A bijection has exactly one inverse, and the equations $g(f(x)) = x$ carry no information beyond their truth.

For types the homotopies $\eta$ and $\varepsilon$ are data. They are families of paths, and a type can have many paths between two points. So we ask two questions.

1. Which data make a map $f : A \to B$ an equivalence?
2. Can two such data for the same map $f$ be different, and does it matter?

A first look at the second question. Let $f := \mathrm{id}_A$. Then $g := \mathrm{id}_A$ with $\eta(x) := \mathrm{refl}_x$ and $\varepsilon(x) := \mathrm{refl}_x$ is one choice. But for each family of loops $\ell : \prod_{x : A} (x = x)$ we may also take $\varepsilon := \ell$, since $\mathrm{id}_A(\mathrm{id}_A(x)) \equiv x$. So the data of an inverse with two homotopies for $\mathrm{id}_A$ contain a copy of $\prod_{x : A} (x = x)$. Chapters 6 and 8 build a type, the circle, with a family of loops that is not equal to $\lambda x.\, \mathrm{refl}_x$. Then the identity map is an equivalence "in many ways", and this is wrong for a notion that should say only whether $f$ is an equivalence.

This chapter gives three definitions that avoid the problem: bi-invertible maps from F7 (@def:idty-equivalence), half adjoint equivalences, and maps with contractible fibers. @sec:eqvt-adjoint builds each of the three from each other. Chapter 4 proves that for a fixed map each of the three types of data has at most one element up to paths. Until @sec:eqvt-adjoint an equivalence is a bi-invertible map. No statement and no proof of this chapter uses function extensionality or univalence. Where a question needs function extensionality, the text says so and stops, or an exercise names it as a hypothesis.

The finite sets of the Go package of this chapter are a model in which every map has at most one inverse. The package tests the definitions on all maps between small sets. A finite model shows examples. It proves no theorem of type theory.

::: check chk:eqvt-opening

1. In which group of @fig:eqvt-letters do the digits 0, 4 and 8 fall, drawn with lines in the same way? Draw the 4 with a closed top. Count the holes.
2. For $f := \mathrm{id}_A$ and $g := \mathrm{id}_A$, what is the type of $\eta$? Why is $\lambda x.\, \mathrm{refl}_x$ an element of it?
3. A bijection $f$ of finite sets has inverses $g$ and $g'$. Why is $g = g'$?
:::
