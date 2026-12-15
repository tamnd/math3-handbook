---
title: Three stages, and a check by experiment
---

Mai tosses three coins. Leo says: "There can be 0, 1, 2 or 3 heads, so each has the probability $\tfrac{1}{4}$." Mai draws a tree, and the class tosses three coins 400 times to check.

## Three stages

::: proposition prop:tre-three (The product rule for three stages)
Suppose that the first stage of an experiment has $m$ results, and that after each of them the second stage has $n$ results. Suppose also that after each pair of results the third stage has $k$ results. Then the experiment has $m \times n \times k$ outcomes.
:::

::: proof
Take the first two stages together as one stage. By @thm:tre-product it has $m \times n$ results. After each of them the third stage has $k$ results, so @thm:tre-product, used a second time, gives $(m \times n) \times k$ outcomes.
:::

In the same way, four stages give $m \times n \times k \times l$ outcomes, and so on. @fig:tre-three-coins shows the $2 \times 2 \times 2 = 8$ paths of three coins.

::: figure fig:tre-three-coins {fig=s13-tre-three-coins width=0.8}
The tree of three coins has 8 paths. The number of heads is 3 for one path, 2 for three paths, 1 for three paths and 0 for one path.
:::

::: example ex:tre-three-coins (The number of heads)
The 8 paths are equally likely. So $P(\text{0 heads}) = \tfrac{1}{8}$, $P(\text{1 head}) = \tfrac{3}{8}$, $P(\text{2 heads}) = \tfrac{3}{8}$ and $P(\text{3 heads}) = \tfrac{1}{8}$. Leo's four results are not equally likely. The probability of at least one head is $1 - \tfrac{1}{8} = \tfrac{7}{8}$.
:::

::: example ex:tre-three-goals (Leo's three penalties)
In Chapter 8 a simulation gave 0.35 for three goals in three penalties. Now we count. A block of three random digits has $10 \times 10 \times 10 = 1000$ equally likely results, by @prop:tre-three. Three goals means three digits from 0 to 6, which happens in $7 \times 7 \times 7 = 343$ blocks. So the probability is $\tfrac{343}{1000} = 0.343$. Three misses happen in $3 \times 3 \times 3 = 27$ blocks, with the probability 0.027.
:::

## A check by experiment

A tree gives probabilities, and an experiment gives relative frequencies. If the tree is right, the relative frequencies of many trials should come close to its probabilities, as in Chapter 8.

::: example ex:tre-check (Checking the tree of three coins)
Check the probabilities of @ex:tre-three-coins by an experiment.

Step 1. Predict. In 400 tosses of three coins, expect about $\tfrac{1}{8} \times 400 = 50$ tosses with 0 heads, 150 with 1 head, 150 with 2 heads and 50 with 3 heads.

Step 2. Do the experiment. Each of 20 pupils tosses three coins 20 times. The class gets 0 heads 52 times, 1 head 148 times, 2 heads 152 times and 3 heads 48 times.

Step 3. Find the relative frequencies: $\tfrac{52}{400} = 0.13$, $\tfrac{148}{400} = 0.37$, $\tfrac{152}{400} = 0.38$ and $\tfrac{48}{400} = 0.12$.

Step 4. Compare them with 0.125, 0.375, 0.375 and 0.125, as in @fig:tre-check. Each relative frequency is within 0.01 of its probability, so the experiment agrees with the tree.
:::

::: figure fig:tre-check {fig=s13-tre-check width=0.85}
The class's 400 tosses of three coins. The bars are the relative frequencies of 0, 1, 2 and 3 heads; the dashed marks are the probabilities $\tfrac{1}{8}$, $\tfrac{3}{8}$, $\tfrac{3}{8}$ and $\tfrac{1}{8}$ from the tree.
:::

::: example ex:tre-reject (A non-example: Leo's model fails the check)
Leo's model gives each number of heads the probability 0.25, so it predicts about 100 tosses with 0 heads in 400. The class got 52, a relative frequency of 0.13. This is far from 0.25, and the same is true for 3 heads. The experiment does not agree with Leo's model, and it agrees with the tree.
:::

An experiment cannot prove that a probability is exact. But a large difference between many trials and a prediction shows that the model is wrong, or that the coins are not fair.

::: pitfall pit:tre-small-check (A check needs many trials)
Leo tosses three coins 8 times and gets 3 heads twice. He says that the tree, with $\tfrac{1}{8}$, is wrong. But 8 trials are far too few: by Chapter 8, relative frequencies of a few trials vary widely. A check needs many trials, such as the 400 of the class.
:::

::: check chk:tre-three
1. How many outcomes does the experiment "toss a coin, roll a die and spin a spinner with 4 equal parts" have?
2. With three coins, find the probability of at most one head.
3. A family has three children. Find the probability that all three are girls.
4. The class tosses three coins 800 times. About how many tosses with exactly 2 heads should they expect?
:::
