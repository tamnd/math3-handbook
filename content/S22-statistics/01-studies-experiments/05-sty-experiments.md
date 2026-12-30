---
title: "Randomized controlled experiments"
---

In the early 1950s polio was one of the most feared diseases in the United States. It struck young children hardest, and it left many of them paralysed. In 1954 a vaccine made by Jonas Salk was tested on more than a million children [@meier1972]. Polio was rare, about 50 cases in 100,000 people in an average year of the 1950s, and its rate changed much from place to place and from year to year [@meier1972]. So a fall of the rate after the vaccine would prove nothing. The trial needed a control group, and the way this group was chosen decided whether the answer could be trusted.

## The experiment

::: definition def:sty-rce (Randomized controlled experiment)
An **experiment** is a study in which the researchers decide who gets the treatment. It is a **randomized controlled experiment** when a chance method puts the subjects into the treatment group and the control group. An example is a simple random sample of the subjects for the treatment group.
:::

::: definition def:sty-placebo (Placebo and double-blind)
A **placebo** is a dummy treatment that looks like the real one but has no active part, such as an injection of salt water. An experiment is **double-blind** when neither the subjects nor the people who measure the response know who is in which group.
:::

@fig:sty-design shows the plan. The placebo is needed because people respond to the idea of a treatment: patients often feel better after any pill. With a placebo, both groups get "a treatment", and only the active part differs. The blindness of the doctors is needed because many diagnoses need judgment. A doctor who knows that a child had the vaccine may, without meaning to, call a doubtful case something other than polio [@meier1972].

::: figure fig:sty-design {fig=s22-sty-design width=1}
The plan of a randomized controlled experiment. Only chance decides which volunteer is in which group.
:::

## The polio trial of 1954

The trial in fact had two designs, used in different areas [@meier1972]. In some areas the vaccine was offered to all children in the second grade of school, and the children of the first and third grades were the controls. These are called observed controls. In the other areas, the children whose parents agreed were split at random into a vaccine group and a placebo group, and the trial was double-blind. @fig:sty-salk shows the rates of polio, in cases per 100,000 children.

::: figure fig:sty-salk {fig=s22-sty-salk width=1}
Polio cases per 100,000 children in the trial of 1954 [@meier1972]. (a) The randomized double-blind areas. (b) The areas with observed controls.
:::

In the randomized areas, 57 of the 200,745 vaccinated children got polio and 142 of the 201,229 children with the placebo got polio. The rates are
$$ \frac{57}{200745} \cdot 100000 \approx 28 \quad\text{and}\quad \frac{142}{201229} \cdot 100000 \approx 71 . $$
The vaccine cut the rate to less than half. Chapter 10 shows that a difference of this size between groups of 200,000 is far too large to be the work of chance.

Now look at the children without consent. In the randomized areas they had a lower rate than the children of the placebo group, whose parents had agreed: 46 against 71. The families who volunteered tended to be better educated and better off [@meier1972]. Children of such families were more likely to get polio. Freedman and his coauthors explain this by hygiene: children in less clean homes often meet the virus early, while antibodies from their mothers still protect them [@freedman2007, Chapter 1]. So consent is a confounding variable.

The observed design compares the vaccinated children, who all had consent, with all children of grades 1 and 3, with and without consent. The control group is a mix of children with a high rate and children with a low rate, so its rate, 54, is too low. The design makes the vaccine look weaker than it is: 25 against 54, while the randomized design gives 28 against 71. The grades also differ in age, and the doctors knew which children were in grade 2.

## Why chance is fair

Why do the researchers not choose the groups themselves, so that they look alike? They can balance the variables that they know of, such as age. But they cannot balance what they do not know, and their own choices may favour one group without their noticing. A chance method balances all variables at once, the known and the unknown, on average. The next proposition makes this precise.

::: proposition prop:sty-balance (Random assignment balances every trait)
There are $2m$ subjects, and $k$ of them have some trait. A simple random sample of $m$ subjects forms the treatment group, and the other $m$ form the control group. Then the expected number of subjects with the trait in the treatment group is $\frac{k}{2}$, and the same holds for the control group.
:::

::: proof
Number the subjects with the trait from 1 to $k$. Let $X_i = 1$ if subject $i$ is in the treatment group and $X_i = 0$ if not. By @prop:sty-srs-chance with $n = m$ and $N = 2m$, subject $i$ is in the treatment group with the probability $\frac{m}{2m} = \frac12$. So the expected value of $X_i$ is $1 \cdot \frac12 + 0 \cdot \frac12 = \frac12$. The number of subjects with the trait in the treatment group is $X_1 + \cdots + X_k$. By the linearity of expectation, its expected value is $\frac12 + \cdots + \frac12 = \frac{k}{2}$. The control group has the other subjects with the trait, so the expected number there is $k - \frac{k}{2} = \frac{k}{2}$.
:::

The proposition holds for every trait at once, also for a gene that nobody has yet discovered. In a single experiment the two groups are not exactly equal, but for large groups the chance differences are small, and Chapter 10 measures them. So if the two groups differ in the response by much more than chance can explain, the only cause left is the treatment. This is the reason why a randomized controlled experiment can show cause, and why one observational study cannot.

::: pitfall pit:sty-volunteers (Volunteers are not a control group)
Comparing those who chose a treatment with those who did not is an observational study, even if the researchers give the treatment. In the polio trial the children without consent had a lower rate than the placebo group. A study that compared the vaccinated children with them would have underrated the vaccine. Randomize among the volunteers, and compare only the volunteers.
:::

Experiments have their limits. Some treatments may not be tested on people for ethical reasons, and some take decades to act. Then we must use observational studies, and judge them by their care with confounding variables.

::: check chk:sty-experiments
1. A school wants to test whether a new reading programme helps. Describe a randomized controlled experiment with 60 students. What plays the part of the placebo?
2. In @prop:sty-balance, take 100 subjects of whom 30 are older than 60. What is the expected number of these 30 in the treatment group?
3. Why was the rate of polio among the children without consent lower than in the placebo group?
:::
