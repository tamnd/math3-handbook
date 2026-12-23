---
title: Transversality
---

The line $y = 1/2$ cuts the parabola $y = x^2$ in two points, and the line $y = -1/2$ misses it. If you push one of these lines a little, the number of points stays the same. The line $y = 0$ touches the parabola in one point. Almost every push of it gives two points or none, as @fig:trnv-opening shows. Pictures of the first kind survive a small change, and a picture of the second kind can be turned into one of the first kind.

::: figure fig:trnv-opening {fig=g9-trnv-opening width=1.0}
A parabola with the lines $y = c$ for $c = 1/2$, $0$ and $-1/2$, and the number of common points as a function of $c$. (a) The line $y = 1/2$ crosses the parabola twice. (b) The line $y = 0$ touches it. (c) The line $y = -1/2$ misses it. (d) The number of points is constant near each $c \neq 0$, and it jumps at $c = 0$.
:::

This chapter turns both remarks into theorems for maps between manifolds. With them we find out what a map in general position looks like. Every later chapter of this book moves something into general position with these tools.

## Goals

After this chapter you can:

- decide whether a map of a manifold with boundary is transverse to a submanifold, and find its preimage with the right boundary;
- replace a continuous map by a smooth one near it, and a homotopy of smooth maps by a smooth homotopy;
- move a map until it is transverse to a submanifold, and keep it fixed near a closed set where it is transverse already;
- find how the complement of a submanifold is connected, and turn a map of a surface into an embedding in dimension 5 or more;
- prove that immersions, embeddings and transverse maps of a compact manifold survive small changes with small first derivatives;
- use jets to list the singular points that a map in general position can have;
- count the crossings of two closed curves with a program, and certify that the count is right.

## Prerequisites

From G4 you need [[transverse-maps|transverse]] maps with their preimages and families (@def:pou-transverse, @prop:pou-transversality, @prop:pou-parametric), [[smooth-homotopy|smooth homotopies]] (@def:pou-smooth-homotopy), [[smooth-partition-of-unity|partitions of unity]] (@thm:pou-partition-exists) and Sard's theorem (@thm:pou-sard). You also need [[manifold-with-boundary|manifolds with boundary]] (@def:smf-manifold-with-boundary) and the [[normal-bundle|normal bundle]] (@def:vbd-normal-bundle). From Chapter 1 you need preimages with boundary (@thm:msrd-preimage-boundary) and closed embeddings (@thm:msrd-whitney). @sec:trnv-complement uses the [[fundamental-group|fundamental group]] of G5 (@def:fgrp-fundamental-group). A reader who skips that section needs no homotopy groups.
