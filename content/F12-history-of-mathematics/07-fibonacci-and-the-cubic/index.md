---
title: "The Renaissance cubic: Fibonacci, del Ferro, Tartaglia, Cardano, Ferrari, Bombelli, Viète"
---

Chapter 6 ended with the Latin translations of al-Khwarizmi and with Leonardo of Pisa, called Fibonacci. This chapter starts from his Liber abaci of 1202 and follows the cubic equation in Italy and France for almost four hundred years. Khayyam found a root of a cubic as the meet of two conic sections. The Italian masters looked for a rule in radicals, in the way that the quadratic has one. Scipione del Ferro and Niccolò Tartaglia found such a rule for one kind of cubic. Girolamo Cardano printed it with a proof in his Ars Magna of 1545, and Lodovico Ferrari reduced the equation of degree four to a cubic. The rule brought in square roots of negative numbers, and Rafael Bombelli learned to compute with them in 1572. François Viète wrote the known and the unknown magnitudes with letters in 1591. @fig:rena-timeline puts the printed sources of the chapter on one line of years.

::: figure fig:rena-timeline {fig=f12-rena-timeline width=0.95}
The dates in the opened sources of this chapter, from the Liber abaci of 1202 to Viète's Isagoge of 1591. The marks above the line are events that a source reports, and the marks below are the years of the books. Each date has its source in Sections 7.2 to 7.9.
:::

We read every source on a scan of a printed book in the public domain, in Latin or Italian. We give our own English beside the words of the print. The proofs are in modern notation. The quarrel about the rule has parties who wrote the sources, so @sec:rena-priority gives what each source says and names it.

## Goals

After this chapter you can:

1. solve a cubic $x^3 + px = q$ with $p, q > 0$ by Cardano's rule, and prove the rule by the cut of a cube into eight pieces;
2. show that the Flos cubic $x^3 + 2x^2 + 10x = 20$ has no root that is built from rational numbers by square roots, and check Fibonacci's sexagesimal root;
3. tell from the sign of $(q/2)^2 + (p/3)^3$ how many real roots a cubic has, and why the rule needs square roots of negative numbers for three real roots;
4. compute with Bombelli's numbers, and find the three real roots of $x^3 = 15x + 4$ by his method and by the method of angles that carries Viète's name;
5. reduce Colla's problem to a quartic and the quartic to Ferrari's cubic, and judge the value of the root that the Ars Magna prints;
6. give the facts of the dispute about the rule, each with the source that states it.

## Prerequisites

From the school volumes you need the [[depressed-cubic|depressed cubic]] (@prop:rrt-depress), the [[rational-root-theorem|rational root theorem]] (@thm:rrt-rational-root) and [[complex-number|complex numbers]] with the [[imaginary-unit|imaginary unit]]. From A5 you need [[cardano-formula|Cardano's formula]] (@prop:kumm-cardano) and the degree of a [[constructible-number|constructible number]] (@thm:rcc-wantzel). From Chapter 2 you need [[sexagesimal-place-value|sexagesimal place value]] (@def:meso-sexagesimal), and from Chapter 6 [[khayyam-construction|Khayyam's construction of a cubic]] (@sec:arab-khayyam-conics). The proofs use the [[discriminant]] of a quadratic and the triple-angle formula for the cosine (@prop:dha-triple).
