---
title: "Mesopotamia and Egypt: tablets, papyri and Plimpton 322"
---

Some of the oldest mathematical texts that we can read come from Mesopotamia and Egypt. Mesopotamian scribes wrote on clay and counted in base sixty. Egyptian scribes wrote on papyrus and used sums of unit fractions. This chapter reads five of these texts. Three are tablets: BM 13901, YBC 7289 and Plimpton 322. Two are papyri: the Rhind papyrus with its table of 2/n, and the Moscow papyrus with its frustum. For each text we state and prove what the scribe computed, and we say what the proof adds. @fig:meso-plimpton-columns shows the four columns of Plimpton 322, the text with the most readings.

::: figure fig:meso-plimpton-columns {fig=f12-meso-plimpton-columns width=0.95}
The four columns of Plimpton 322 with the values that the rule of @sec:meso-plimpton-numbers gives, in base sixty. Cells in color hold the right value where the tablet errs (@sec:srcm-recompute); in row 15 the error is in column II or III. The left edge is broken, and the first place of column I is damaged. A schematic drawing after Robson 2001, not to scale.
:::

## Goals

After this chapter you can:

1. write numbers in base sixty, decide which reciprocals have finite expansions, and divide by the method of factors;
2. follow a cut-and-paste procedure and prove that it gives the one positive root;
3. rebuild a row of Plimpton 322 from one number $x$, and weigh three readings of the tablet by their evidence;
4. write a fraction as a sum of distinct unit fractions by the greedy rule, and compare the result with the 2/n table;
5. solve a linear problem by single false position and find the volume of a frustum;
6. tell a procedure from a proof, and a reconstruction from a report.

## Prerequisites

You need [[place-value|place value]] and the [[prime-factorization|prime factorization]] of an integer (@thm:fundamental-theorem-arithmetic, @thm:euclid-lemma) from F1. From the school volumes you need [[completing-the-square|completing the square]] with the quadratic formula (@thm:qf-formula), [[pythagorean-triple|Pythagorean triples]] (@def:pyth-triple), [[unit-fraction|unit fractions]] and the volume of a pyramid (@thm:cone-pyramid-volume). One exercise uses [[cavalieri-principle|the principle of Cavalieri]] (@prop:cyl-cavalieri). @sec:meso-ybc7289 uses the iteration of Heron (@prop:cpl-heron) from N1. From Chapter 1 you need @sec:srcm-editions and @sec:srcm-recompute.
