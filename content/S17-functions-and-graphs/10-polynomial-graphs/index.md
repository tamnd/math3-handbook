---
title: "Graphs of polynomials: ends, roots and signs"
---

A card of 30 cm by 20 cm becomes an open box. We cut a square of side $x$ cm from each corner and fold up the four flaps. The base of the box measures $30 - 2x$ by $20 - 2x$, and the height is $x$. So the volume in cubic centimetres is
$$ V(x) = x(30 - 2x)(20 - 2x) = 4x^3 - 100x^2 + 600x. $$
The cut must satisfy $0 < x < 10$, since the shorter side is 20 cm. @fig:pgr-opening shows the card and the graph of $V$. For a small cut the box is flat, and for a cut near 10 the base is thin. Somewhere in between the volume is largest.

::: figure fig:pgr-opening {fig=s17-pgr-opening width=1}
(a) The card with the four corner squares of side $x$ and the fold lines. (b) The graph of $V(x) = x(30 - 2x)(20 - 2x)$ for $0 \le x \le 10$. It starts at 0, rises to a top of about 1056 near $x = 3.9$, and falls back to 0 at $x = 10$.
:::

The function $V$ is a polynomial of degree 3. In this chapter we learn to draw the graph of any polynomial that we can factor, without a table of many values. Four facts are enough for a good picture. The leading term decides the two ends of the graph. The roots are the points on the $x$-axis. The multiplicity of a root decides whether the graph crosses the axis or only touches it. Between two neighbouring roots the sign does not change. At the end of the chapter we go backwards: from a graph to its formula.

::: note {for=teachers}
Section 1 proves that the leading term decides the ends, with an explicit bound beyond which the other terms are small. Section 2 defines the multiplicity of a root, and proves that it is well defined and that the multiplicities add up to at most the degree. It also proves that a polynomial keeps its sign near a number where it is not 0. Section 3 proves that a product of linear factors and quadratics without roots keeps its sign between neighbouring roots, and states the intermediate value theorem of N1. Section 4 puts the facts together into a method for sketching, and uses double roots of $p(x) - c$ to find some tops and bottoms exactly. Section 5 reads a formula from a graph and returns to the box. The word "turning point" is used for the picture only; its exact theory needs the derivative of N1.
:::

## Goals

After this chapter you can:

1. find the end behaviour of a polynomial from its leading term, also in factored form;
2. find the multiplicity of a root, and say whether the graph crosses or touches the $x$-axis there;
3. make a sign chart of a factored polynomial;
4. sketch the graph of a polynomial from its factors, its $y$-intercept and its ends;
5. find the formula of a polynomial from its graph, and use the graph in problems such as the box.

## What you need

From S15 you need polynomials, their degree and their leading coefficient (@def:poly-polynomial, @def:poly-degree), the discriminant (@def:qf-discriminant) and completing the square (@prop:cs-general-form). From Chapter 3 you need even and odd polynomials (@prop:eo-polynomial). From Chapters 7 to 9 you need division by $x - a$ (@thm:pdiv-synthetic), the factor theorem (@thm:rft-factor), the bound on the number of roots (@thm:rft-at-most-n) and the rational root theorem (@thm:rrt-rational-root).
