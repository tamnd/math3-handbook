---
title: Handle decompositions
---

A cell of dimension $1$ in a surface is a line, and a line has no width. Give it a width, and it becomes a strip that you can glue to the edge of a disc. @fig:hndl-opening shows the thick cells of dimension $3$. Each of them is a ball, and the only difference is the part of its surface that is glued. Can you build each compact manifold from such bricks, and what can you change in the list of bricks without a change of the manifold?

::: figure fig:hndl-opening {fig=g9-hndl-opening width=1.0}
The four handles of dimension $3$, glued along the dark part of their surface. (a) Index $0$, a ball that is glued nowhere. (b) Index $1$, a beam that is glued at its two ends. (c) Index $2$, a plate that is glued along its rim. (d) Index $3$, a ball that closes a hole.
:::

This chapter reads a Morse function as such a list. A critical point of index $\lambda$ is a handle of index $\lambda$. The handles can be put in order, turned upside down, and slid over each other. For a chain complex a slide is a step of the Smith normal form. So we compute with manifolds almost as with matrices.

On a first reading take Sections 7.1 to 7.6 and, from Section 7.8, surgery with its trace (@def:hndl-surgery, @prop:hndl-trace). Chapters 8 and 9 build on them. Section 7.7, the rest of Section 7.8 and Section 7.9 can wait. Chapter 8 uses four facts from there: the list of closed surfaces (@thm:hndl-surfaces), the surface that a knot bounds (@lem:hndl-seifert), the theorem of Lickorish and Wallace (@thm:hndl-lickorish-wallace) and the example $E_8$ (@ex:hndl-e8). You can look them up when you need them.

## Goals

After this chapter you can:

- attach a handle to a manifold, and say which data of the attachment matter;
- turn a Morse function into a handle decomposition, and a handle decomposition into a Morse function;
- put handles in the order of their indices, and remove the handles of index $0$ and $n$ that are not needed;
- write down the chain complex of a handle decomposition from intersection numbers, and prove Poincaré duality for a cobordism from it;
- slide one handle over another, and say what this does to the matrices;
- classify closed surfaces with bands on a disc;
- compute the intersection form of a 4-manifold and the homology of its boundary from a framed link;
- compute homology groups with a program that works with exact integers.

## Prerequisites

From Chapter 4 you need intersection numbers (@def:oint-intersection-number) and linking numbers (@def:oint-linking-number). From Chapter 5 you need the isotopy extension theorem (@thm:tubn-isotopy-extension), the disc theorem (@thm:tubn-disc), collars and gluing (@thm:tubn-collar, @prop:tubn-gluing) and corners (@prop:tubn-corners). From Chapter 6 you need Morse functions with gradient-like fields (@def:mrse-gradient-like) and the two discs of a critical point (@prop:mrse-discs). From G5 you need [[relative-homology|relative homology]] with its exact sequences (@prop:exc-pair-sequence), the [[sphere-map-degree|degree]] of a map of spheres, the duality theorem (@thm:pdual-duality) and the classification of surfaces (@thm:cw-classification). The computations use the [[smith-normal-form|Smith normal form]] of an integer matrix.
