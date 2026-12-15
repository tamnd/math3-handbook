---
title: Estimating a probability from data
---

For a die we can find the probability of a 6 before we roll. For Mai's drawing pin we cannot: the pin has no symmetry, and its two outcomes are not equally likely. The law of large numbers of @sec:frq-settle gives another way. Throw the pin many times, and use the relative frequency.

## Experimental probability

::: definition def:frq-experimental (Experimental probability) {lean="none: the school name for a relative frequency of many trials used as an estimate of a probability"}
The relative frequency of an event in a large number of trials, used as an estimate of its probability, is the **experimental probability** of the event.
:::

From Mai's 100 throws in @fig:frq-opening, the experimental probability of point up is $\tfrac{62}{100} = 0.62$. It is an estimate, and more trials give a better estimate. The probability of Chapter 7, which we count from equally likely outcomes, is sometimes called the theoretical probability, to tell the two apart.

The whole class can help. Five groups each throw the same kind of pin 20 times. @fig:frq-pins shows their relative frequencies of point up.

::: figure fig:frq-pins {fig=s13-frq-pins width=0.85}
Five groups threw a drawing pin 20 times each. The relative frequencies of point up are 0.7, 0.55, 0.65, 0.45 and 0.75. The dark bar, for all 100 throws together, is at 0.62.
:::

::: example ex:frq-pool (Pooling the five groups)
The groups got point up 14, 11, 13, 9 and 15 times. Together that is $14 + 11 + 13 + 9 + 15 = 62$ times in 100 throws, so the pooled relative frequency is $\tfrac{62}{100} = 0.62$. The groups' results run from 0.45 to 0.75, and the pooled result lies between them.
:::

The pooled result always lies between the smallest and the largest result of the groups.

::: proposition prop:frq-pool (The pooled relative frequency lies between the groups)
Several groups do trials of the same experiment. Let $m$ be the smallest and $M$ the largest relative frequency of an event A in the groups. Then the relative frequency of A in all the trials together is from $m$ to $M$.
:::

::: proof
Let a group do $n$ trials, with A in $f$ of them. Its relative frequency $\tfrac{f}{n}$ is at least $m$, so $f \geq m \times n$. Add these inequalities over all the groups. On the left we get $F$, the number of trials with A in all the groups. On the right we get $m \times N$, where $N$ is the number of all the trials. So $F \geq m \times N$, that is, $\tfrac{F}{N} \geq m$. In the same way, $f \leq M \times n$ for each group gives $\tfrac{F}{N} \leq M$.
:::

So pooling never gives a result outside the groups' results. With 100 trials it gives a better estimate than any group of 20.

## Predicting a count

When we know or estimate the probability $p$ of an event, we can predict how often it happens in $n$ trials. The relative frequency should be close to $p$, so the frequency should be close to $p \times n$.

::: example ex:frq-predict (How many in 500 throws?)
Leo will throw the same kind of pin 500 times. About how often will it land point up?

Step 1. Take the best estimate of the probability: the pooled result 0.62.

Step 2. Multiply by the number of trials: $0.62 \times 500 = 310$.

Step 3. Say what it means: about 310 times. The count will probably not be exactly 310, and 300 or 320 would not be a surprise.
:::

::: example ex:frq-five-throws (A non-example: five throws)
Mai throws a bottle cap 5 times and gets "top up" 4 times. She says that the probability of top up is 0.8. Five trials are too few: by @prop:frq-jump, each new trial can still move the relative frequency by up to $\tfrac{1}{6}$. A group of 20 throws in @fig:frq-pins can be off by 0.17, as group D was. An experimental probability needs many trials.
:::

An experiment can also test a probability that we believe. A fair die should show a 6 in about a sixth of the rolls. If a die shows a 6 in 160 of 600 rolls, the relative frequency 0.27 is far from 0.17, and we start to doubt that the die is fair.

::: pitfall pit:frq-groups-differ (Different groups, different answers)
Group D found 0.45 and group E found 0.75. Leo thinks that one of the groups must have made an error. Not so: relative frequencies of 20 trials vary widely from group to group, as Mai's and Leo's runs of coin tosses did. Pool the results to get a better estimate.
:::

::: check chk:frq-estimate
1. A bottle cap lands top up 132 times in 200 throws. Find the experimental probability of top up.
2. Use your answer to 1. About how often will the cap land top up in 50 throws?
3. Three groups find the relative frequencies 0.3, 0.42 and 0.35 for the same event. Can the pooled relative frequency be 0.45?
4. Which needs an experiment to find its probability: a 6 with a fair die, a head with a bent coin, or a red counter from a bag of 3 red and 5 blue counters?
:::
