---
title: "Cause, time and regression"
---

A common mistake is to read a cause into data that cannot show one. Chapter 6 showed that a correlation does not prove a cause (@sec:crr-cause), as with shoe size and reading (@ex:crr-shoes). This section adds two more ways to see a false cause: an order in time and a pull towards the mean.

## After this, so because of this

::: definition def:mis-post-hoc (Post hoc fallacy)
The **post hoc fallacy** is the conclusion that an event B was caused by an event A, only because B came after A. The name comes from the Latin phrase "post hoc, ergo propter hoc": after this, so because of this.
:::

Huff calls his chapter on this mistake "Post Hoc Rides Again" [@huff1954]. The mistake is natural, because a cause always comes before its effect. But the converse fails: many events come before an effect without causing it.

::: example ex:mis-cold (A cure for a cold)
A man with a cold drinks a herbal tea for a week. After the week the cold is gone. He says that the tea cured him. But most colds end within a week or two without any treatment, so this gives no evidence for the tea. To test the tea, we need a group that gets the tea and a group that does not, as in Chapter 1.
:::

## Regression to the mean

The next mistake is harder to see. It appears whenever we choose people, or places, because of an extreme value, and then measure them again. Chapter 7 found the [[regression-effect|regression effect]] with the least-squares line (@def:lsl-regression-effect): the pairs with an extreme first value have, on average, a less extreme second value. Here we see the same effect in a small model where every number can be counted, with no line at all.

Think of a test score as the sum of two parts. One part is the real skill of the student. The other part is luck: the questions that came up, the sleep of the night before. A student with a top score probably has high skill, and probably had good luck as well. At the next test the skill stays, but the luck is new.

::: example ex:mis-skill-luck (Skill and luck)
The numbers of this model are invented. Each student has a skill $s$, one of 1, 2, 3, 4 or 5. On each of two tests the student has a luck $\ell_1$ or $\ell_2$, one of $-2$, $-1$, 0, 1 or 2. The scores are $t_1 = s + \ell_1$ and $t_2 = s + \ell_2$. All $5^3 = 125$ triples $(s, \ell_1, \ell_2)$ are equally likely, so we take a class of 125 students, one for each triple. The scores run from $-1$ to 7, and the mean of each test is 3.
:::

::: proposition prop:mis-regression (The second score of a group)
In @ex:mis-skill-luck, take the students whose first score is $t$, for $t$ from $-1$ to 7. Their mean second score is $\frac{t + 3}{2}$.
:::

::: proof
A student has $t_1 = t$ when $s + \ell_1 = t$. For a given skill $s$ there is one such luck, $\ell_1 = t - s$, if this number lies from $-2$ to 2. So the skills of the group are the whole numbers $s$ with $1 \leq s \leq 5$ and $t - 2 \leq s \leq t + 2$, that is, from $u = \max(1, t - 2)$ to $v = \min(5, t + 2)$. Each pair $(s, \ell_1)$ appears with all 5 values of $\ell_2$. So the group has 5 students for each skill from $u$ to $v$, and the mean of their $\ell_2$ is $\frac{-2 - 1 + 0 + 1 + 2}{5} = 0$. The mean of $t_2 = s + \ell_2$ is the mean of the skills from $u$ to $v$, plus 0. The mean of consecutive whole numbers is the mean of the first and the last, $\frac{u + v}{2}$. If $t \leq 3$, then $u = 1$ and $v = t + 2$, so $u + v = t + 3$. If $t \geq 3$, then $u = t - 2$ and $v = 5$, so again $u + v = t + 3$. So the mean second score is $\frac{t + 3}{2}$.
:::

The mean second score $\frac{t + 3}{2}$ lies halfway between the first score $t$ and the mean 3 of the class. @fig:mis-regression shows it. The students with the top first scores, 6 and 7, are 15 students. Their mean first score is $\frac{19}{3} \approx 6.3$, and their mean second score is $\frac{14}{3} \approx 4.7$. The 15 students with the lowest first scores, $-1$ and 0, have the mean first score $-\frac{1}{3}$ and the mean second score $\frac{4}{3}$. The best got worse and the worst got better, though nothing changed between the tests.

::: figure fig:mis-regression {fig=s22-mis-regression width=0.8}
The mean second score of the students with each first score in @ex:mis-skill-luck. The points lie on the line $t_2 = \frac{t_1 + 3}{2}$, which is flatter than the dashed line of equal scores.
:::

This is the regression effect of Chapter 7 in an exact form. The line through the means has the slope $\frac12$. Skill and luck have the same spread here, so on average half of an extreme deviation is skill and half is luck. The spread of the second scores is the same as the spread of the first scores. So the class does not become more alike; only a group chosen for an extreme first value moves towards the mean.

A sports team with its best year in a league, or a pupil with the lowest mark of a class, usually moves towards the mean next time. Part of the extreme value was luck, and the luck does not repeat. To credit the change to an action taken in between is the regression fallacy of Chapter 7 (@pit:lsl-fallacy).

::: pitfall pit:mis-regression-cause (Treating the worst group)
A town puts speed cameras on the 10 roads with the most accidents last year, and the next year these roads have fewer accidents. By regression to the mean they would probably have fewer accidents with no cameras. To find the effect of the cameras, take a group of dangerous roads and give cameras to half of them, chosen at random (@def:sty-rce).
:::

::: check chk:mis-cause
1. A woman feels pain in her back on its worst day and visits a healer. Two days later the pain is less. Name two reasons that do not involve the healer.
2. In @ex:mis-skill-luck, find the mean second score of the students with the first score 5.
3. Explain why the students with the first score 3 have the mean second score 3.
:::
