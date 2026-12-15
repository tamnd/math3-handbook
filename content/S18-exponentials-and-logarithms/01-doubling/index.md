---
title: "Rice on a chessboard: doubling"
---

An old story tells of the inventor of chess. The king liked the game and offered a reward. The inventor asked for rice: one grain on the first square of the board, two grains on the second, four on the third, and on each square twice as much as on the square before. The king laughed at so small a wish. How much rice is on the board?

::: figure fig:dbl-opening {fig=s18-dbl-opening width=1}
The rice on the chessboard. (a) The numbers of grains on the first 16 squares, and the last square with $2^{63}$ grains. The shade of a square grows with the number of digits of its count. (b) The grains on the first ten squares as bars. Each bar is twice as tall as the bar before it.
:::

The first row of the board holds $1 + 2 + 4 + \dots + 128 = 255$ grains, less than a cup. The second row starts with 256 grains and ends with 32 768. The last square by itself holds more rice than the whole world grows in two centuries. Doubling looks slow at the start and then grows beyond any picture. In this chapter we count the rice exactly, and we study quantities that grow, or shrink, by the same factor at each step.

::: note {for=teachers}
@sec:dbl-chessboard counts the rice and proves $1 + 2 + \dots + 2^{n-1} = 2^n - 1$ by doubling the sum. @sec:dbl-growth-factor defines the growth factor and the initial value, and proves that equal ratios give the form $a \cdot b^n$. @sec:dbl-halving does the same for decay, and shows that a halving quantity falls below any level but never reaches 0. @sec:dbl-linear compares adding with multiplying and proves the inequality of Bernoulli. @sec:dbl-back-in-time runs the clock backwards with negative exponents, and ends with a question that Chapter 2 answers. All exponents in this chapter are whole numbers or integers.
:::

## Goals

After this chapter you can:

1. compute the size of a doubling quantity, and the sum $1 + 2 + 4 + \dots + 2^{n-1}$;
2. recognize exponential growth and decay in a table, by equal ratios, and write the rule $a \cdot b^n$;
3. turn a percent increase or decrease into a growth factor or a decay factor;
4. prove that a quantity that grows by a fixed factor $b > 1$ overtakes every quantity that grows by a fixed amount;
5. use negative exponents for the past, and change the length of a step.

## What you need

From S15, Chapter 1, you need powers with integer exponents and their laws (@thm:exp-laws-integers), and scientific notation. From S9, Chapters 7 and 8, you need the multiplier of a percent change and compound interest. From S14 you need linear functions and their graphs.
