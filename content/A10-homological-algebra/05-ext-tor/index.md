---
title: Ext, Tor and extensions
---

Two functors appear in every part of algebra: the tensor product and $\operatorname{Hom}$. Each one loses something in a short exact sequence. This chapter names the losses, Tor and Ext, computes them, and explains what they count.

Tor measures torsion and tests flatness. $\operatorname{Ext}^1$ is the group of all ways to build a module from two given ones, and $\operatorname{Ext}^n$ does the same for exact sequences with $n$ inner terms. Then the two functors go to work. They show that every module over a polynomial ring in $n$ variables has a free resolution of length at most $n$. They also show how the homology of a complex changes with new coefficients.

## Goals

After this chapter you can:

- compute $\operatorname{Tor}$ and $\operatorname{Ext}$ from a resolution of either variable, and give all groups for finitely generated abelian groups;
- pass between an extension, its class in $\operatorname{Ext}^1$ and a cocycle, and add two extensions;
- describe an element of $\operatorname{Ext}^n$ by an exact sequence, and multiply by a splice;
- write the Koszul complex of a sequence, and compute with it over a polynomial ring;
- find the global dimension of a polynomial ring, and prove Hilbert's syzygy theorem;
- read the Betti numbers and the Hilbert series of a graded module from a minimal resolution;
- use the universal coefficient theorem and the Künneth theorem, and say what is not natural in them.

## Prerequisites

From Chapters 1 to 4 you need the [[hom-complex|Hom complex]] and the [[tensor-product-of-complexes|tensor product of complexes]] with their signs, and the connecting morphism (@thm:lexh-long-exact, @prop:lexh-delta-formula). You also need projective and injective resolutions (@thm:resl-comparison, @thm:resl-horseshoe), and derived functors with dimension shifting (@thm:drvf-long-exact, @prop:drvf-shifting). From A6 we use the tensor product of modules, [[flat-module|flat modules]] (@prop:injf-projective-flat) and Baer's criterion (@thm:injf-baer).
