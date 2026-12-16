---
title: "Bias in samples"
---

The poll of the Literary Digest had a huge sample and a huge error. A larger sample reduces the chance error of a statistic, as S13 showed and Chapter 8 will prove. But it does nothing against an error that comes from the way the sample is chosen or from who answers. Such an error is a bias. In this section we name three kinds of bias and measure one of them exactly.

## Selection bias

::: definition def:sty-selection-bias (Selection bias)
A survey has **selection bias** when its method of choosing the sample, or its sampling frame, systematically leaves out or favours a part of the population.
:::

A sample that is easy to reach often has selection bias. A reporter who asks shoppers in one market at noon on a weekday misses the people at work. A website that asks its readers to vote gets the answers of those who read the site and care enough to click. Such a sample chooses itself, and people with strong views choose to answer more often.

The Literary Digest built its list of 10 million names mostly from telephone directories and lists of car owners [@lusinchi2012]. In 1936 many poor voters had neither a telephone nor a car. For a long time this frame was given as the reason for the failure. Later studies found a second cause, and some judged it the main one [@squire1988; @lusinchi2012].

## Nonresponse bias

Of the 10 million people who got a card, only about 24% sent it back [@lusinchi2012]. The people who answer a survey may differ from those who do not.

::: definition def:sty-nonresponse (Nonresponse bias)
The **response rate** of a survey is the fraction of the chosen people who answer. A survey has **nonresponse bias** when the people who answer differ, in the question of the survey, from the people who were chosen but do not answer.
:::

The size of this bias follows from a weighted mean. Let a group have the response rate $r$, with $0 < r < 1$. Let $p_R$ be the proportion with a property among those who respond, and $p_N$ the proportion among those who do not. Let $p$ be the proportion in the whole group.

::: proposition prop:sty-nonresponse (The nonresponse identity)
With these names,
$$ p = r\, p_R + (1 - r)\, p_N \quad\text{and}\quad p_R - p = (1 - r)(p_R - p_N) . $$ {#eq:sty-nonresponse}
:::

::: proof
Let the group have $m$ members. Then $rm$ of them respond, and $p_R \cdot rm$ of these have the property. Of the $(1 - r)m$ who do not respond, $p_N (1 - r) m$ have the property. So the group has $r p_R m + (1 - r) p_N m$ members with the property, and dividing by $m$ gives the first equation. For the second, write $p_R = r p_R + (1 - r) p_R$ and subtract the first equation:
$$ p_R - p = (1 - r) p_R - (1 - r) p_N = (1 - r)(p_R - p_N) . $$
:::

The statistic that the survey reports is $p_R$, because it sees only those who respond. The second equation says that its error is the product of two numbers: the fraction $1 - r$ who do not respond, and the difference $p_R - p_N$ between the two kinds of people. The size of the sample does not appear in it at all.

::: corollary cor:sty-bounds (What the answers allow)
If only $r$ and $p_R$ are known, then the proportion $p$ in the whole group can be any number from $r p_R$ to $r p_R + 1 - r$.
:::

::: proof
The unknown $p_N$ can be any proportion from 0 to 1. By @eq:sty-nonresponse, $p = r p_R + (1 - r) p_N$ is smallest for $p_N = 0$ and largest for $p_N = 1$, and it takes every value between them.
:::

::: example ex:sty-digest (The response rate of 1936)
Suppose that 41% of those who sent back a card favoured Roosevelt, and use the response rate $r = 0.24$. Then the corollary allows any value of $p$ for the list of 10 million from $0.24 \cdot 0.41 \approx 0.10$ to $0.10 + 0.76 = 0.86$. @fig:sty-nonresponse shows this band. If the people on the list had voted like the whole country, with $p = 0.61$, then by @eq:sty-nonresponse
$$ p_N = \frac{0.61 - 0.24 \cdot 0.41}{0.76} \approx 0.67 . $$
So a difference of 26 percentage points between those who answered and those who did not would explain the whole error. This shows what is possible, not what happened.
:::

The difference of two percents is measured in **percentage points**. Above, $67\% - 41\% = 26$ percentage points. Measured as a percent change, the rise from 41% to 67% is about 63%. @sec:mis-percent shows how the two numbers are confused.

::: figure fig:sty-nonresponse {fig=s22-sty-nonresponse width=0.85}
The possible values of the proportion $p$ in a group when the response rate is $r$ and 41% of those who respond say yes. At $r = 0.24$ the band runs from about 0.10 to 0.86. It closes only at $r = 1$.
:::

::: pitfall pit:sty-large-sample (A larger sample does not cure bias)
A larger biased sample makes only the chance error smaller. The bias stays, because it comes from the method. A small simple random sample with a high response rate is better than a huge sample of volunteers. The Literary Digest had 2.4 million answers; a well designed poll of a few thousand people would have done better.
:::

## The wording of the question

A third source of bias is the question itself. People answer the question that they hear, and small changes in the words change the answers. A leading question suggests the answer, for example by calling a crossing "dangerous" before it asks whether the crossing needs a traffic light. A question can also ask two things at once, such as lower taxes and better schools. Some people give the answer that sounds good rather than the true one.

::: example ex:sty-wording (Two wordings)
A council asks two random halves of its sample two versions of one question. The data is invented. To "Should the town spend more on the library?" 62% say yes. To "Should the town raise taxes to spend more on the library?" 38% say yes. Both questions are about the same plan, but the second names its cost. Neither number is "the" opinion of the town. A report should give the exact words of the question with the number.
:::

A good survey tests its questions on a small group first, uses neutral words, and asks one thing at a time. It also reports its sampling frame, its method of choosing, its response rate and its questions, so that a reader can judge the bias.

::: check chk:sty-bias
1. A survey chooses 2000 people at random and 600 of them respond. Among those who respond, 70% support a plan. Between which two numbers can the proportion of supporters among all 2000 lie?
2. In the same survey, suppose that 40% of those who do not respond support the plan. Find the true proportion $p$ and the error $p_R - p$.
3. A radio station asks listeners to call in and say whether the speed limit should be lowered. Which kinds of bias can this survey have?
:::
