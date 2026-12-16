---
title: Transfinite induction and recursion
---

Induction on the natural numbers goes one step at a time: from $0$ to $1$, from $1$ to $2$, and so on. On the ordinals this is not enough. The ordinal $\omega$ comes after all the natural numbers, but it is not the successor of any of them. An induction over the ordinals needs a third case, the limit, and @fig:tfr-opening shows the three cases on the ordinal line.

::: figure fig:tfr-opening {fig=f3-tfr-opening width=0.95}
The ordinals up to $\omega \cdot 2$. A transfinite induction or recursion has three cases. It starts at $0$. It goes from each ordinal to its successor, as from $\omega + 1$ to $\omega + 2$. At a limit such as $\omega$, it uses all the ordinals below the limit at once, since no ordinal comes immediately before it.
:::

This chapter proves the two principles that go with the three cases. Transfinite induction proves a statement for all the ordinals. Transfinite recursion defines a function on all the ordinals, each value from the values before it. Both principles work for any well-founded relation, a relation in which each nonempty set has a minimal element. Membership is such a relation, by the axiom of foundation.

The recursion theorem is the tool that the rest of the book uses most. Chapter 5 defines the sum, the product and the power of ordinals by recursion. Chapter 10 defines the stages $V_\alpha$ of the cumulative hierarchy and the rank of a set in the same way. This chapter also gives two first uses. A normal function on the ordinals has fixed points, and the first fixed point of $\alpha \mapsto \omega + \alpha$ is $\omega^2$. A well-founded relation that tells its points apart by their predecessors is a copy of membership on a transitive set: this is the Mostowski collapse.

## Goals

After this chapter you can:

- prove statements about all the ordinals by transfinite induction, with one case or with three cases;
- tell well-founded relations from relations that are not well-founded, and compute the ranks of a finite well-founded relation;
- state and prove the transfinite recursion theorem, and say where it uses replacement;
- define functions on the ordinals by recursion with three cases;
- prove that a normal function has arbitrarily large fixed points, and find the first fixed point of $\alpha \mapsto \omega + \alpha$;
- build the Mostowski collapse of a finite extensional relation, by hand and with a program;
- read well-founded recursion and normal functions in Mathlib.

## Prerequisites

You need Chapter 3: well-orders, initial segments, the von Neumann ordinals, and the three kinds of ordinals (@def:wo-well-order, @def:wo-ordinal, @prop:wo-three-kinds). From Chapter 1 you need classes, replacement and foundation (@def:zfc-class, @def:zfc-replacement, @def:zfc-foundation). From Chapter 2 you need the recursion theorem on $\omega$ (@thm:zrel-recursion), which this chapter extends. From F1 you need strong induction (@thm:strong-induction). Section 4.7 uses the Lean of Section 3.8.
