---
title: "China and India: the Nine Chapters, Aryabhata, Brahmagupta and the Kerala series"
---

This chapter reads five texts. The Nine Chapters on the Mathematical Art came to us with the commentary that Liu Hui wrote in 263. A verse of Aryabhata gives a date that his translator reads as 499, and Brahmagupta wrote in 628. Bhaskara II completed his great work in 1150. The series for $\pi/4$ of the school of Madhava in Kerala were reported in English in 1834. Each text gives a rule, and each rule has a modern form with a proof. The chapter also asks what the modern form leaves out. @fig:cnin-board shows the first rule, which the Nine Chapters work out on a board of counting rods.

::: figure fig:cnin-board {fig=f12-cnin-board width=0.8}
Problem 1 of the chapter fangcheng on a counting board, with one column for each condition and the first condition on the right. On the left is the board as set up. On the right is the board after the first move, which clears the top entry of the other two columns. Schematic drawing, not to scale; after the column board in Mikami's translation [@mikami1913, p. 18].
:::

## Goals

After this chapter you can:

1. solve a linear system on the columns of a counting board, and prove that the fangcheng rule is elimination;
2. prove Liu Hui's inequality for the inscribed polygons, and say why 355/113 and Zu Chongzhi's bounds are two results;
3. solve $ax - by = c$ by the kuttaka, and the problem of Sunzi by the Chinese remainder theorem;
4. compose solutions of $x^2 - Ny^2 = k$, and use Brahmagupta's lemmas and the cyclic method to reach $k = 1$;
5. bound the remainder of the series for $\pi/4$, and measure the effect of Madhava's end corrections;
6. say on what evidence each date of the chapter rests, from the Bakhshali folios to the Kerala series.

## Prerequisites

From A1 you need [[gaussian-elimination|elimination]] on the rows of a system (@thm:row-operations-preserve). From F1 you need the [[extended-euclidean-algorithm|extended Euclidean algorithm]] (@alg:extended-euclid), the condition for $ax + by = c$ (@prop:div-linear-solvable) and the [[chinese-remainder-theorem|Chinese remainder theorem]] (@thm:chinese-remainder). From N1 you need the [[alternating-series|alternating series]] for $\pi/4$ (@ex:ps-log2-leibniz). From Chapter 1 you need the [[inverse-variance-weighted-mean|weighted mean]] of radiocarbon ages (@ex:srcm-bakhshali-five), and from Chapter 4 the doubling of the polygons (@prop:arch-doubling).
