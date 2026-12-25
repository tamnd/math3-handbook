---
title: Mac Lane's coherence theorem
---

Five factors can be bracketed in 14 ways, and associators lead from one way to another. @fig:mlch-associahedron shows all of them. There are nine routes from the word $(((ab)c)d)e$ on the left to the word $a(b(c(de)))$ on the right. Do they all give the same isomorphism?

::: figure fig:mlch-associahedron {fig=f14-mlch-associahedron width=0.95}
The 14 bracketings of five factors and the 21 steps between them, drawn flat. Eight faces lie inside, and the ninth is the outer square. Two routes from $(((ab)c)d)e$ to $a(b(c(de)))$ are marked: the solid one has three steps, the dashed one has six. A face with the letter p is a pentagon, and a face with the letter s is a square.
:::

For four factors there are two routes, and the pentagon axiom says that they agree. No axiom speaks about five factors, or about six. There are more words if some factors are the unit object. Mac Lane's theorem says that the two axioms are enough for all of these cases. Two isomorphisms that are built from $\alpha$, $\lambda$ and $\rho$ are equal if they start at the same word and end at the same word. This is why one may write $A \otimes B \otimes C$ without brackets, and the whole volume uses it.

F6 states the theorem and proves only a part of it (@thm:mcc-coherence). Here we prove it. The proof does not follow the routes in the picture. @sec:mlch-cayley and @sec:mlch-strictification build, for each monoidal category, an equivalent one in which $\alpha$, $\lambda$ and $\rho$ are identities. The idea is Cayley's theorem for groups: an object $A$ is replaced by the operation "multiply by $A$ from the left", and operations compose without brackets. @sec:mlch-coherence carries the result back.

You also need to know what the theorem does not say. @sec:mlch-limits has diagrams that seem to be cases of the theorem and do not commute. The last two sections treat monoidal functors, the proof along the picture, and the proof that Lean uses.

A Go program `coherence` lists the bracketings, the steps between them and the routes.

## Goals

After this chapter you can:

- write the plain word and the normal form of a bracketed word, and decide whether a diagram is formal;
- construct a strict monoidal category that is equivalent to a given one;
- prove the coherence theorem, and prove an equation between formal morphisms by it in one line;
- give diagrams of associators that do not commute, and say why the theorem does not apply;
- show that a monoidal category need not be equivalent to one that is strict and skeletal;
- compare the maps from $F(A) \otimes F(B) \otimes F(C)$ to $F(A \otimes B \otimes C)$ for a monoidal functor $F$;
- find the shortest and the longest route between two bracketings.

## Prerequisites

You need the axioms of a [[monoidal-category|monoidal category]] (@def:mcc-monoidal) and [[monoidal-functor|monoidal functors]] (@def:mcc-monoidal-functor) from F6, and also [[natural-transformation|natural transformations]] and [[equivalence-of-categories|equivalences]] (@thm:eqv-criterion). From Chapter 1 you need the three equations of @thm:mnct-kelly, monoidal transformations (@def:mnct-monoidal-transformation), and graded spaces with a cocycle in @prop:mnct-z2. Cayley's theorem for groups helps you to follow the idea, but no proof uses it.
