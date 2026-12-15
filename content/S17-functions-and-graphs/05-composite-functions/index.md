---
title: "Composite functions: machines in a row"
---

In Chapter 1 a function is a machine: a number goes in, and one number comes out. Two machines can stand in a row. The first machine adds 3, and the second squares. The number 2 goes into the first machine and comes out as 5. Then 5 goes into the second machine and comes out as 25. @fig:fcomp-opening shows the row.

::: figure fig:fcomp-opening {fig=s17-fcomp-opening width=1}
Two machines in a row. The machine $f$ adds 3, and the machine $g$ squares. The input 2 becomes $f(2) = 5$, and then $g(5) = 25$. The whole row is one machine with the rule $x \mapsto (x + 3)^2$.
:::

The whole row is again a machine: it takes 2 to 25, and $x$ to $(x + 3)^2$. This new function is the composition of the two. Composition is the most common way to build new functions from old ones. The moves of Chapter 2 are compositions, the formula $\sqrt{x^2 - 4}$ is a composition, and so is the substitution $u = x^2$ in a biquadratic equation of S15.

In this chapter we define the composition and learn to compute with it. The order of the machines matters, and the domain of the row needs care. We take functions apart into simpler machines, and we use this to solve equations. At the end we run one machine again and again, and we watch where its outputs go.

::: note {for=teachers}
Section 1 defines $g \circ f$ with its domain, computes it from formulas, tables and graphs, and explains the moves of Chapter 2 as compositions. Section 2 shows that the order matters, proves the associative law, and finds exactly when two linear functions commute. Section 3 computes domains and ranges of composite functions; the pitfall $(\sqrt x)^2 \ne x$ for negative $x$ deserves time. Section 4 splits functions into simpler ones and solves equations by substitution. Section 5 studies iterates and fixed points, proves the formula for the iterates of $ax + b$, and draws cobweb diagrams. Insist on reading $g \circ f$ from right to left.
:::

## Goals

After this chapter you can:

1. compute the composition $g \circ f$ from formulas, tables and graphs, and find its domain;
2. explain why $g \circ f$ and $f \circ g$ differ in general, and use the associative law;
3. find the range of a composite function from the range of the inner function;
4. write a function as a composition of simpler functions, and solve equations by substitution;
5. compute iterates and fixed points, and draw a cobweb diagram for a linear function.

## What you need

From Chapter 1 you need functions, domains and ranges (@def:dom-function, @def:dom-natural, @prop:dom-quadratic-range). From Chapter 2 you need the combined move (@thm:tr-combined). From Chapter 4 you need the absolute value (@prop:abs-cases). From S15 you need the root of a square (@prop:surd-sqrt-square) and biquadratic equations (@def:qf-biquadratic).
