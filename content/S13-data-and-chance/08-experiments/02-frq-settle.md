---
title: When does the frequency settle down?
---

Mai and Leo each toss a coin 200 times. After each toss they find the relative frequency of heads so far. Do the two lists of relative frequencies look alike? And what happens to them when the number of tosses grows?

## The graph of relative frequency

::: definition def:frq-graph (Relative frequency graph) {lean="none: the school name for the plot of the running share of an event against the number of trials"}
Repeat an experiment, and after each trial find the relative frequency of an event A in all the trials so far. The points (number of trials, relative frequency) form the **relative frequency graph** of A.
:::

@fig:frq-settle shows the relative frequency graphs of heads for Mai and for Leo.

::: figure fig:frq-settle {fig=s13-frq-settle width=0.95}
The relative frequency of heads after each toss, for Mai's 200 tosses (solid) and Leo's 200 tosses (dashed). The dashed line is at $\tfrac{1}{2}$.
:::

::: example ex:frq-table (Two runs of 200 tosses)
Here are the numbers of heads and the relative frequencies at five points of the two runs.

| Tosses | Mai, heads | Mai, relative frequency | Leo, heads | Leo, relative frequency |
|---:|---:|---:|---:|---:|
| 10 | 7 | 0.7 | 3 | 0.3 |
| 20 | 12 | 0.6 | 8 | 0.4 |
| 50 | 24 | 0.48 | 21 | 0.42 |
| 100 | 54 | 0.54 | 41 | 0.41 |
| 200 | 102 | 0.51 | 98 | 0.49 |

After 10 tosses the two relative frequencies are far apart, 0.7 and 0.3. After 200 tosses both are close to $\tfrac{1}{2}$, the probability of a head.
:::

At the start the graphs jump up and down, and later they are much calmer. The next proposition explains this part of the picture.

::: proposition prop:frq-jump (Each new trial moves the relative frequency less)
Suppose that A happened in $f$ of the first $n$ trials. Then trial $n + 1$ changes the relative frequency of A by at most $\tfrac{1}{n + 1}$.
:::

::: proof
Before the trial, the relative frequency is $\tfrac{f}{n}$. Suppose that A happens in trial $n + 1$. Then the new relative frequency is $\tfrac{f + 1}{n + 1}$, and with the common denominator $n \times (n + 1)$ the change is
$$\frac{f + 1}{n + 1} - \frac{f}{n} = \frac{n \times (f + 1) - (n + 1) \times f}{n \times (n + 1)} = \frac{n - f}{n \times (n + 1)}.$$
Since $0 \leq n - f \leq n$, this change is from 0 to $\tfrac{n}{n \times (n + 1)} = \tfrac{1}{n + 1}$.

Suppose that A does not happen in trial $n + 1$. Then the new relative frequency is $\tfrac{f}{n + 1}$, and the change is $\tfrac{f}{n + 1} - \tfrac{f}{n} = \tfrac{n \times f - (n + 1) \times f}{n \times (n + 1)} = -\tfrac{f}{n \times (n + 1)}$. Since $0 \leq f \leq n$, this change is from $-\tfrac{1}{n + 1}$ to 0. In both cases the change is at most $\tfrac{1}{n + 1}$ in size.
:::

So the 11th toss moves the relative frequency by at most $\tfrac{1}{11}$, about 0.09, but the 101st toss by at most $\tfrac{1}{101}$, about 0.01. The proposition does not say where the graph ends up. Experience with coins, dice and pins shows a second fact: as the number of trials grows, the relative frequency tends to come close to the probability. This fact is called the law of large numbers. Jacob Bernoulli proved a form of it, and a later volume proves it.

::: example ex:frq-swamp (The coin does not need to catch up)
After 100 tosses, Leo had 41 heads, 9 fewer than half. Suppose that the next 100 tosses give exactly 50 heads. Find the relative frequency after 200 tosses, and after 1,000 more tosses with 500 heads.

Step 1. After 200 tosses: $41 + 50 = 91$ heads, so $\tfrac{91}{200} = 0.455$.

Step 2. After 1,200 tosses: $91 + 500 = 591$ heads, so $\tfrac{591}{1200} \approx 0.49$.

Step 3. Compare with 0.41. The new tosses did not make up the 9 missing heads. But the shortfall of 9 is shared out over more and more tosses, so the relative frequency moves towards $\tfrac{1}{2}$.
:::

::: example ex:frq-not-exact (A non-example: settling down is not reaching the probability)
Mai's relative frequency after 200 tosses is 0.51, not 0.5. She had 102 heads and 98 tails. The relative frequency comes close to the probability, but it usually does not hit it exactly, and the number of heads usually differs from half the tosses. In Notes you meet a run of 10,000 tosses in which heads were 134 more than tails.
:::

::: pitfall pit:frq-owed (The coin owes us heads)
Leo has tossed five tails in a row. "Now a head is more likely," he says, "because the relative frequency must come back to $\tfrac{1}{2}$." This is wrong. The coin does not remember the earlier tosses, and the next toss has the probability $\tfrac{1}{2}$ for a head, as before. The relative frequency comes back as in @ex:frq-swamp: new tosses dilute the old ones. Chapter 10 returns to this error.
:::

::: check chk:frq-settle
1. Use the table of @ex:frq-table. Which of the two runs was closer to $\tfrac{1}{2}$ after 50 tosses?
2. After 24 trials, A happened 9 times. What are the two possible relative frequencies after trial 25? By how much do they differ from $\tfrac{9}{24}$?
3. After 1,000 trials, can one more trial change the relative frequency from 0.3 to 0.35? Use @prop:frq-jump.
4. A die showed no 6 in its last 12 rolls. Is a 6 now more likely than $\tfrac{1}{6}$ on the next roll?
:::
