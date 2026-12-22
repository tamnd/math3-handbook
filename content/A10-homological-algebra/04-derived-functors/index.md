---
title: Derived functors
---

The group $C_2$ with two elements acts on $\mathbb{Z}$ by the sign: its generator sends $n$ to $-n$. It respects the exact sequence $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$. Now keep only the elements that the group fixes. In $\mathbb{Z}$ this is $0$, and in $\mathbb{Z}/2$ it is everything. So the fixed class $1$ in $\mathbb{Z}/2$ is not the image of a fixed integer, as @fig:drvf-opening shows. One element is lost. In which group does it live?

::: figure fig:drvf-opening {fig=a10-drvf-opening width=0.95}
The sign action on $0 \to \mathbb{Z} \to \mathbb{Z} \to \mathbb{Z}/2 \to 0$, with the reflection drawn as arcs. The fixed elements are colored. The class $1$ is fixed, but its lifts are the odd integers, and the reflection moves each of them.
:::

A left exact functor $F$ turns a short exact sequence into a sequence that is exact except at its right end. This chapter continues the sequence to the right by new functors $R^1F, R^2F, \dots$, the derived functors of $F$. We find them with one recipe: replace the object by an injective resolution, apply $F$, and take cohomology. Then we show that no other choice is possible, and that easier resolutions do as well. Two functors take up the second half of the chapter. The limit of a tower has one derived functor. The global sections of a sheaf have a whole sequence of them, and this sequence is the cohomology of the space.

## Goals

After this chapter you can:

- define the derived functors of a left or a right exact functor, and write their long exact sequences;
- recognize derived functors by the theorem on effaceable delta functors;
- compute with acyclic resolutions, and shift dimensions;
- find the limit and the derived limit of a tower, and use the Mittag-Leffler condition and the exact sequence of Milnor;
- define the cohomology of a sheaf, and compute it with flasque sheaves and with the two Mayer-Vietoris sequences;
- prove that an interval has no higher cohomology, and find the cohomology of the circle.

## Prerequisites

From Chapter 2 you need the [[long-exact-cohomology-sequence|long exact cohomology sequence]] and the [[cone-of-morphism|cone]], and from Chapter 3 [[injective-resolution|injective resolutions]], the comparison theorem and the horseshoe lemma. For @sec:drvf-sheaf and the sections after it you need F6, Chapter 12: sheaves and their stalks (@def:shv-sheaf, @def:shv-stalk), the abelian category of sheaves of abelian groups (@thm:shv-abelian), and direct and inverse images (@def:shv-images).
