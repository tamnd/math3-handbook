---
title: Glue two sticks
---

Take two sticks and glue their ends: the left end of the first stick to the left end of the second, and the right end to the right end. You get a ring. Take two round caps and a short tube, and glue the rim of each cap to one end of the tube. You get a ball, or more exactly its surface. In both cases we start with simple pieces and say which points to glue. The result has a hole, or a hollow inside, that no piece has on its own.

Topology makes this exact with quotient spaces: a point of the glued space is a class of points of the pieces. Type theory has no quotient of this kind at the start. It has paths. To glue a point $x$ to a point $y$ is to add a path $x = y$. So a type that is glued from pieces is given by its points and by some of its paths. Such a type is a *higher inductive type*. Its rules list point constructors, as for $\mathbb{N}$, and path constructors, which have no counterpart for $\mathbb{N}$.

Do it for the ring. The two ends of a stick are two points, and the stick itself is a path between them. Two sticks give two points $x$, $y$ and two paths $p, q : x = y$. The concatenation $p \bullet q^{-1}$ is a loop at $x$. We can also make the ring from one point and one loop, if we shrink one stick to a point. A figure eight is one point with two loops. For the sphere of @fig:hits-sphere-tower, take two points $\mathrm{N}$ and $\mathrm{S}$, and add one path from $\mathrm{N}$ to $\mathrm{S}$ for each point of the circle. These paths are the meridians, and the circle of their middle points is the equator.

This chapter gives each of these constructions as a type, with rules in the style of Chapter 1. The circle has one point and one loop. A pushout glues two types along a third. The suspension, the sphere $S^n$, the join and the wedge are pushouts. But a list of points and paths raises a question.

Suppose that a type $X$ is given by its points and paths. What is a function out of $X$? For $\mathbb{N}$ the answer is the eliminator: give a value at $0$ and a step from the value at $n$ to the value at $n + 1$. For $X$ we need a value at each point constructor and a path at each path constructor. Then we must ask what the eliminator does on a path constructor. Is it a judgement, as on points, or only a path? And when do two such functions agree? The answer to the last question is the universal property of each type. It says that the functions out of the type are equivalent to their data on the constructors. We prove such a property for each type of the chapter. Then we prove that a type is determined by its functions out, and we use this to compare the types with each other.

::: check chk:hits-opening

1. A ring is glued from two sticks. Write it as a type with two points and two paths. What loop at the first point goes once around the ring?
2. A figure eight is one point with two loops $a$ and $b$. Name two loops at the point that differ in the order of $a$ and $b$.
3. To define a function $f$ out of the ring with one point $\mathrm{base}$ and one loop $\mathrm{loop}$ into a type $A$, what data must you give? What must the path $\mathrm{ap}_f(\mathrm{loop})$ be?
:::
