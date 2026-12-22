---
title: Ext, Tor and extensions
---

Two functors appear in every part of algebra: the tensor product and $\operatorname{Hom}$. Each one loses something in a short exact sequence. @fig:exto-opening shows both losses for $0 \to \mathbb{Z} \xrightarrow{6} \mathbb{Z} \to \mathbb{Z}/6 \to 0$ and the group $\mathbb{Z}/4$. This chapter computes the losses, Tor and Ext, and explains what they count.

::: figure fig:exto-opening {fig=a10-exto-opening width=0.95}
The two losses. Left: multiplication by $6$ on $\mathbb{Z}/4$, with the colored kernel. Right: the homomorphism $g\colon \mathbb{Z}/4 \to \mathbb{Z}/6$ has no lift to $\mathbb{Z}$, since $4y = 0$ forces $y = 0$.
:::

Tor measures torsion and tests flatness. $\operatorname{Ext}^1$ is the group of all ways to build a module from two given ones, and $\operatorname{Ext}^n$ does the same for exact sequences with $n$ inner terms. With both we prove that every module over a polynomial ring in $n$ variables has a resolution of length at most $n$, and we find the homology of a complex with new coefficients.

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
