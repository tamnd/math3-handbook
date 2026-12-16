---
title: "The standard deviation"
---

A visitor reaches Old Faithful right after an eruption. In Chapter 2 we found that the mean wait for the next eruption was 72.3 minutes in August 1985 [@azzalini1990]. But no visitor waits exactly the mean. So the visitor also asks: 72 minutes, give or take how much? The answer needs a number for the spread of the waits around their mean.

::: figure fig:sdv-opening {fig=s22-sdv-opening width=1}
The waiting times before 299 eruptions of Old Faithful in August 1985, on a density scale [@azzalini1990]. The dashed lines mark the mean and one standard deviation on each side of it.
:::

This chapter builds that number, the standard deviation, or SD. For the waits it is 13.9 minutes, so the answer is "72 minutes, give or take 14 minutes". In @fig:sdv-opening, the waits from 58.4 to 86.2 minutes lie within one SD of the mean. They are 178 of the 299 waits, or 59.5%. We will see why most values of a list always lie within a few SDs of the mean, and why calculators have two buttons for the SD.

::: note {for=teachers}
The SD of a list uses the divisor $n$, as in Freedman, Pisani and Purves. The sample SD $s$ with the divisor $n - 1$ comes only in the last section, with the reason for it. Students who have both calculator buttons should test them on the list 1, 2, 3. Every statement has a short proof that uses only the rules for $\Sigma$ of S20. The figures use the real data of Chapter 2, so the numbers are familiar.
:::

## Goals

After this chapter you can:

1. compute the root-mean-square of a list of numbers, and the standard deviation of a list as the root-mean-square of its deviations;
2. compute the SD with the shortcut formula, and say how the SD changes when the units change;
3. prove that the mean makes the mean square deviation smallest;
4. use the inequality of Chebyshev to bound the percent of a list that lies far from the mean;
5. tell the SD $\sigma$ of a list from the sample SD $s$, and choose the right calculator button.

## What you need

From Chapter 2 you need the [[list-mean|mean of a list]] $\bar{x}$ (@def:dst-mean), the [[deviation-from-mean|deviations]] and the fact that they add up to 0 (@prop:dst-deviations), and the rule for the mean of $a + b x$ (@prop:dst-linear). From S20 you need [[sigma-notation|sigma notation]] and its rules (@prop:sig-constant, @prop:sig-factor, @prop:sig-add). You also need square roots.
