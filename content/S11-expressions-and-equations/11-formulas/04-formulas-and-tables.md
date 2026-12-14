---
title: Formulas and tables
---

Some people turn Celsius into Fahrenheit in their heads with a rough rule: double, then add $30$. How good is the rule? @fig:for-temp-table makes a [[table-of-values]] of the true formula $1.8C + 32$ and of the rough rule $2C + 30$.

::: figure fig:for-temp-table {fig=s11-for-temp-table width=0.9}
The values of $1.8C + 32$ and of $2C + 30$ for eight temperatures $C$. The two rows agree only in the marked column, $C = 10$. Far from $10$ they are far apart.
:::

Near $C = 10$ the rough rule is close: at $C = 20$ it gives $70$ instead of $68$. For a fever of $37$ degrees it gives $104$ instead of $98.6$, and for boiling water $230$ instead of $212$. Each step of $10$ in $C$ adds $18$ to the true row and $20$ to the rough row. So the gap grows by $2$ for each step of $10$ away from $C = 10$.

::: pitfall pit:for-rough-rule (A rule that fits one value can fail at others)
The rough rule and the formula agree at $C = 10$. That does not make the rule right. A formula must give the right value for every number in its range. Test a rule at more than one value, and far from the first one.
:::

## Read a table backward

A table of values of $F = 1.8C + 32$ gives $F$ for each $C$ in the top row. You can also read it backward. Find $F = 86$ in the second row, and read the $C$ above it: $C = 30$. To read backward is to change the subject. The formula $C = \frac{F - 32}{1.8}$ gives the same answer: $\frac{86 - 32}{1.8} = \frac{54}{1.8} = 30$.

::: remark rem:for-same-table (One table, two formulas)
The formulas $F = 1.8C + 32$ and $C = \frac{F - 32}{1.8}$ have the same table. The first one reads it from $C$ to $F$, the second one from $F$ to $C$. This is the meaning of @prop:for-linear-subject: the two equations are true for the same pairs of numbers.
:::

## Read a graph backward

Each column of the table is a pair of numbers $C$ and $F$. Draw each pair as a point, with $C$ to the right and $F$ up. The points lie on a straight line, the graph of the formula in @fig:for-temp-graph.

::: figure fig:for-temp-graph {fig=s11-for-temp-graph width=0.7}
The graph of $F = 1.8C + 32$. To read it backward from $F = 86$, go across to the line, then down to the $C$ axis. You arrive at $C = 30$.
:::

The graph shows all the values between the columns of the table too. To find $C$ for a given $F$, you go across from $F$ to the line, then down. This is the same change of subject, done with a ruler.

::: example ex:for-taxi-backward (How far for 19 euros)
A taxi trip costs $19$ euros with $C = 3 + 2k$. How many kilometres was the trip?

From the graph. In @fig:for-taxi-graph, go across from $19$ to a point, then down. The point is above $k = 8$.

From the formula. Make $k$ the subject: $C - 3 = 2k$, so $k = \frac{C - 3}{2}$. Then $k = \frac{19 - 3}{2} = 8$.

Check: $3 + 2 \cdot 8 = 19$. The trip was $8$ km.
:::

::: figure fig:for-taxi-graph {fig=s11-for-taxi-graph width=0.6}
The cost $C = 3 + 2k$ for trips of $k = 0$ to $10$ km. Read backward from $C = 19$: across to the point, then down to $k = 8$.
:::

A graph gives a rough answer: you read it with the width of a line. The formula gives the exact answer. Use the graph to see the answer and to check the formula, and use the formula to compute.

::: check chk:for-tables
1. Use @fig:for-temp-table. Which $C$ gives $F = 68$?
2. Make a table of $C = 3 + 2k$ for $k = 0$ to $4$. Which $k$ gives $C = 9$?
3. With the rough rule $2C + 30$, what is $C = 0$ in Fahrenheit? How far is it from the true value?
:::
