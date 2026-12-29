---
title: Walk twice around
---

Take the plane with the origin removed, and fix a point $a$ on the unit circle. A loop at $a$ that runs once around the hole cannot shrink to $a$ inside this space. A loop that runs twice around the hole cannot shrink either, and it is also different from the first loop. A loop that runs once around and then back again can shrink to $a$. In a space, a path is a continuous map from an interval, and a deformation of paths with fixed ends is a homotopy. The loops at $a$ up to homotopy form a group, the [[fundamental-group]] of G5 (@def:fgrp-fundamental-group), and here it is $\mathbb{Z}$. Take a pencil and draw two paths from $x$ to $y$. What should an equality of the two paths be?

Homotopy type theory reads a type as such a space. An element $p : x = y$ is a path from $x$ to $y$. An element of the type $p = q$, for two paths $p$ and $q$ from $x$ to $y$, is a deformation of $p$ into $q$. We call it a 2-path. There are also 3-paths between 2-paths, and so on, with no top level. The type theory does not know about intervals or continuity. It has the rules of the identity type, and the picture of a space is a guide to what the rules can prove.

The left half of @fig:pths-square shows the loop that runs twice around the hole and the loop that stands still. In a type, the loop that stands still is $\mathrm{refl}_a$. The loop that runs twice is the composite of a loop with itself, which this chapter writes $\ell \bullet \ell$. Chapter 8 proves that the circle has a loop $\ell$ with $\ell \bullet \ell \ne \mathrm{refl}$. This chapter has no such type yet. It gives the operations and the laws that every type has.

Draw a square of four paths and shade its inside. The right half of @fig:pths-square shows a square. Its four sides are paths $p : a = b$, $q : b = d$, $r : a = c$ and $s : c = d$. There are two ways from $a$ to $d$ along the sides, and a filling of the square is a 2-path $\alpha$ from the first way to the second. Squares of this form appear in this chapter as naturality squares of homotopies, as paths over paths in a family of paths, and as the steps of the Eckmann-Hilton argument.

In type theory a proof of $x = y$ is an element of a type, and two such proofs may differ. So the composite of two paths needs a definition, and its laws need proofs. Most of these proofs are one use of path induction: we prove the statement for $\mathrm{refl}$, and the rule of the identity type gives it for all paths. The work is to choose the right statement, and to see which equalities hold by definition and which hold by a path.

The sections follow this list: concatenation and its laws, the action of maps, transport, paths in pairs, loop spaces, codes, and finite groupoids as examples.

No result of this chapter uses function extensionality or univalence. Chapter 4 adds them, and Chapter 3 studies equivalences, which here are bi-invertible maps in the sense of @def:idty-equivalence.

::: check chk:pths-opening
1. In the plane with the origin removed, which of these loops at $a$ shrink to $a$: once around, twice around, once around and then once back?
2. In the square of @fig:pths-square, what is the type of the filling $\alpha$?
3. Two paths $p, q : x = y$ are given. Is the type $p = q$ always inhabited?
:::
