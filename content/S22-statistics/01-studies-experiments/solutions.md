---
title: Solutions
---

## Check yourself

::: answer chk:sty-population
1. A parameter. The data covers every baby of the population, so it is a census, and 3.4 kg is the mean of the whole population.
2. The population is the 7 million adults, and the parameter is the proportion of them who trust the news. The sample is the 1200 people asked, and the statistic is $\frac{492}{1200} = 0.41$.
3. For example 1, 1, 0, 1, 0: three ones and two zeros, with the mean $\frac35 = 0.6$.
:::

::: answer chk:sty-random
1. By @prop:sty-srs-chance the probability is $\frac{8}{40} = \frac15$. There are $\binom{40}{8} = 76904685$ possible samples.
2. The firm has 600 workers, so it takes $\frac{50}{600} = \frac{1}{12}$ of each kind: 10 office workers and 40 factory workers.
3. Households with only mobile telephones, households with no telephone, and people who do not live in a household, such as students in a hall or the homeless.
:::

::: answer chk:sty-bias
1. Here $r = 0.3$ and $p_R = 0.7$. By @cor:sty-bounds, $p$ lies from $0.3 \cdot 0.7 = 0.21$ to $0.21 + 0.7 = 0.91$.
2. $p = 0.3 \cdot 0.7 + 0.7 \cdot 0.4 = 0.21 + 0.28 = 0.49$, and $p_R - p = 0.21$. Check: $(1 - 0.3)(0.7 - 0.4) = 0.21$.
3. Selection bias: only listeners of this station can call, and people with strong views call more often. The sample chooses itself, so it is not a random sample of any population.
:::

::: answer chk:sty-observational
1. $0.5 \cdot 0.2 + 0.5 \cdot 0.05 = 0.125$ and $0.1 \cdot 0.2 + 0.9 \cdot 0.05 = 0.065$. The difference is $0.06 = (0.5 - 0.1)(0.2 - 0.05)$.
2. For example the income of the family. It may differ between the groups, and it is related to marks through books, quiet rooms and help at home.
3. An observational study. The researchers ask, but they do not decide what anyone eats.
:::

::: answer chk:sty-experiments
1. Choose 30 of the 60 students by a simple random sample for the programme, and test all 60 at the end with blind markers. The placebo is an equal amount of extra time with ordinary reading.
2. $\frac{30}{2} = 15$.
3. Consent was related to the family. The families who did not consent tended to be less well off, and their children had a lower risk of polio. The placebo group consisted of children with consent.
:::

## Exercises

::: solution exr:sty-name
(a) The 2000 apples; their mean mass; the 40 weighed apples; 182 g.

(b) The 60,000 customers; the proportion of them who are pleased; the customers who answered, out of the 300 asked; 57%. The nonresponse can bias it.

(c) The 400 stops at that time; the median noise at all 400; the 25 stops; 71 dB.
:::

::: solution exr:sty-param-stat
(a) A parameter: the 28 students are the whole population. (b) A statistic. (c) A parameter. (d) A statistic: the chance of heads is the parameter, and the 200 tosses are a sample of the tosses of the coin.
:::

::: solution exr:sty-srs-chance
(a) $\binom{500}{25}$. (b) $\binom{499}{24}$, since the other 24 members come from the other 499 students. (c) $\binom{499}{24} \Big/ \binom{500}{25} = \frac{25}{500} = \frac{1}{20}$, which is $\frac{n}{N}$.
:::

::: solution exr:sty-alloc
The town has $10000$ households, and the sample takes $\frac{800}{10000} = \frac{2}{25}$ of each district: 120, 200 and 480 households. By @prop:sty-strata each household is chosen with the probability $\frac{2}{25} = 0.08$.
:::

::: solution exr:sty-wording
(a) The word "excellent" leads to yes. Neutral: "Should the mayor be elected for a second term?" (b) The word "waste" judges the answer. Neutral: "How many hours a day do you use your phone?" (c) It asks two things at once. Ask two questions, one about the lunch break and one about the exams.
:::

::: solution exr:sty-obs-exp
(a) Observational: the patients chose to walk. (b) A randomized experiment. (c) An experiment, since the city chose the streets, but not randomized; the streets with the most accidents in one year tend to have fewer the next year anyway, as Chapter 7 explains. (d) Observational.
:::

::: solution exr:sty-nonresp
(a) $r = 0.4$ and $p_R = 0.55$, so $p$ lies from $0.22$ to $0.22 + 0.6 = 0.82$. (b) $p = 0.4 \cdot 0.55 + 0.6 \cdot 0.35 = 0.22 + 0.21 = 0.43$, and $p_R - p = 0.12 = 0.6 \cdot 0.2$. (c) No. The bias $(1 - r)(p_R - p_N) = 0.12$ depends only on $r$, $p_R$ and $p_N$, not on the size of the sample.
:::

::: solution exr:sty-mix
(a) A: $0.7 \cdot 15\% + 0.3 \cdot 3\% = 11.4\%$. B: $0.3 \cdot 15\% + 0.7 \cdot 3\% = 6.6\%$. (b) $(0.7 - 0.3)(15\% - 3\%) = 4.8$ percentage points, and $11.4 - 6.6 = 4.8$. (c) It should compare old patients with old patients and young with young. Then the hospitals are equal.
:::

::: solution exr:sty-strata-mean
By @prop:sty-strata the estimate is $0.15 \cdot 6.5 + 0.25 \cdot 5.0 + 0.6 \cdot 3.2 = 0.975 + 1.25 + 1.92 = 4.145$ hours, about 4.1 hours. The plain mean 4.9 gives each district the same weight, but the third district has 60% of the households.
:::

::: solution exr:sty-rows
(a) A student is asked exactly when the die shows the row of the student, with the probability $\frac16$. (b) The method can choose only 6 groups, the 6 rows. A simple random sample can choose any of $\binom{30}{5} = 142506$ groups. (c) In a simple random sample every group of 5 has the same probability. Here a group of students from two rows has the probability 0.
:::

::: solution exr:sty-plots
(a) Choose 10 of the 20 plots by a simple random sample for the fertilizer, treat all plots the same in every other way, and compare the mean harvests. (b) The best looking plots may have better soil or more sun, which are then confounding variables. (c) The control plots get no fertilizer; plants do not respond to expectation, so no placebo is needed. But a person who judges the harvest by eye should not know the groups.
:::

::: solution exr:sty-salk-rates
$\frac{56}{221998} \cdot 100000 \approx 25.2$, $\frac{391}{725173} \cdot 100000 \approx 53.9$ and $\frac{54}{123605} \cdot 100000 \approx 43.7$. The fair comparison is the rate of children with consent who did not get the vaccine. This design has no such group: every child of grade 2 with consent was vaccinated, and in grades 1 and 3 consent was not asked.
:::

::: solution exr:sty-balance-small
(a) AB: 2, AC: 1, AD: 1, BC: 1, BD: 1, CD: 0. (b) Each group has the probability $\frac16$, so the expected number is $\frac{2 + 1 + 1 + 1 + 1 + 0}{6} = 1 = \frac{2}{2}$, as @prop:sty-balance says. (c) Both smokers are in one group for AB and for CD, so the probability is $\frac{2}{6} = \frac13$.
:::

::: hint exr:sty-one-side
Count the groups of $m$ that contain all $k$ subjects: their other $m - k$ members come from the $2m - k$ other subjects.
:::

::: solution exr:sty-one-side
(a) The treatment group is equally likely to be each of the $\binom{2m}{m}$ groups of $m$ subjects. It contains all $k$ subjects with the trait exactly when its other $m - k$ members are chosen from the $2m - k$ subjects without the trait, in $\binom{2m-k}{m-k}$ ways. So the probability is $\binom{2m-k}{m-k} \big/ \binom{2m}{m}$.

(b) $\binom{16}{6} \big/ \binom{20}{10} = \frac{8008}{184756} \approx 0.043$, and for $m = 100$, $k = 10$ the probability is about 0.00077.

(c) In a large experiment a strong imbalance of a trait is unlikely, even for a trait that nobody measured.
:::

::: hint exr:sty-reverse-mix
Give the treatment mostly to severe cases. For example, let 20% of the severe and 2% of the mild cases die with the treatment, and 30% and 4% without it. Let 75% of the treated patients and 25% of the untreated patients be severe cases.
:::

::: solution exr:sty-reverse-mix
With the numbers of the hint, the death rate with the treatment is $0.75 \cdot 20\% + 0.25 \cdot 2\% = 15.5\%$, and without it $0.25 \cdot 30\% + 0.75 \cdot 4\% = 10.5\%$. So the treatment looks worse in the whole group, although it is better for each kind of case. For this, the treated group must have a much larger fraction of severe cases, and severe cases must die much more often than mild ones.
:::

::: hint exr:sty-random-response
Split by the coin: on heads the answer is "yes" with the probability $p$, and on tails always.
:::

::: solution exr:sty-random-response
(a) The coin shows heads with the probability $\frac12$, and then the answer is "yes" with the probability $p$. It shows tails with the probability $\frac12$, and then the answer is "yes" for sure. By the law of total probability of S21, $y = \frac12 p + \frac12 \cdot 1$. (b) $p = 2y - 1 = 2 \cdot 0.62 - 1 = 0.24$. (c) Nobody, not even the person who asks, can tell whether a given "yes" came from the coin or from the truth. So an honest answer does not expose the student.
:::

::: hint exr:sty-salk-consent
The share of consent is $a = \frac{221998}{221998 + 123605} \approx 0.642$. Solve $53.9 = a\, q + (1 - a) \cdot 43.7$ for $q$.
:::

::: solution exr:sty-salk-consent
With $a \approx 0.642$, @prop:sty-rate-mix gives $53.9 = 0.642\, q + 0.358 \cdot 43.7$, so $q = \frac{53.9 - 15.6}{0.642} \approx 59.6$. This estimate of the rate of children with consent but without the vaccine is well above 54, so the observed design underrated the vaccine. It is still below 71. The two kinds of areas were different places, the grades differ in age, and the assumptions need not hold.
:::
