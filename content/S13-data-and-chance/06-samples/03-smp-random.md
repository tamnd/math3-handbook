---
title: Random samples
---

How should Mai choose her 40 pupils? Any way that favours some pupils is biased. So she uses a way that favours nobody: she lets chance choose.

## Choosing by chance

::: definition def:smp-random (Random sample) {lean="none: the school description of a random sample by a fair draw in which every group of the same size has the same chance, before probability is defined"}
A **random sample** of $n$ members is chosen by a method that gives every group of $n$ members of the population the same chance to be the sample. One such method is to write each name on an equal card, mix the cards well in a box, and draw $n$ cards without looking.
:::

Chapter 7 says exactly what "the same chance" means. For now, a fair draw from a box is our model.

For 600 pupils, cards are slow to make. Instead, Mai gives each pupil a number from 001 to 600 and uses random digits. A table of random digits lists digits that were made by a chance method, such as a fair spinner with ten parts. A calculator or a computer can also make random numbers. @fig:smp-digits shows part of a table of random digits, read in groups of three.

::: figure fig:smp-digits {fig=s13-smp-digits width=0.85}
A table of random three-digit numbers. Reading along the rows, the shaded numbers are the first 10 numbers from 001 to 600 that have not come before.
:::

::: example ex:smp-digits (Choosing 10 pupils of 600)
Use @fig:smp-digits to choose a random sample of 10 of the 600 pupils.

Step 1. Give each pupil a number from 001 to 600, for example in the order of the school list.

Step 2. Read the table along the rows, three digits at a time: 482, 917, 056, 733, 482, 260, and so on.

Step 3. Keep a number when it is from 001 to 600 and has not come before. Skip 917 and 733, which are too large, and skip the second 482. Later, skip 000.

Step 4. The first 10 numbers kept are 482, 056, 260, 391, 004, 127, 573, 238, 341 and 519. The pupils with these numbers are the sample.
:::

::: example ex:smp-not-random (A non-example: whoever Ben meets)
Ben walks across the playground at break and stops 40 pupils he meets. He says that he chose them "at random". But the pupils in the library, in the classrooms or at home sick can never be chosen, and Ben may stop the pupils who look friendly. A choice without a plan is not a random sample. A random sample needs a chance method, such as cards or random digits.
:::

## Estimates from a random sample

With a random sample, the fraction of the sample is a good estimate of the fraction of the population, and the mean of the sample is a good estimate of the mean of the population. The estimate is not sure, but it does not lean in one direction. The estimate of a count is also never in conflict with the sure facts of @prop:smp-sure.

::: proposition prop:smp-estimate (The estimate lies within the sure bounds)
A population has $N$ members, and a sample of $n$ of them has $a$ members with some property. Then the estimate $\dfrac{a}{n} \times N$ lies from $a$ to $N - n + a$.
:::

::: proof
Since $N \geq n$, we have $\dfrac{a}{n} \times N \geq \dfrac{a}{n} \times n = a$. For the other bound,
$$
(N - n + a) - \frac{a}{n} \times N = (N - n) - \frac{a}{n} \times (N - n) = (N - n) \times \left(1 - \frac{a}{n}\right).
$$
Both factors are at least 0, since $N \geq n$ and $a \leq n$. So the estimate is at most $N - n + a$.
:::

For example, Mai's random sample of 40 pupils has the mean reading time 72 minutes, and 6 of the 40 come by bicycle. She tells the head teacher: "We estimate that the pupils read about 72 minutes a week, and that about 90 of the 600 pupils come by bicycle."

::: pitfall pit:smp-random-exact (A random sample does not give the exact answer)
Mai's friend says: "Your sample was random, so 90 is the true number of cyclists." This is wrong. A random sample is fair, but it can still be unlucky. Another random sample of 40 pupils would give a different estimate. The next section shows how much estimates from random samples vary.
:::

::: check chk:smp-random
1. Describe how to choose a random sample of 5 pupils from a class of 30 with cards.
2. Use @fig:smp-digits, from the start of the third row, to choose 3 of the 600 pupils.
3. In a random sample of 50 of the 1200 pupils of a school, 9 play chess. Estimate the number of chess players in the school.
4. Leo chooses every tenth name on the class list, in the order of the alphabet. Can two pupils who are next to each other on the list both be in his sample? Is it a random sample by our definition?
:::
