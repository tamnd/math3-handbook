---
title: Populations and samples
---

Every statistical question is about some group. The head teacher's question is about all 600 pupils, but Mai asks only 40 of them. We need names for the two groups.

## The whole group and a part of it

::: definition def:smp-population (Population and sample) {lean="none: the school words for the whole group that a statistical question is about and for the part of it whose data are collected"}
The **population** of a statistical question is the whole group of people or things that the question is about. A **sample** is a part of the population whose data we collect. A survey of every member of the population is a census.
:::

For the head teacher's question, the population is the 600 pupils of the school, and the sample is the 40 pupils Mai asks. The data values are the minutes of reading of the 40 pupils.

Why not ask everyone? A census of a large population takes much time and money. Sometimes a census is not even possible. To test how long a battery lasts, a factory must use it up. If it tested every battery, it would have none left to sell. So the factory tests a sample of batteries.

::: example ex:smp-name (Naming the population and the sample)
1. A town wants to know how many families own a dog. It asks 200 of its 8000 families. The population is the 8000 families, and the sample is the 200 families asked.
2. Kim wants to know the mean mass of the apples on her grandfather's tree. She weighs 15 apples. The population is all the apples on the tree, and the sample is the 15 apples.
3. A factory makes 3000 pens a day and tests 30 of them. The population is the 3000 pens of the day, and the sample is the 30 pens tested.
:::

::: example ex:smp-not-sample (A non-example: a group outside the population)
Mai's cousin goes to another school, and Mai asks 40 pupils there about their reading. These 40 pupils are not a sample for the head teacher's question. They are not part of the population, the pupils of Mai's school. Their answers may be interesting, but they describe a different group.
:::

## From the sample to the population

Mai asks her 40 pupils how they get to school, and 6 of them come by bicycle. That is $\tfrac{6}{40}$ of the sample. If the sample is like the population, about the same fraction of the 600 pupils come by bicycle. We call such a number an estimate.

::: example ex:smp-estimate (Estimating a count)
In Mai's sample of 40 pupils, 6 come by bicycle. Estimate the number of pupils of the school who come by bicycle.

Step 1. The fraction of the sample is $\dfrac{6}{40} = \dfrac{3}{20}$.

Step 2. Take the same fraction of the population: $\dfrac{3}{20} \times 600 = 90$.

Step 3. Write the answer as an estimate: about 90 of the 600 pupils come by bicycle.
:::

How sure can Mai be of the number 90? Without knowing how the 40 pupils were chosen, she can be sure of little.

::: proposition prop:smp-sure (What a sample tells for sure)
A population has $N$ members, and a sample of $n$ of them has $a$ members with some property. Then the number of members of the population with the property is at least $a$ and at most $N - n + a$.
:::

::: proof
The $a$ members of the sample with the property are members of the population, so the population has at least $a$ of them. The $n - a$ members of the sample without the property are also members of the population. So at least $n - a$ members of the population do not have the property. The others, at most $N - (n - a) = N - n + a$ members, may have it.
:::

For Mai's sample, the number of cyclists in the school is at least 6 and at most $600 - 40 + 6 = 566$. These bounds are sure, but they say almost nothing. The estimate 90 is far more useful, but it is not sure. It is only as good as the way the sample was chosen. The next two sections are about this choice.

::: pitfall pit:smp-exact (An estimate is not an exact count)
Ben reports: "Exactly 90 pupils of our school come by bicycle." The number 90 comes from a sample, so it is an estimate. Another sample of 40 could give 5 or 8 cyclists, and the estimate 75 or 120. Write "about 90", and remember that the true number can be different.
:::

::: check chk:smp-population
1. A factory makes 5000 light bulbs a day, and 50 of them are tested. Name the population and the sample.
2. Why does the factory not test every bulb until it burns out?
3. In a sample of 50 pupils of a school of 800, 12 wear glasses. Estimate the number of pupils of the school who wear glasses.
4. For question 3, what does @prop:smp-sure say?
:::
