---
title: Tables that agree
---

Machine A computes $2(x + 3)$ and machine B computes $2x + 6$. A first test is to try more inputs. @fig:sam-machine-table puts the three machines of the opening into one [[table-of-values|table of values]].

::: figure fig:sam-machine-table {fig=s11-sam-machine-table width=0.75}
The values of $2(x + 3)$, $2x + 6$ and $2x + 3$ for seven inputs. The two shaded rows agree in every column. The last row differs from them in every column.
:::

The rows of A and B agree for all seven inputs. That is good evidence, but it is not a proof, because there are more numbers than any table can hold. The reason comes from the [[distributive-law|distributive law]]. Machine A makes two copies of $x + 3$. @fig:sam-tiles shows the two copies with algebra tiles and then sorts the same tiles.

::: figure fig:sam-tiles {fig=s11-sam-tiles width=0.75}
(a) Two copies of $x + 3$. (b) The same tiles sorted: 2 long tiles and 6 unit tiles. No tile is added or taken away, so the totals are equal for every length $x$.
:::

The picture does not use the length of the long tile. So $2(x + 3)$ and $2x + 6$ have the same value for every number $x$. We give this a name.

::: definition def:sam-equivalent (Equivalent expressions)
Two expressions are **equivalent** if they have the same value for every number that you substitute for the letter. If the expressions have more than one letter, they must have the same value for every choice of numbers for the letters.
:::

::: lean def:sam-equivalent
:::

We write $2(x + 3) = 2x + 6$ and mean that the two sides are equivalent. A sentence with "$=$" between two equivalent expressions is true for every number. Chapter 5 uses "$=$" in another way, for an equation that is true for some numbers only. The words around the sentence tell you which one we mean.

::: example ex:sam-equivalent-pairs (Equivalent expressions)
Each pair is equivalent. The reason is a law of numbers or the meaning of a short form.

- $x + x$ and $2x$: two copies of $x$ are $2$ times $x$.
- $3(a + b)$ and $3a + 3b$: the distributive law, for every $a$ and every $b$.
- $x \cdot x$ and $x^2$: the short form $x^2$ means $x \cdot x$.
- $x + 1$ and $1 + x$: the order of the terms of a sum does not change the sum.
:::

::: example ex:sam-not-equivalent (Not equivalent)
The expressions $2(x + 3)$ and $2x + 3$ are not equivalent. For $x = 0$ the first one is $6$ and the second one is $3$. In @fig:sam-machine-table they differ in every column. Machine C forgets to double the 3.
:::

A table can tell you that two expressions are not equivalent: one column where the values differ is enough. A table cannot tell you that two expressions are equivalent. The next pitfall shows why.

::: pitfall pit:sam-table-not-proof (A table that agrees is not a proof)
Compare $x$ and $x + x(x - 1)(x - 2)(x - 3)$. For $x = 0, 1, 2, 3$ one of the brackets is zero, so the product is zero and the two values agree. For $x = 4$ the first expression is $4$ and the second one is $4 + 4 \cdot 3 \cdot 2 \cdot 1 = 28$. Four agreeing columns proved nothing. A table that agrees is a reason to look for a proof, not a proof.
:::

::: check chk:sam-agree
1. Make a table of $3(x - 2)$ and $3x - 6$ for $x = 0, 1, 2, 3$. Do the rows agree?
2. Are $x + x + x$ and $x^3$ equivalent? Give a reason.
3. Two expressions agree for $x = 1, 2, \ldots, 10$. Can you say that they are equivalent?
:::
