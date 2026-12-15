---
title: Two scales on one picture
---

A cyclist rides at a steady pace. She rides 10 km for every 2 hours. A ratio table lists the pairs: 2 h and 10 km, 4 h and 20 km, 6 h and 30 km. A double number line shows the same pairs as marks on two lines, one under the other.

## Two lines with 0 under 0

::: definition def:dnl-double-number-line (Double number line) {lean="none: the name of a picture; the proposition of this section states the fact about the numbers"}
A **double number line** is a picture of two quantities in a ratio. It has two parallel number lines, one for each quantity, with 0 on the top line directly over 0 on the bottom line. Each tick on the top line is directly over the tick of the matching value on the bottom line. Each line has its own scale, and on each line the ticks are spaced in proportion to their values.
:::

The last sentence is the rule that makes the picture work. On the top line of the cyclist, 4 h is twice as far from 0 as 2 h. On the bottom line, 20 km must then be twice as far from 0 as 10 km. Panel (a) of @fig:dnl-uneven keeps this rule. Panel (b) breaks it.

::: figure fig:dnl-uneven {fig=s9-dnl-uneven width=1}
(a) A double number line for 10 km in every 2 hours. Each step of 2 h on the top line is over a step of 10 km on the bottom line, and 4 h are over 20 km. (b) The same numbers drawn badly. The 0 of the kilometres is not under the 0 of the hours, and the steps are not equal, so the picture shows no ratio.
:::

In panel (b) the number 10 sits a little to the right of 2, and the number 20 sits to the left of 4. Nothing in the picture tells you that 4 hours go with 20 km. A reader who reads straight down from 4 h finds a number between 20 and 30, which is wrong. A double number line must be drawn with care, or it gives wrong answers.

## How to draw one

@fig:dnl-build shows the three steps for a story: 6 m of cloth cost 9.

::: figure fig:dnl-build {fig=s9-dnl-build width=1}
Three steps to draw a double number line for 6 m of cloth that cost 9. (1) Draw two lines and put 0 under 0. (2) Mark the pair that you know: 6 m over 9. (3) Cut the length from 0 to 6 m into equal steps, and cut the length from 0 to 9 at the same places.
:::

1. Draw two lines of the same length, one under the other. Write the name of each quantity at its left end. Put 0 at the left end of both lines.
2. Mark the pair that you know. Here 6 m go with a price of 9, so put 6 on the top line and 9 on the bottom line, at the same place.
3. Cut the length from 0 to the known pair into equal steps. Each tick you make is on both lines. In @fig:dnl-build there are 3 equal steps, so each step is $6 \div 3 = 2$ m on the top line and $9 \div 3 = 3$ on the bottom line.

After step 3 you can read new pairs: 2 m cost 3 and 4 m cost 6. You chose 3 steps because 6 and 9 are both multiples of 3. With 2 equal steps, the price under 3 m is half of 9, which is not a whole number. So 3 steps fit this story better.

::: example ex:dnl-juice (Juice from oranges)
Ten oranges give 750 mL of juice. Draw a double number line, and find the juice from 2, 4 and 6 oranges.

Put 0 under 0. Mark 10 oranges over 750 mL. Cut the length into 5 equal steps, because 10 is 5 steps of 2 oranges. One step on the bottom line is $750 \div 5 = 150$ mL. So 2 oranges give 150 mL, 4 oranges give 300 mL and 6 oranges give 450 mL. Check: $6 \times 75 = 450$, and $10 \times 75 = 750$, so each orange gives 75 mL in both pairs.
:::

## Why the pairs are in one ratio

@fig:dnl-steps shows the rice of the chapter opening on a longer double number line. The step from 0 to 3 kg on the top line goes with the step from 0 to 8 on the bottom line.

::: figure fig:dnl-steps {fig=s9-dnl-steps width=1}
Equal steps on both lines. Each step of 3 kg on the top line is over a step of 8 on the bottom line, so 6 kg are over 16 and 9 kg are over 24. Half a step is 1.5 kg over 4.
:::

Each hop of 3 kg on the top line matches a hop of 8 on the bottom line. After 2 hops you are at 6 kg and 16. After 3 hops you are at 9 kg and 24. Half a hop is 1.5 kg and 4. Every pair you can read is made of whole hops and half hops, so every pair is in the ratio $3 : 8$.

::: proposition prop:dnl-same-ratio (The pairs of a double number line)
On a double number line, the known pair is $a$ over $b$, with $a$ and $b$ larger than 0. Then every pair $x$ over $y$ on the picture is in the same ratio $a : b$: $y = \tfrac{b}{a} \times x$.
:::

::: proof
Let the top line have the length $L$ from 0 to $a$, so that $a$ sits at the place $L$. The ticks on the top line are spaced in proportion to their values, so the value $x$ sits at the place $\tfrac{x}{a} \times L$. On the bottom line the value $b$ is at the same place $L$, so the value $y$ sits at the place $\tfrac{y}{b} \times L$. A pair is two values at the same place, so $\tfrac{x}{a} \times L = \tfrac{y}{b} \times L$. Divide both sides by $L$ to get $\tfrac{x}{a} = \tfrac{y}{b}$. Then multiply both sides by $b$ to get $y = \tfrac{b}{a} \times x$. The number $\tfrac{x}{a}$ is the number of copies of the known pair that you need to get $x$, and the same number of copies of $b$ gives $y$.
:::

The proof uses both rules of the definition: 0 under 0, and ticks spaced in proportion to the values. If one rule fails, as in panel (b) of @fig:dnl-uneven, the proof fails and the pairs are not in one ratio.

The number $\tfrac{b}{a}$ is the amount on the bottom line for 1 unit on the top line. For the cyclist of @fig:dnl-uneven it is $\tfrac{10}{2} = 5$, so she rides 5 km in each hour. On the picture it is the value under the tick at 1 on the top line.

::: pitfall pit:dnl-not-zero (A double number line starts at 0 on both lines)
Mai draws a double number line for a taxi. The fare is 5 to get in, and then 2 for each kilometre. She puts 0 km over 0 and 4 km over 13. Then she reads 8 km over 26. The real fare for 8 km is $5 + 8 \times 2 = 21$. Her picture was wrong because 0 km do not cost 0: the fare for 0 km is 5. The fare and the distance are not in a ratio, so no double number line fits them. Before you draw one, ask: does 0 of the first quantity go with 0 of the second, and does twice the first go with twice the second?
:::

::: check chk:dnl-two-scales
1. A recipe uses 4 cups of milk for every 6 eggs. Draw a double number line with 0, 2 and 4 cups on the top line. Which numbers of eggs go under the ticks?
2. Leo draws 0 km over 0 min, 5 km over 20 min and 10 km over 30 min for a walker at a steady pace. What is wrong?
3. A tap gives 18 L in 3 minutes. Use a double number line to find the water in 1 minute.
:::
