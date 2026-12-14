---
title: Formulas around us
---

A rectangle has length $l$ and width $w$. To go once round it, you go along two lengths and two widths. So its perimeter is $P = 2l + 2w$. To cover it with unit squares, you need $l$ rows of $w$ squares. So its area is $A = lw$. @fig:for-rectangle shows a rectangle with $l = 5$ cm and $w = 3$ cm.

::: figure fig:for-rectangle {fig=s11-for-rectangle width=0.6}
A rectangle with $l = 5$ and $w = 3$. Go round it to get $P = 2 \cdot 5 + 2 \cdot 3 = 16$. Count the squares to get $A = 5 \cdot 3 = 15$.
:::

The two rules hold for every rectangle. Each letter stands for a quantity: a number with a unit. When we know $l$ and $w$, the rules give $P$ and $A$.

::: definition def:for-formula (Formula) {lean="none: a word of school language for an equation that a user reads as a rule"}
A **formula** is an equation that gives one quantity in terms of other quantities. Each letter of a formula stands for a quantity, a number in a unit that we name.
:::

So $P = 2l + 2w$ and $A = lw$ are formulas. With $l = 5$ cm and $w = 3$ cm they give $P = 16$ cm and $A = 15$ square centimetres. The units come from the units of the letters.

## Formulas from everyday life

A taxi company asks 3 euros to start the trip and 2 euros for each kilometre. For a trip of $k$ km the cost in euros is

$$
C = 3 + 2k
$$

@fig:for-taxi shows the cost of a trip of 6 km as a bar.

::: figure fig:for-taxi {fig=s11-for-taxi width=0.8}
The cost of a taxi trip of $6$ km. The grey part is the start, $3$ euros. Each coloured part is one kilometre, $2$ euros. The whole bar is $3 + 2 \cdot 6 = 15$ euros.
:::

A car goes at a constant speed of $v = 60$ km per hour. In $t$ hours it goes $d = vt$ kilometres. @fig:for-distance shows the distance after each hour: each hour adds $60$ km.

::: figure fig:for-distance {fig=s11-for-distance width=0.9}
The distance $d = 60t$ on a road, for $t = 0, 1, 2, 3, 4$ hours. Each hour adds the same $60$ km.
:::

::: example ex:for-use-formula (Use a formula in named steps)
The temperature is $C = 25$ degrees Celsius. Find it in degrees Fahrenheit with the formula $F = 1.8C + 32$.

$$
\begin{aligned} F&=1.8 \cdot (25)+32&& \text{substitute with brackets}\\ &=45+32&& \text{multiply first}\\ &=77&& \text{then add} \end{aligned}
$$

So $25$ degrees Celsius is $77$ degrees Fahrenheit. Cover the right side and redo the steps for $C = 10$. You get $50$.
:::

::: example ex:for-distance (Distance with units)
A cyclist rides at $v = 18$ km per hour for $t = 2.5$ hours. Then $d = vt = 18 \cdot 2.5 = 45$, and the unit is km per hour times hours, which is km. The cyclist rides $45$ km.
:::

Not every row with letters is a formula. The expression $3n + 1$ is not a formula, because it has no sign "$=$" and gives no quantity a name. The equation $2 + 3 = 5$ is not a formula, because it has no letter. The equation $x + 3 = 10$ is not a formula either. It does not give one quantity in terms of others. It asks for one number, $x = 7$.

::: pitfall pit:for-units (Use the units of the formula)
The formula $d = vt$ with $v$ in km per hour needs $t$ in hours. A trip of $30$ minutes at $60$ km per hour is $d = 60 \cdot 0.5 = 30$ km, because $30$ minutes is $0.5$ hours. If you write $t = 30$, you get $1800$ km, which is far too much. Change the units before you substitute.
:::

::: check chk:for-formulas
1. Find $P$ and $A$ for a rectangle with $l = 7$ m and $w = 4$ m. Give the units.
2. With $C = 3 + 2k$, what does a trip of $10$ km cost?
3. Find $F$ for $C = 0$ and for $C = 100$. Compare with @fig:for-opening.
4. A walker goes at $5$ km per hour for $90$ minutes. How far does the walker go?
:::
