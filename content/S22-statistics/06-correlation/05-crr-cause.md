---
title: "Correlation and cause"
---

A strong correlation invites a story: "more $x$ makes more $y$". Chapter 1 showed that an association in an [[observational-study|observational study]] does not prove a cause (@pit:sty-association). A correlation coefficient is a number for such an association, and the same warning holds for it. In this section we list the ways in which a correlation can arise and say which designs can tell them apart.

## Four ways to get a correlation

Suppose that two variables $x$ and $y$ have a strong correlation in some data. There are four common explanations, and more than one can hold at the same time.

1. $x$ affects $y$. Hot weather makes people thirsty, so the shop sells more drinks.
2. $y$ affects $x$. The cause runs the other way. Towns with more police officers have more crimes, partly because towns with many crimes hire more police officers.
3. A third variable affects both. A [[confounding-variable|confounding variable]] $w$ affects $x$ and $y$, and $x$ and $y$ move together although neither affects the other.
4. Chance. In a small list, a correlation can arise from the luck of the draw. Chapter 10 shows how to judge whether a result is larger than chance would give.

::: example ex:crr-shoes (Shoe size and reading)
In an invented primary school, the shoe sizes and the reading scores of 300 pupils aged 6 to 11 have $r = 0.7$. Big feet do not help anybody to read. The age affects both: older pupils have bigger feet, and they have had more years of reading. Within the pupils of one age, the correlation is close to 0.
:::

::: example ex:crr-sunburn (Cold drinks and sunburn)
In an invented town, the number of cold drinks sold and the number of people treated for sunburn on summer days have a strong positive correlation. Cold drinks do not burn the skin. Sunny, hot days bring both: more people drink, and more people stay in the sun.
:::

In both examples, the confounding variable is easy to see once we name it. In real studies it is often hidden. The people who choose to do something often differ in other ways from the people who do not, as in the coffee drinkers of @ex:sty-coffee.

## Variables that grow with time

Many quantities grow from year to year: the population of a city, the prices in its shops, the number of its phones, the number of its doctors. Any two such series have a strong positive correlation across years, because time is the confounding variable. A correlation of two series over time says that both changed. It says little about a link between them.

::: pitfall pit:crr-time (Two rising series)
A plot of 20 years of two quantities that both rise gives points close to a rising line, and $r$ can be above 0.9. Before we read such an $r$, we ask whether each quantity would rise anyway. A fairer comparison uses the changes from year to year, or the values per person.
:::

## How to find a cause

The surest way to show that $x$ affects $y$ is a [[randomized-controlled-experiment|randomized controlled experiment]] (@def:sty-rce). Chance decides which units get which value of $x$. By @prop:sty-balance, chance balances the confounding variables between the groups, known and unknown. So a difference in $y$ between the groups is the effect of $x$, up to chance.

Often an experiment is not possible or not allowed. We cannot assign the age of pupils, and we must not assign smoking. Then the evidence for a cause comes from many observational studies together. A cause is more believable when the association is strong and appears in many groups and in many studies. It also helps when the cause comes before the effect, when more of the cause gives more of the effect, and when a mechanism explains it.

::: remark rem:crr-smoking
In the 1950s, studies of smokers and lung cancer found strong associations in many countries and many groups. More cigarettes a day went with a higher risk, and experiments on animals showed a mechanism. No randomized experiment on persons was ever made, but the evidence together convinced the scientists that smoking causes lung cancer [@freedman2007].
:::

## Weak correlation, strong effect

The other direction also fails: a small $r$ does not prove that there is no effect.

::: pitfall pit:crr-zero (A small r does not mean no effect)
A correlation near 0 can hide a strong relation that follows a curve, as in @ex:crr-parabola. It can also hide an effect that only some persons show. A medicine may help one patient in ten a great deal and leave the others as they are. Then the correlation between the dose and the health of all the patients is small, but the effect is real for those it helps.
:::

::: example ex:crr-range (A narrow range of x)
A university admits only students with high entrance scores. Among its students, the entrance score and the first-year marks have a small correlation, perhaps $r = 0.2$. This does not show that the entrance test predicts nothing. The weak students are not in the data, so the range of the entrance scores is narrow, and a narrow range makes the cloud round. Among all the candidates, the correlation can be much larger.
:::

::: check chk:crr-cause
In an invented survey of 50 towns, the number of fire engines and the number of fires in a year have $r = 0.85$. (a) Give an explanation of the second kind, where $y$ affects $x$. (b) Name a confounding variable. (c) Does the survey show that fire engines cause fires?
:::
