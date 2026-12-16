---
title: "Simpson's paradox"
---

Over the six departments of the opening, men had the higher admission rate, and inside most departments women had the higher rate. This section shows how both can be true.

## A reversal in a small table

We start with a small invented example, where the reversal is complete.

::: example ex:mis-clinics (Two clinics)
The numbers of this example are invented. Two clinics P and Q treat patients with a mild form and with a severe form of an illness. The table gives the numbers of patients who recover, out of the numbers treated.

| | Mild | Severe | All |
|---|---|---|---|
| Clinic P | 90 of 100 (90%) | 300 of 400 (75%) | 390 of 500 (78%) |
| Clinic Q | 340 of 400 (85%) | 70 of 100 (70%) | 410 of 500 (82%) |

Clinic P has the higher rate of recovery for the mild form and for the severe form. But clinic Q has the higher rate over all its patients.
:::

The table has no error. The reason is in the mix of patients. Clinic P treats mostly severe cases, 400 of its 500 patients. Clinic Q treats mostly mild cases. Mild cases recover more often at both clinics. So clinic Q gets a high overall rate from its easy patients.

::: definition def:mis-simpson (Simpson's paradox)
Data are split into groups, and two treatments, or two kinds of people, are compared by a rate. **Simpson's paradox** occurs when one comparison holds inside every group, and the opposite comparison holds for the totals over all groups.
:::

The name "paradox" is not exact, because nothing contradicts. The two comparisons answer two different questions, as the next statement shows.

## Rates as weighted means

In Chapter 1 we found that the rate of a group with two levels of a variable is a weighted mean of the two rates (@prop:sty-rate-mix). The same holds with any number of groups.

::: proposition prop:mis-rate-weights (The total rate is a weighted mean)
Split $n$ people into $k$ groups with the sizes $n_1, \ldots, n_k$, and let $q_j$ be the rate of an event in group $j$. Then the rate of the event among all $n$ people is
$$ \sum_{j=1}^{k} w_j q_j \quad\text{with}\quad w_j = \frac{n_j}{n} . $$
The weights $w_j$ are positive and add up to 1.
:::

::: proof
Group $j$ has $n_j q_j$ people with the event. So the total number with the event is $\sum_j n_j q_j$, and the total rate is $\frac1n \sum_j n_j q_j = \sum_j \frac{n_j}{n} q_j$. The weights add up to $\frac{1}{n}\sum_j n_j = 1$.
:::

So the total rate is a [[weighted-mean|weighted mean]] of the group rates (@def:dst-weighted), and the weights are the shares of the groups. Two totals can differ because the group rates differ, or because the weights differ. With equal weights, the reversal cannot happen.

::: proposition prop:mis-equal-weights (With equal weights there is no reversal)
Let two treatments have the rates $p_j$ and $q_j$ in groups $j = 1, \ldots, k$, with $p_j \geq q_j$ for every $j$. If both treatments have the same weights $w_1, \ldots, w_k$, then
$$ \sum_{j=1}^{k} w_j p_j \geq \sum_{j=1}^{k} w_j q_j . $$
If $p_j > q_j$ for at least one $j$, the inequality is strict.
:::

::: proof
The difference of the two sides is $\sum_j w_j (p_j - q_j)$. Each term is a positive weight times a number that is at least 0, so the sum is at least 0. If one term has $p_j > q_j$, that term is positive, and so is the sum.
:::

In @ex:mis-clinics the weights differ. Clinic P has the weights 0.2 and 0.8 for mild and severe, and clinic Q has 0.8 and 0.2. The total rates are $0.2 \cdot 90\% + 0.8 \cdot 75\% = 78\%$ and $0.8 \cdot 85\% + 0.2 \cdot 70\% = 82\%$. If we give clinic Q the weights of clinic P, its rate becomes $0.2 \cdot 85\% + 0.8 \cdot 70\% = 73\%$. Now P is better, as @prop:mis-equal-weights says.

So a reversal needs two things: group rates that differ strongly from group to group, and two treatments with different mixes of groups. The variable that defines the groups, here the form of the illness, is a [[confounding-variable|confounding variable]] (@def:sty-confounding): it is linked with the clinic, and it changes the chance of recovery.

## The Berkeley admissions

Now we can read the data of the opening. The table gives the counts for the six largest departments in 1973 [@bickel1975].

| Department | Men admitted | Men applied | Rate | Women admitted | Women applied | Rate |
|---|---|---|---|---|---|---|
| A | 512 | 825 | 62.1% | 89 | 108 | 82.4% |
| B | 353 | 560 | 63.0% | 17 | 25 | 68.0% |
| C | 120 | 325 | 36.9% | 202 | 593 | 34.1% |
| D | 138 | 417 | 33.1% | 131 | 375 | 34.9% |
| E | 53 | 191 | 27.7% | 94 | 393 | 23.9% |
| F | 22 | 373 | 5.9% | 24 | 341 | 7.0% |
| All | 1198 | 2691 | 44.5% | 557 | 1835 | 30.4% |

@fig:mis-shares shows the weights, the shares of the applicants who applied to each department. Of the 2691 men, 825 + 560 = 1385, or 51.5%, applied to A and B. These departments admitted more than 60% of their applicants. Of the 1835 women, only 133, or 7.2%, applied to A and B. The other women applied mostly to C, D, E and F, which admitted at most 35% of their applicants.

::: figure fig:mis-shares {fig=s22-mis-shares width=1}
The percent of all male applicants (white bars) and of all female applicants (shaded bars) who applied to each of the six departments of Berkeley in 1973 [@bickel1975]. Under each department is its admission rate for men and women together.
:::

By @prop:mis-rate-weights the overall rate of the men is a weighted mean with large weights on the easy departments. The overall rate of the women has large weights on the hard departments. So the overall rates mostly compare the choices of departments, not the decisions of the departments.

::: example ex:mis-standard (Equal weights for Berkeley)
Give the women's rates the weights of the men. This means $\frac{825}{2691}$ for A, $\frac{560}{2691}$ for B, and so on. The weighted mean of the women's rates is then about 51.6%, against 44.5% for the men with the same weights. Now give the men's rates the weights of the women. The weighted mean is about 30.2%, against 30.4% for the women. With either set of equal weights, the women's rate is at least as high as the men's rate.
:::

Bickel, Hammel and O'Connell studied all the departments of Berkeley in this way [@bickel1975]. They concluded that the difference in the totals came from the departments to which women applied, and not from a bias of the departments against women. The departments that many women chose had more applicants per place, and they admitted a smaller share of everyone.

::: pitfall pit:mis-always-split (Splitting is not always right)
After this example one may think that the split table is always the right one. That is false. The split must use a variable that comes before the treatment and affects the result, as the form of the illness or the department. If we split by a variable that the treatment itself changes, the split can hide a real effect. Which table to use depends on the question, not on the arithmetic.
:::

::: check chk:mis-simpson
1. In @ex:mis-clinics, give clinic P the weights of clinic Q, 0.8 for mild and 0.2 for severe. Find its rate, and compare it with 82%.
2. A school has a pass rate of 70% for boys and 60% for girls in each of two subjects. Can the girls have the higher pass rate over both subjects together? Explain with the weights.
3. In the Berkeley table, find the rate of department A for men and women together.
:::
