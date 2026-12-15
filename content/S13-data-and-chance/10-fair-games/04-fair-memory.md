---
title: The coin has no memory
---

Leo tosses a coin five times and gets five heads. He bets on a tail for the next toss, because he thinks that a tail is due. In @sec:frq-settle we saw from experiments that this reasoning is wrong. Now we can prove it with the product rule.

## The next toss

::: proposition prop:fair-memory (The next toss)
Toss a fair coin $n + 1$ times, and let L be any list of $n$ results. Then the outcomes "L, then a head" and "L, then a tail" each have the probability $\tfrac{1}{2^{n + 1}}$.
:::

::: proof
By the product rule, $n + 1$ tosses have $2 \times 2 \times \ldots \times 2 = 2^{n + 1}$ outcomes, and they are equally likely. Each list of $n + 1$ results is exactly one of these outcomes. So "L, then a head" and "L, then a tail" each have the probability $\tfrac{1}{2^{n + 1}}$.
:::

For Leo, $n = 5$ and L is HHHHH. The outcomes HHHHHH and HHHHHT both have the probability $\tfrac{1}{64}$. Think of many sets of six tosses. Those that start with five heads end with a head as often as with a tail, in the long run. The coin does not remember the five heads. Each toss gives a head with the probability $\tfrac{1}{2}$, whatever came before. So Leo's bet on a tail is as good as a bet on a head, and no better. The same holds for dice and spinners.

::: example ex:fair-lists (An example: two lists of six)
Mai thinks that HTTHTH is more likely than HHHHHH, because it looks mixed. But each list is one of the 64 equally likely outcomes, so each has the probability $\tfrac{1}{64}$. A mixed list in general is more likely than six heads, because there are many mixed lists and only one list of six heads.
:::

::: example ex:fair-bag-memory (A non-example: a bag remembers)
A bag has 2 red counters and 2 blue counters. Mai takes counters without replacement. After two red counters, the next counter is blue for certain. Here the earlier results change the next probability, because they change what is in the bag. A coin stays the same after each toss.
:::

## Streaks

::: definition def:fair-streak (Streak) {lean="none: the school name for a maximal block of equal consecutive terms in a finite sequence"}
In a list of results, a **streak** is a block of equal results next to each other, with a different result or the end of the list on each side. The length of the streak is the number of results in it.
:::

The list HHTHHHT has the streaks HH, T, HHH and T, with the lengths 2, 1, 3 and 1. A change is a place where a result differs from the result before it. This list has 3 changes and $3 + 1 = 4$ streaks.

::: proposition prop:fair-change (A change at each place)
In tosses of a fair coin, two neighbouring tosses are different with the probability $\tfrac{1}{2}$.
:::

::: proof
The two tosses have 4 equally likely outcomes: HH, HT, TH and TT. The tosses are different in HT and TH, so the probability is $\tfrac{2}{4} = \tfrac{1}{2}$.
:::

A list of 40 tosses has 39 pairs of neighbours. By @prop:fair-change, about half of them are changes in a real list, that is, about 20. People who make up a list of tosses often change the result too often, and they avoid long streaks. @fig:fair-streaks shows a real list and a made-up list.

::: figure fig:fair-streaks {fig=s13-fair-streaks width=0.95}
A shaded square is a head and a white square is a tail. (a) Mai's 40 real tosses. (b) Leo's 40 results, made up without a coin. The braces mark the longest streak of each list.
:::

::: example ex:fair-fake (Which list is made up?)
Both lists of @fig:fair-streaks have 21 heads and 19 tails. Which list is made up?

Step 1. Count the changes. Mai's list has 20 changes, and Leo's list has 30 changes.

Step 2. Compare with @prop:fair-change. A real list of 40 tosses has about $39 \div 2 = 19.5$ changes. Mai's list is close to this, and Leo's list is far above it.

Step 3. Find the longest streaks. Mai's list has a streak of 6 tails, and Leo's list has no streak longer than 2. In about 3 of 4 real lists of 40 tosses, some streak is 5 or longer. So Leo's list is the made-up one.
:::

::: pitfall pit:fair-streak-unfair (A streak does not show an unfair coin)
After a streak of five heads, Mai thinks that the coin must be unfair. But five given tosses are all equal with the probability $\tfrac{2}{32} = \tfrac{1}{16}$, and a list of 40 tosses has 36 places where such a block can start. Long streaks are common with a fair coin. To test a coin, use the relative frequency of many tosses.
:::

::: check chk:fair-memory
1. A die shows 6 three times in a row. Find the probability that the next roll is a 6.
2. A coin is tossed four times. Which is more likely, HHHH or HTHT?
3. Write the streaks of the list TTHTTTHH. How many changes does it have?
4. A coin is tossed 21 times. About how many changes do you expect?
:::
