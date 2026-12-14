---
title: Notes
---

## History

The signs $<$ and $>$ first appear in print in the book *Artis Analyticae Praxis ad Aequationes Algebraicas Resolvendas* of 1631. The book holds the algebra of the English mathematician Thomas Harriot, who lived from 1560 to 1621. It was printed ten years after his death [@oconnor2000b]. For this reason the signs are often called the signs of Harriot.

::: note {for=history}
Did you know? Harriot may not have made the signs $<$ and $>$ himself. In his own papers he used different signs. The signs in the book of 1631 were probably the work of its editor [@oconnor2000b]. So the first known users of our signs were the people who prepared the book for print.
:::

The signs did not win at once. For many years authors used other marks for "greater" and "less", and some wrote the words in full. Cajori traces these marks, and the later signs for "less than or equal to" and "greater than or equal to", in his history of mathematical signs [@cajori1928, Volume 1]. Today the signs $\le$ and $\ge$ are the usual ones. Some books print them with two lines under the angle.

## Where this leads

Inequalities are everywhere in later mathematics. In Chapter 12 you meet equations with no solution or with every number as a solution, and inequalities can behave in the same ways. Later volumes solve inequalities with $x^2$, as in the non-example of @sec:solving-inequalities, and inequalities with two letters, whose solution sets are regions of the plane. Inequalities also say how close one number is to another number, and this is the start of the study of limits. In the Lean library Mathlib, the moves of @prop:ine-moves are lemmas about ordered fields. A tool there called `linarith` checks chains of linear steps of the kind you made in this chapter [@mathlib2026].

## Other books

Rusczyk [@rusczyk2007] has a chapter on linear inequalities, with many problems from easy to hard. Wu [@wu2020] writes for teachers. He defines the order of numbers on the number line and proves the rules for moves on inequalities with care.
