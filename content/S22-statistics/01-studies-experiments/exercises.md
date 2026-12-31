---
title: Exercises
---

::: exercise exr:sty-name {level=1}
For each study, name the population, the parameter, the sample and the statistic.

(a) A farmer weighs 40 of the 2000 apples of her harvest, and their mean mass is 182 g.

(b) An online shop sends a question to 300 of its 60,000 customers, and 57% of those who answer are pleased with the delivery.

(c) A city measures the level of noise at 25 of its 400 bus stops at 8 o'clock on a Monday, and the median is 71 dB.
:::

::: exercise exr:sty-param-stat {level=1}
Is the number in italics a parameter or a statistic?

(a) Of the 28 students of a class, *75%* have a brother or a sister. The question is about this class.

(b) A sample of 1500 voters gives the party *31%* of the votes.

(c) The mean age of all members of a parliament is *52* years.

(d) In 200 tosses of a coin, *104* are heads. The question is about the chance of heads for this coin.
:::

::: exercise exr:sty-srs-chance {level=1}
A simple random sample of 25 students is chosen from the 500 students of a school.

(a) How many possible samples are there? Write the answer as a binomial coefficient.

(b) How many of them contain a given student?

(c) Find the probability that this student is chosen, from (a) and (b) and from @prop:sty-srs-chance.
:::

::: exercise exr:sty-alloc {level=1}
A town has three districts with 1500, 2500 and 6000 households. A survey takes a stratified sample of 800 households with proportional allocation. How many households does it take from each district? What is the probability that a given household is chosen?
:::

::: exercise exr:sty-wording {level=1}
Say what is wrong with each question, and write a neutral version.

(a) "Do you agree that our excellent mayor deserves a second term?"

(b) "How many hours a day do you waste on your phone?"

(c) "Should the school have a longer lunch break and fewer exams?"
:::

::: exercise exr:sty-obs-exp {level=1}
Is each study an observational study or an experiment? If it is an experiment, is it randomized?

(a) A doctor compares the blood pressure of 200 patients who chose to take a daily walk with 200 who did not.

(b) A teacher tosses a coin for each of 50 students to decide who gets a practice test before an exam.

(c) A city puts speed cameras on the ten streets with the most accidents and compares the numbers of accidents a year later.

(d) A researcher finds that people who live near a park report better health than people who do not.
:::

::: exercise exr:sty-nonresp {level=2}
A survey chooses 1000 people at random, and 400 of them respond. Of those who respond, 55% support a new road.

(a) Between which two values can the proportion $p$ of supporters among all 1000 lie?

(b) Suppose that 35% of those who do not respond support the road. Find $p$ and the error $p_R - p$.

(c) A second survey of 10,000 people has the same response rate and the same kinds of people. Does it have a smaller bias? Use @eq:sty-nonresponse.
:::

::: exercise exr:sty-mix {level=2}
Two hospitals treat the same illness, and the numbers are invented. In both hospitals 15% of the old patients and 3% of the young patients die. In hospital A, 70% of the patients are old; in hospital B, 30% are old.

(a) Find the death rate of each hospital.

(b) Check the difference with the formula of @prop:sty-rate-mix.

(c) A newspaper writes that hospital A is worse. What should it compare instead?
:::

::: exercise exr:sty-strata-mean {level=2}
The town of @exr:sty-alloc asks how many hours a day the television is on. The means in the three parts of the sample are 6.5, 5.0 and 3.2 hours. Estimate the mean for the whole town. Why would the plain mean $\frac{6.5 + 5.0 + 3.2}{3}$ of the three numbers be wrong?
:::

::: exercise exr:sty-rows {level=2}
A class of 30 sits in 6 rows of 5. A teacher throws a die and asks the 5 students of the row with the number thrown.

(a) Prove that each student is asked with the probability $\frac16$.

(b) How many different groups of 5 can this method choose? How many can a simple random sample of 5 choose?

(c) Explain why the method is not a simple random sample.
:::

::: exercise exr:sty-plots {level=2}
A gardener wants to test a new fertilizer on 20 plots of a field. The plots on the south side get more sun.

(a) Describe a randomized controlled experiment.

(b) What can go wrong if the gardener puts the fertilizer on the 10 plots that look best?

(c) What plays the part of the placebo here, and does the experiment need to be blind?
:::

::: exercise exr:sty-salk-rates {level=2}
In the areas of the polio trial with observed controls, polio struck 56 of the 221,998 vaccinated children and 391 of the 725,173 children of grades 1 and 3. It also struck 54 of the 123,605 children of grade 2 without consent [@meier1972]. Compute the three rates per 100,000 to one decimal place. Which rate would be the fair comparison for the vaccinated children? Does this design give it?
:::

::: exercise exr:sty-balance-small {level=2}
Four subjects A, B, C and D take part in an experiment, and A and B are smokers. A simple random sample of 2 forms the treatment group.

(a) List the 6 possible treatment groups, and for each give the number of smokers in it.

(b) Find the expected number of smokers in the treatment group, and compare with @prop:sty-balance.

(c) What is the probability that both smokers are in the same group?
:::

::: exercise exr:sty-one-side {level=3}
There are $2m$ subjects, and $k \le m$ of them have a trait. A simple random sample of $m$ forms the treatment group.

(a) Prove that the probability that all $k$ subjects with the trait are in the treatment group is $\binom{2m-k}{m-k} \Big/ \binom{2m}{m}$.

(b) Compute it for $m = 10$, $k = 4$ and for $m = 100$, $k = 10$.

(c) What do the numbers say about large experiments?
:::

::: exercise exr:sty-reverse-mix {level=3}
Use @prop:sty-rate-mix to make up the numbers of a study of a treatment for an illness with mild and severe cases. In each kind of case, a smaller fraction of the patients should die with the treatment than without. But in the whole group, a larger fraction should die with the treatment. What must be true of the fractions of severe cases?
:::

::: exercise exr:sty-random-response {level=3}
A survey wants the proportion $p$ of students who have cheated in an exam, a question that many students answer falsely. Each student tosses a coin in secret. On heads, the student answers the question truthfully. On tails, the student says "yes" whatever the truth.

(a) Prove that the probability of the answer "yes" is $y = \frac12 p + \frac12$.

(b) In a sample, 62% of the answers are "yes". Estimate $p$.

(c) Why may students answer more honestly with this method?
:::

::: exercise exr:sty-salk-consent {level=4 source=meier1972}
Use the numbers of @exr:sty-salk-rates. Assume that grades 1 and 3 had the same share of children with consent as grade 2. Assume also that their children without consent had the rate of the children of grade 2 without consent. Use @prop:sty-rate-mix to estimate the rate of the children of grades 1 and 3 with consent. Compare it with the placebo rate 71 of the randomized areas, and give one reason why the two numbers can still differ.
:::

## Talk about it

1. Explain to a friend who has not studied statistics why the poll of 1936, with 2.4 million answers, did worse than a careful poll of a few thousand people.
2. A newspaper writes: "Students who play a musical instrument get better marks in mathematics." Talk about what this study can show and what it cannot. Which experiment would answer the question of cause, and could it be done?
3. Is it fair to give some sick people a placebo when a treatment may help them? Talk about why the polio trial used a placebo, and when such a trial is not allowed.
4. Project. Find the report of a recent opinion poll from a polling firm or a statistics office. Write down the population, the sampling frame, the method, the sample size, the response rate and the words of one question. Which kinds of bias could affect it? Present your judgment to the class.
