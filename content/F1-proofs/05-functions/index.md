---
title: Functions
---

Take the numbers $-2$, $-1$, $0$, $1$ and $2$, and square each of them. You get $4$, $1$, $0$, $1$ and $4$. This rule sends each number of the first list to exactly one number. Two numbers may go to the same place, since $(-2)^2 = 2^2$, and some numbers of the target, such as 2 and 3, receive nothing. @fig:arrow-diagram draws the rule as a set of arrows, one arrow out of each number on the left.

::: figure fig:arrow-diagram {fig=f1-arrow-diagram width=0.5}
The squaring rule from $A = \{-2, -1, 0, 1, 2\}$ to $B = \{0, 1, 2, 3, 4\}$. Exactly one arrow leaves each element of $A$. The marked elements of $B$, namely 0, 1 and 4, are the values that the rule takes.
:::

A rule of this kind is a function. You met functions in school as formulas, such as $f(x) = 2x + 1$, and as graphs in the plane. In this chapter a function is any rule that gives one output for each input, and the inputs and outputs can be numbers, points, sets, words or other objects. We define functions with the sets of Chapter 4, so that each statement about a function becomes a statement about sets that you can prove. Then we ask three questions about a function. Do different inputs always give different outputs? Does each possible output occur? Can we run the rule backwards? The answers lead to injective, surjective and bijective functions and to inverse functions. These ideas return in every later chapter: Chapter 10 uses bijections to count infinite sets, and linear algebra studies functions that respect addition. The last section shows how Lean writes functions and checks a proof about them.

## Goals

After this chapter you can:

- tell whether a rule with a given domain and codomain is a function, and draw it as an arrow diagram or a graph;
- compute the image of a set and the preimage of a set under a function;
- compose two functions, and explain why $g \circ f$ and $f \circ g$ usually differ;
- prove that a function is injective, surjective or bijective, and disprove it with a counterexample;
- prove that a function has an inverse exactly when it is bijective, and find the inverse;
- tell left inverses from right inverses and connect them with injective and surjective functions;
- read a sequence and an indexed family as a function, and count the functions between two finite sets;
- read a short Lean proof about functions.

## Prerequisites

You need the sets of Chapter 4: elements and subsets (@def:subset), the proof that two sets are equal by two inclusions (@prop:extensionality), unions, intersections and complements, indexed families (@def:indexed-union) and Cartesian products (@def:cartesian-product). From Chapters 1 to 3 you need the logic of "for all" and "there exists", direct proofs, proofs by contradiction and counterexamples. From school you need formulas for functions such as $2x + 1$, $x^2$ and $\sqrt{x}$, and their graphs.
