---
title: "Rational functions and asymptotes"
---

A tank holds 100 litres of clean water. From time $t = 0$, salt water with 30 grams of salt in each litre flows in at 5 litres per minute, and the tank does not overflow. After $t$ minutes the tank holds $100 + 5t$ litres and $30 \cdot 5t = 150t$ grams of salt. So the concentration in grams per litre is
$$ c(t) = \frac{150t}{100 + 5t} = \frac{30t}{t + 20}. $$
At the start the concentration is 0. It can never reach 30, the concentration of the water that flows in, but it comes as close to 30 as we like. @fig:rfn-opening shows the graph for the times of the problem and for all numbers $t$.

::: figure fig:rfn-opening {fig=s17-rfn-opening width=1}
(a) The concentration $c(t) = \frac{30t}{t + 20}$ for $0 \le t \le 200$. The graph rises from 0 and comes close to the dotted line $c = 30$. (b) The same formula for all $t \ne -20$. A second branch appears on the left, and both branches come close to the dotted lines $c = 30$ and $t = -20$.
:::

The function $c$ is a quotient of two polynomials. Such functions are rational functions. Their graphs have features that polynomial graphs do not have. Where the denominator is 0, the graph can run up or down along a vertical line, or it can have a single missing point. Far from the origin the graph can come close to a horizontal line or a slanted line. These lines are the asymptotes of the graph. In this chapter we find them from the formula, prove that they behave as the pictures say, and sketch the graphs of rational functions.

::: note {for=teachers}
Section 1 defines rational functions and studies $\frac1x$, $\frac{1}{x^2}$ and the moved curves $\frac{ax + b}{cx + d}$. Section 2 proves that a root of the denominator that is not a root of the numerator gives a vertical asymptote, and it treats holes. Section 3 proves the three cases of horizontal asymptotes from the degrees, with the bound @prop:pdiv-proper-small of Chapter 7. Section 4 does the same for slant asymptotes and proves that an asymptote line is unique. Section 5 puts the facts together into a method for sketching. The word "limit" is not used; the definitions are written with inequalities, and N1 turns them into limits.
:::

## Goals

After this chapter you can:

1. find the domain, the intercepts and the holes of a rational function;
2. find the vertical asymptotes and say on which side the graph goes up and on which side it goes down;
3. find the horizontal or slant asymptote from the degrees and by division, and say on which side of it the graph lies;
4. make a sign chart of a rational function and sketch its graph;
5. use the graph of a rational function in problems such as the tank.

## What you need

From Chapter 1 you need the natural domain (@def:dom-natural). From Chapters 2 and 3 you need moved graphs (@thm:tr-combined) and symmetry about a point (@thm:eo-centre). From Chapter 7 you need the division theorem (@thm:pdiv-division), a polynomial plus a proper fraction (@prop:pdiv-fraction), the bound for proper fractions (@prop:pdiv-proper-small) and common roots (@prop:pdiv-common-roots). From Chapter 10 you need multiplicities, the sign of a polynomial near a point (@lem:pgr-near) and sign charts (@thm:pgr-sign-between).
