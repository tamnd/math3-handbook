---
title: "Observational studies and confounding"
---

A study follows 1000 adults for ten years. The people who drink coffee every day get a certain heart illness more often than the people who do not. Does coffee cause the illness? The study cannot say. It did not choose who drinks coffee; the people chose for themselves. And people who drink much coffee may differ from the others in other ways, for example in how much they smoke.

## Watching and doing

::: definition def:sty-observational (Observational study)
A study compares a **treatment group**, the subjects who get a treatment, with a **control group**, the subjects who do not. The study is an **observational study** when the subjects, or something other than the researchers, decide who is in which group. The researchers only observe.
:::

Here "treatment" is any condition whose effect we want to know, such as a drug, a diet or a habit. Some questions can only be studied by observation: nobody may force people to smoke for twenty years. Observational studies showed that smokers die of lung cancer far more often than non-smokers [@freedman2007, Chapter 2]. They can show a strong association. But an association does not by itself show which thing causes which, or whether a third thing causes both.

## Confounding

::: definition def:sty-confounding (Confounding variable)
A **confounding variable** of a comparison is a variable that differs between the treatment group and the control group and is also related to the response. Its effect is then mixed with the effect of the treatment.
:::

The next proposition shows how a confounding variable can make a difference out of nothing. Split each group by a variable with two levels, such as smokers and non-smokers.

::: proposition prop:sty-rate-mix (The rate of a group is a weighted mean)
In a group, a fraction $a$ of the members has level 1 of a variable and the fraction $1 - a$ has level 2. If the rate of an illness is $q_1$ among the members with level 1 and $q_2$ among those with level 2, then the rate in the whole group is
$$ a\, q_1 + (1 - a)\, q_2 . $$
If two groups have the same rates $q_1$ and $q_2$ within the levels, but the fractions $a$ and $b$ at level 1, then their overall rates differ by $(a - b)(q_1 - q_2)$.
:::

::: proof
Let the group have $m$ members. It has $am$ members at level 1, and $q_1 am$ of them are ill. It has $(1 - a)m$ at level 2, and $q_2 (1 - a) m$ of them are ill. So the rate of the group is $\frac{q_1 a m + q_2 (1 - a) m}{m} = a q_1 + (1 - a) q_2$. For two groups the difference of the rates is
$$ \big(a q_1 + (1 - a) q_2\big) - \big(b q_1 + (1 - b) q_2\big) = (a - b) q_1 - (a - b) q_2 = (a - b)(q_1 - q_2) . $$
:::

The difference is 0 when $a = b$ or when $q_1 = q_2$. So a variable with two levels confounds the comparison only if it is unequal in the two groups and also changes the rate. These are the two conditions of @def:sty-confounding.

::: example ex:sty-coffee (Coffee and smoking)
The numbers of this example are invented. Of 500 coffee drinkers, 60% smoke; of 500 other people, 20% smoke. In both groups 12% of the smokers and 4% of the non-smokers get the illness. So within each level, coffee makes no difference at all. By @prop:sty-rate-mix the rates of the groups are
$$ 0.6 \cdot 12\% + 0.4 \cdot 4\% = 8.8\% \quad\text{and}\quad 0.2 \cdot 12\% + 0.8 \cdot 4\% = 5.6\% . $$
That is 44 ill coffee drinkers and 28 ill others. The difference is $(0.6 - 0.2)(12\% - 4\%) = 3.2$ percentage points, and it comes from smoking only. @fig:sty-confound shows the two groups.
:::

::: figure fig:sty-confound {fig=s22-sty-confound width=1}
The rates of the illness in percent, with invented data. The width of each bar is the share of smokers or non-smokers in the group, and its height is the rate in that part. The dashed line is the rate of the whole group.
:::

In this example the confounding variable is known, so we can compare smokers with smokers and non-smokers with non-smokers. Good observational studies do this for every confounding variable they can think of. But a study can never be sure that it has thought of all of them. An unknown variable can still differ between the groups.

::: pitfall pit:sty-association (Association is not causation)
"People who do X are more often Y" does not mean "X causes Y". Ask three questions. Could Y cause X? Could a third variable cause both? Could the groups differ in the way their data was collected? Chapter 6 returns to this with the correlation coefficient, and Chapter 11 shows an example in which the comparison within levels and the overall comparison point in opposite directions.
:::

::: example ex:sty-reverse (Which way does it go?)
A survey finds that people who sleep little report more stress. Stress may cause poor sleep, poor sleep may cause stress, and a third variable such as long working hours may cause both. Only a study that changes one variable on purpose can separate them.
:::

::: check chk:sty-observational
1. In @prop:sty-rate-mix, take $a = 0.5$, $b = 0.1$, $q_1 = 0.2$ and $q_2 = 0.05$. Find both overall rates and their difference.
2. A study finds that children who eat breakfast get better marks. Name a possible confounding variable, and say why it fits both conditions of @def:sty-confounding.
3. Is a survey of 5000 people about their diet and their health an observational study or an experiment? Why?
:::
