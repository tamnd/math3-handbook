---
title: Exercises
---

::: exercise exr:bay-table {level=1}
An illness has the base rate 2%. A test for it has sensitivity 95% and specificity 90%. Make the table of 10 000 people, and find $P(I \mid T)$ and $P(I \mid T^{c})$.
:::

::: exercise exr:bay-formula {level=1}
$P(A) = 0.3$, $P(B \mid A) = 0.6$ and $P(B \mid A^{c}) = 0.2$. Find $P(B)$, $P(A \mid B)$ and $P(A \mid B^{c})$.
:::

::: exercise exr:bay-words {level=1}
A report says: "The screening test finds 85% of cancers. Of the people without cancer, 92% get a clear result. About 3 in 1000 of the people screened have cancer." Name the sensitivity, the specificity and the base rate. Then find the probability of cancer after a positive result.
:::

::: exercise exr:bay-odds-convert {level=1}
Change the probabilities $\frac{1}{2}$, $\frac{3}{4}$ and $0.01$ into odds. Change the odds 1 to 4 and 5 to 2 into probabilities.
:::

::: exercise exr:bay-bags {level=1}
Bag A holds 3 red and 2 blue counters, and bag B holds 1 red and 4 blue counters. A fair coin chooses the bag, and a counter is taken at random from it. The counter is red. Find the probability that it came from bag A.
:::

::: exercise exr:bay-forecast {level=1}
In a town, it rains on 20% of the days. The forecast says "rain" on 90% of the days with rain and on 10% of the days without rain. Today the forecast says "rain". Find the probability of rain.
:::

::: exercise exr:bay-machines {level=2}
Three machines make 25%, 35% and 40% of the screws in a factory. Of their screws, 5%, 4% and 2% are faulty. A screw is faulty. Find the probability that each machine made it.
:::

::: exercise exr:bay-clinic {level=2}
Use the test with sensitivity 90% and specificity 95%. (a) In a group with the base rate 1%, how many of 10 000 people have a negative result but are ill? (b) In a clinic, the base rate is 30%. Find $P(I \mid T)$ and $P(I \mid T^{c})$ there.
:::

::: exercise exr:bay-rare {level=2}
An illness affects 1 person in 10 000. A test has sensitivity 99% and specificity 99%. Show that the probability of the illness after a positive result is exactly $\frac{1}{102}$.
:::

::: exercise exr:bay-taxi {level=2}
In a city, 85% of the taxis are green and 15% are blue. A taxi hit a car at night. A witness says that the taxi was blue. In tests at night, the witness names the right colour 80% of the time. Find the probability that the taxi was blue.
:::

::: exercise exr:bay-what-specificity {level=2}
The base rate is 1%. (a) Show that with specificity 95%, no sensitivity gives $P(I \mid T) \ge \frac{1}{2}$. (b) With sensitivity 90%, what specificity gives $P(I \mid T) \ge \frac{1}{2}$?
:::

::: exercise exr:bay-plus-minus {level=2}
A test has sensitivity 80% and specificity 90%, and the base rate is 5%. A person has a positive first result and a negative second result, and the two results are independent for each ill person and for each healthy person. Use odds to find the probability of the illness.
:::

::: exercise exr:bay-four-doors {level=2}
A game has four doors, with a car behind one of them and goats behind the others. You choose door 1. The host knows where the car is, and he opens two of the other doors, always with goats behind them. Then he offers you a change to the last closed door. Find the probability that you win the car if you change.
:::

::: exercise exr:bay-raise {level=3}
Let $A_1, \dots, A_k$ be a partition with $P(A_i) > 0$ for each $i$, and let $P(B) > 0$. (a) Prove that the $k$ answers of @thm:bay-general add up to 1. (b) Prove that $P(A_j \mid B) > P(A_j)$ exactly when $P(B \mid A_j) > P(B)$.
:::

::: exercise exr:bay-order {level=3}
Two tests have the likelihood ratios $L_1$ and $L_2$ for a positive result, and their results are independent for each ill person and for each healthy person. Prove that two positive results give the same probability of the illness in either order. Then prove that the pair of results has the likelihood ratio $L_1 L_2$.
:::

::: exercise exr:bay-random-host {level=3}
In the game of the three doors, the host does not know where the car is. You choose door 1, and he opens door 2 or door 3 at random. Let $G$ be the event "he opens door 3 and a goat is behind it". Find $P(G \mid C_i)$ for $i = 1, 2, 3$, and show that $P(C_1 \mid G) = P(C_2 \mid G) = \frac{1}{2}$.
:::

::: exercise exr:bay-blood {level=3}
In @pit:cnd-prosecutor, a city has 200 000 people, and exactly one of them left the blood. Each of the other people has the blood type with probability $\frac{1}{1000}$, independently. The police choose a man only because he has the type. Explain why the probability that he left the blood is about $\frac{1}{201}$.
:::

::: exercise exr:bay-many-tests {level=4}
Use the test with sensitivity 90% and specificity 95%, and the base rate 1%. The results are independent for each ill person and for each healthy person. (a) Find the least number of positive results that makes the probability of the illness at least 0.999. (b) Let a test have the likelihood ratio $L > 1$ for a positive result. Prove that after $n$ positive results the probability of the illness tends to 1 as $n$ grows. (c) A person has $k$ positive and $m$ negative results. Write the odds of the illness with the two likelihood ratios.
:::

## Talk about it

1. A city plans to test every adult for a rare illness. A doctor says that it is better to test only the people with signs of the illness. Use the base rate to explain the view of the doctor. What can a screening of everyone still give?
2. An advertisement says: "Our test is 99% accurate." What must you ask before you believe that a positive result means 99%?
3. In a court, an expert says that the chance of a match of the blood by chance is 1 in a million. What else does the court need to know before it can say how likely the accused is to be guilty?
4. Project. Play the game of the three doors 30 times with a friend as the host, with three cards for the doors. In 15 games keep your first choice, and in 15 games change. Count the wins. Put your results together with those of the class, and compare the shares with $\frac{1}{3}$ and $\frac{2}{3}$.
