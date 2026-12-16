---
title: "Percents that mislead"
---

Percents are easy to compute and easy to misread. Most mistakes with percents come from a change of the whole, the base, without a word about it. This section uses the [[percent-change|percent change]] of S9.

## Points and percents

::: definition def:mis-points (Percentage point)
Let a rate change from $p_1\%$ to $p_2\%$. The difference $p_2 - p_1$ is the change in [[percentage-point|percentage points]], as in @sec:sty-bias. The percent change of the rate is $\frac{p_2 - p_1}{p_1} \cdot 100\%$.
:::

::: example ex:mis-points (A rate of interest)
A bank raises its rate of interest from 4% to 6%. The rise is 2 percentage points. The percent change of the rate is $\frac{6 - 4}{4} = 50\%$. A report that says "the rate rose by 2%" is unclear: 2% of 4% is only 0.08 percentage points.
:::

The two numbers can tell different stories. A party that grows from 2% to 4% of the votes has gained only 2 percentage points, but it has doubled its share. A careful report gives both, or gives the two rates.

## Relative risk and absolute risk

::: example ex:mis-risk (A risk that doubles)
The numbers of this example are invented. A study finds that a medicine raises the risk of a rare side effect from 1 in 10 000 to 2 in 10 000 people. A headline says: "Medicine doubles the risk." That is a rise of 100%. The absolute rise is 1 person in 10 000, that is 0.01 percentage points. If the medicine prevents a serious illness in 1 of each 100 people who take it, the benefit is 100 times as large as the harm.
:::

The ratio of the two risks, here 2, is the relative risk; it says how strong a link is. The difference of the risks, here 0.0001, is what matters for the decision to take the medicine. A report that gives only the relative risk of a rare event makes a small change look large.

## Changes one after another

A price rises by 50% and then falls by 50%. Is it back where it started? No. The next statement shows why.

::: proposition prop:mis-successive (Successive changes multiply)
Let a quantity $x > 0$ change first by $a \cdot 100\%$ and then by $b \cdot 100\%$, with $a > -1$ and $b > -1$. Its final value is $x(1 + a)(1 + b)$. The total change is $\bigl((1 + a)(1 + b) - 1\bigr) \cdot 100\% = (a + b + ab) \cdot 100\%$, not $(a + b) \cdot 100\%$.
:::

::: proof
A change by $a \cdot 100\%$ turns $x$ into $x + a x = x(1 + a)$. The second change acts on this new value, so it turns $x(1 + a)$ into $x(1 + a)(1 + b)$. Expanding gives $(1 + a)(1 + b) - 1 = a + b + ab$.
:::

The second percent is a percent of a new base. That is why the changes multiply. The term $ab$ is the change of the change. It is small when $a$ and $b$ are small, so for small percents the sum $a + b$ is a good approximation. For large percents it is not.

::: corollary cor:mis-up-down (A rise and an equal fall)
A rise by $p \cdot 100\%$ followed by a fall by $p \cdot 100\%$, with $0 < p < 1$, leaves $1 - p^2$ of the starting value. So the quantity ends lower than it started.
:::

::: proof
Use @prop:mis-successive with $a = p$ and $b = -p$: $(1 + p)(1 - p) = 1 - p^2 < 1$.
:::

A price of 200 euros that rises by 50% becomes 300 euros. A fall by 50% then takes away half of 300, and leaves 150 euros. That is $1 - 0.5^2 = 0.75$ of the start. A rise by 20% and a fall by 20% leave $1 - 0.04 = 0.96$ of the start. To undo a rise by 25%, the price must fall by 20%, because $1.25 \cdot 0.8 = 1$.

::: proposition prop:mis-undo (The change that undoes a change)
If a quantity rises by $a \cdot 100\%$, with $a > 0$, then the fall that brings it back is a fall by $\frac{a}{1 + a} \cdot 100\%$, which is smaller than $a \cdot 100\%$.
:::

::: proof
We need $b$ with $(1 + a)(1 + b) = 1$, so $1 + b = \frac{1}{1 + a}$ and $b = \frac{1}{1 + a} - 1 = -\frac{a}{1 + a}$. Since $1 + a > 1$, the fraction $\frac{a}{1 + a}$ is smaller than $a$.
:::

::: pitfall pit:mis-mean-change (The mean of percent changes)
A fund grows by 10% in one year and falls by 10% in the next. A report says that its mean change over two years is 0%. But by @cor:mis-up-down the fund is worth $0.99$ of its start: it lost 1%. The mean of percent changes does not give the total change. Multiply the factors $1 + a$ instead.
:::

## Percents with a hidden base

A percent has a meaning only with its base. A statement such as "60% of the accidents happen within 10 km of home" sounds like a warning about the roads near home. But most driving takes place near home, so most accidents also happen there. To compare the danger, we need the rate per kilometre driven, not the share of the accidents. In the same way, "half of the winners of a prize went to school A" says little until we know what share of all the candidates went to school A.

The same question explains the Berkeley data of Section 2: the 30.4% of the women is a percent of a base that mixes six departments with different rates.

::: check chk:mis-percent
1. The share of pupils who walk to school falls from 30% to 24%. Give the change in percentage points and in percent.
2. A shirt costs 40 euros. It is raised by 25% and then reduced by 25%. Find the final price.
3. A town's population falls by 20% in ten years. By what percent must it then grow to reach the old size?
:::
