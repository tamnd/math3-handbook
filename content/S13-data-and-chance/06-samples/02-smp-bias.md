---
title: Biased samples
---

Leo also wants to know how much the pupils of grade 7 read. At lunch he goes to the library, asks the 10 pupils of grade 7 he finds there, and gets a mean of 134.5 minutes a week. Mai later asks all 60 pupils of grade 7, and their mean is 70 minutes. @fig:smp-bias shows what went wrong.

::: figure fig:smp-bias {fig=s13-smp-bias width=1}
The reading times of the 60 pupils of grade 7. The filled dots are the 10 pupils in the library. Their mean, 134.5 minutes, is far above the mean of all 60 pupils, 70 minutes.
:::

The pupils who spend their lunch in the library read more than most pupils. Leo's way of choosing found mostly keen readers, so his answer was too high.

## A way of choosing that favours some members

::: definition def:smp-biased (Biased sample) {lean="none: the school word for a sample whose way of choosing favours some members of the population, so that its results tend to be too high or too low"}
A sample is a **biased sample** when the way it is chosen favours some members of the population over others, so that its results tend to be too high or too low.
:::

Bias is a property of the way of choosing. Some ways that often give biased samples are:

- asking the people who are easy to reach, such as friends or the pupils in one place;
- letting people choose to answer, as with a vote on a website, since those who care most answer most;
- asking at a place or a time that is linked to the question, such as asking about cycling at the bicycle rack.

Why is a sample from one part of the population so misleading? The next proposition shows how the mean of a population is made from the means of its parts.

::: proposition prop:smp-parts (The mean of a population made of two parts)
A population is made of two parts, with $N_1$ and $N_2$ members. Some data have the mean $m_1$ in the first part and the mean $m_2$ in the second part. Then the mean of the whole population is
$$
m = \frac{N_1 \times m_1 + N_2 \times m_2}{N_1 + N_2},
$$
and $m$ lies from the smaller to the larger of $m_1$ and $m_2$.
:::

::: proof
The sum of the values of the first part is $N_1 \times m_1$, and the sum of the second part is $N_2 \times m_2$. The whole population has $N_1 + N_2$ members, so its mean is the total sum divided by $N_1 + N_2$, which is the formula. Say $m_1 \leq m_2$. Then $N_1 \times m_1 + N_2 \times m_2$ is at least $N_1 \times m_1 + N_2 \times m_1 = (N_1 + N_2) \times m_1$, and at most $(N_1 + N_2) \times m_2$. Dividing by $N_1 + N_2$ gives $m_1 \leq m \leq m_2$.
:::

So a sample taken from one part can only estimate the mean of that part. In grade 7, the 10 library pupils have the mean 134.5 minutes. The other 50 pupils have the mean 57.1 minutes, since $(10 \times 134.5 + 50 \times 57.1) \div 60 = 4200 \div 60 = 70$. Leo's sample came from the first part only, and the mean of the population lies far below it.

::: example ex:smp-find-bias (Finding the bias)
For each survey, say whether the sample is biased, and whether its answer is likely to be too high or too low.

Step 1. Sam wants to know how many pupils come by bicycle, and he asks the pupils at the bicycle rack. The sample is biased: everyone there has a bicycle. The answer is too high.

Step 2. A magazine for runners asks its readers how many hours a week they do sport. The sample is biased: the readers are runners. The answer is too high for the whole town.

Step 3. Minh wants to know how much pocket money the pupils of his class get, and he asks his four best friends. The sample is biased if his friends are not like the class. We cannot say in which direction, but we cannot trust the answer either.
:::

::: example ex:smp-not-biased (A non-example: small, but not biased)
Kim writes the names of the 60 pupils of grade 7 on equal cards, mixes them in a box and draws 5 cards without looking. Her sample is small, and its mean may be far from 70. But it is not biased: the way she chose gives each pupil the same chance. Small and biased are different faults. A small sample can miss by chance, in any direction. A biased sample misses again and again in the same direction.
:::

::: pitfall pit:smp-bigger-biased (A larger biased sample is still biased)
Leo thinks that 10 pupils were too few, and next week he asks 25 pupils in the library. His new mean is still far too high. Asking more people in the same way gives more of the same people. A larger sample cannot repair a biased way of choosing.
:::

::: check chk:smp-bias
1. To learn how pupils get to school, Ben asks the pupils who wait at the bus stop. Is the sample biased? In which direction?
2. A website asks its readers: "Do you like this website?" Why is the sample of answers biased?
3. A school has 20 pupils in a chess club, who sleep 8 hours a night on average, and 30 other pupils, who sleep 9 hours on average. Find the mean of all 50 pupils.
4. Why does it not help Leo to ask more pupils in the library?
:::
