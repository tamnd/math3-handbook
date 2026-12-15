---
title: Two rules on one grid
---

Kim's town has two taxi firms. Firm A costs 5 pounds to start and 1 pound for each kilometre: $k + 5$. Firm B costs 1 pound to start and 3 pounds for each kilometre: $3k + 1$. Which is cheaper? Kim draws both rules on one grid, as in @fig:drw-two.

::: figure fig:drw-two {fig=s8-drw-two width=0.9}
Firm A, $k + 5$, and firm B, $3k + 1$, on one grid. The lines cross at $(2, 7)$: for 2 km both cost 7 pounds. Before the crossing, B is cheaper; after it, A is cheaper.
:::

For a short ride, the line of B is lower, so firm B is cheaper. The line of B is steeper, because it climbs 3 for each kilometre and the line of A climbs 1. So the line of B catches up with the line of A and passes it. They cross at $(2, 7)$: for 2 km, both firms ask 7 pounds. For a ride longer than 2 km, firm A is cheaper.

| km | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| A, $k + 5$ | 5 | 6 | 7 | 8 | 9 |
| B, $3k + 1$ | 1 | 4 | 7 | 10 | 13 |

The table tells the same story: the two rows are equal at 2 km, and they swap places after it.

::: example ex:drw-cheaper (Which is cheaper?)
For 6 km, firm A costs $6 + 5 = 11$ pounds and firm B costs $18 + 1 = 19$ pounds. A is cheaper by 8 pounds. On the graph, the gap between the two lines at 6 km is 8.
:::

::: pitfall pit:drw-steeper (Steeper is not always dearer)
Ben says: "The line of B is steeper, so firm B always costs more." For 1 km, B costs 4 pounds and A costs 6. A steeper line climbs faster, but it can start lower. Compare the heights of the lines at the input you want.
:::

::: check chk:drw-two-rules
1. For which rides of a whole number of kilometres is B cheaper?
2. Draw the rules $2n$ and $n + 4$ on one grid. Where do the lines cross?
3. A third firm, C, costs 4 pounds for each kilometre and nothing to start. Is C ever cheaper than A?
:::
