---
title: Which plan is cheaper?
---

Look again at the two phone plans of the opening, $y = 4x + 50$ for plan A and $y = x + 110$ for plan B. Plan A starts lower, and plan B grows more slowly. So plan A is cheaper at first, and at some point plan B catches up. Where is that point, and what happens after it?

## The meeting point decides

The plans cost the same when $4x + 50 = x + 110$. This gives $3x = 60$ and $x = 20$. So the lines meet at $(20, 130)$. To decide which plan is cheaper for some $x$, we compare the costs, as in the [[linear-inequality]] $4x + 50 < x + 110$ of S11. The next theorem does this for all pairs of plans at once.

::: theorem thm:mdl-cheaper (Which of two models is lower)
Let $y = m_1 x + b_1$ and $y = m_2 x + b_2$ be two linear models with $m_1 > m_2$, and let
$$x^{*} = \frac{b_2 - b_1}{m_1 - m_2}.$$
Then $m_1 x + b_1 < m_2 x + b_2$ for $x < x^{*}$, the two values are equal for $x = x^{*}$, and $m_1 x + b_1 > m_2 x + b_2$ for $x > x^{*}$.
:::

::: proof
By @prop:mdl-sum, the difference of the two values is
$$(m_1 x + b_1) - (m_2 x + b_2) = (m_1 - m_2)x - (b_2 - b_1) = (m_1 - m_2)(x - x^{*}),$$
since $(m_1 - m_2)x^{*} = b_2 - b_1$. The first factor $m_1 - m_2$ is positive. So the difference has the sign of $x - x^{*}$: it is negative for $x < x^{*}$, zero for $x = x^{*}$, and positive for $x > x^{*}$.
:::

In words: the model with the larger rate is lower before the meeting point and higher after it. The model with the smaller rate wins for large inputs.

::: example ex:mdl-phone (The two phone plans)
Plan A has the larger rate, $m_1 = 4$ and $b_1 = 50$. Plan B has $m_2 = 1$ and $b_2 = 110$. Then $x^{*} = \frac{110 - 50}{4 - 1} = 20$. By @thm:mdl-cheaper, plan A is cheaper for less than 20 gigabytes, the plans cost the same at 20 gigabytes, and plan B is cheaper for more than 20 gigabytes. Check with 10 gigabytes: A costs 90 and B costs 120. With 30 gigabytes: A costs 170 and B costs 140.
:::

::: example ex:mdl-never (A non-example: plans that never change places)
Plan C costs 60 each month and 4 for each gigabyte. It has the same rate as plan A, so the theorem does not apply. The lines $y = 4x + 50$ and $y = 4x + 60$ are parallel, as in Chapter 5, and they never meet. Plan A is cheaper by 10 for every amount of data.

Plan D costs 40 each month and 3 for each gigabyte. Against plan A, $x^{*} = \frac{40 - 50}{4 - 3} = -10$. Every amount of data is at least 0, so it lies to the right of $-10$. So plan D is cheaper than plan A for all amounts of data. The meeting point exists, but outside the inputs that make sense.
:::

## Three plans

With three plans we compare them in pairs, and the meeting points split the inputs into ranges. @fig:mdl-three shows three ways to pay for a swimming pool.

::: figure fig:mdl-three {fig=s14-mdl-three width=0.65}
The monthly cost of three ways to pay for a pool: $y = 20x$ by the visit, $y = 10x + 60$ with a card, and $y = 150$ for a pass. The thick broken line is the cheapest cost for each number of visits. It changes from one plan to the next at 6 and at 9 visits.
:::

::: example ex:mdl-three (Three ways to pay)
A pool has three prices. P: 20 for each visit. Q: a card for 60 each month, and then 10 for each visit. R: a pass for 150 each month, with any number of visits. Which is cheapest for each number $x$ of visits in a month?

Step 1. Write the models: P is $y = 20x$, Q is $y = 10x + 60$, and R is $y = 150$, with the rate 0.

Step 2. Find the meeting points of the pairs. P and Q: $20x = 10x + 60$, so $x = 6$. Q and R: $10x + 60 = 150$, so $x = 9$. P and R: $20x = 150$, so $x = 7.5$.

Step 3. Use @thm:mdl-cheaper for each pair. For $x < 6$, P is cheaper than Q, and since $x < 7.5$, P is cheaper than R. For $6 < x < 9$, Q is cheaper than P, and since $x < 9$, Q is cheaper than R. For $x > 9$, R is cheaper than Q, and since $x > 7.5$, R is cheaper than P.

Step 4. Answer and check. Pay by the visit for up to 5 visits, take the card for 7 or 8 visits, and buy the pass for 10 or more visits. At 6 visits P and Q both cost 120, and at 9 visits Q and R both cost 150. Check with 8 visits: P costs 160, Q costs 140, and R costs 150.
:::

The meeting point 7.5 of P and R does not change the answer, because Q is cheaper than both there.

::: pitfall pit:mdl-one-number (One number is not the answer)
Asked which phone plan is cheaper, Lan finds $x = 20$ and writes "20 gigabytes". This is where the plans cost the same, not an answer to the question. The answer names a plan for each range of inputs: plan A below 20 gigabytes and plan B above. Test one input on each side to be sure which side is which.
:::

::: check chk:mdl-compare
1. Plan E costs $5x + 30$ and plan F costs $3x + 70$. For which $x$ is plan E cheaper?
2. Taxi A charges 10 at the start and 3 for each kilometre. Taxi B charges 4 at the start and 4 for each kilometre. Which taxi is cheaper for a ride of 4 km, and for a ride of 10 km? Where do the fares meet?
3. Two plans cost $6x + 25$ and $6x + 40$. Where do their lines meet?
4. Plan G costs 30 each month and 5 for each hour. Plan H costs 20 each month and 2 for each hour. Is plan H cheaper for every number of hours? Use @thm:mdl-cheaper.
:::
