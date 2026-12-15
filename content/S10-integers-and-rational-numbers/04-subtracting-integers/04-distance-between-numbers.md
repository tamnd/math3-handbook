---
title: Distance between numbers
---

On a day in winter, the lowest temperature in a town is $-3$ °C, and the highest is 5 °C. The weather report gives the range of the day: the number of degrees between the lowest and the highest temperature. The range is 8 degrees. It does not matter which temperature came first. A range is a distance, and a distance is never negative.

## The distance between two numbers

In Chapter 2, the [[absolute-value-as-distance|absolute value]] $\lvert a \rvert$ is the distance from 0 to $a$. Now we measure the distance between any two numbers.

::: definition def:isb-distance (Distance between two numbers) {lean="none: the school name for |a - b|; Mathlib has dist and abs_sub_comm"}
The **distance between two numbers** $a$ and $b$ is the number of units from $a$ to $b$ on the number line, for whole units and for parts of units. It is never negative, and it is 0 only when $a = b$.
:::

@fig:isb-distance shows two examples. The distance between $-3$ and 5 is 8. The distance between $-7$ and $-2$ is 5.

::: figure fig:isb-distance {fig=s10-isb-distance width=1}
(a) The distance between $-3$ and 5 is 8 units. (b) The distance between $-7$ and $-2$ is 5 units.
:::

## Distance from a difference

The difference $5 - (-3)$ is the move from $-3$ to 5, which is $+8$. The difference $-3 - 5$ is the move from 5 to $-3$, which is $-8$. @fig:isb-both-ways shows the two moves. They have the same size, 8, and opposite directions.

::: figure fig:isb-both-ways {fig=s10-isb-both-ways width=1}
The move from $-3$ to 5 is $+8$, so $5 - (-3) = 8$. The move from 5 to $-3$ is $-8$, so $-3 - 5 = -8$. The two differences are opposites, and the distance is 8.
:::

::: proposition prop:isb-opposite-differences (Two orders, two opposites)
For any two numbers $a$ and $b$, the differences $a - b$ and $b - a$ are opposites:
$$b - a = -(a - b).$$
:::

::: proof
Turn both differences into sums: $a - b = a + (-b)$ and $b - a = b + (-a)$. Add them. By the commutative and associative laws, the sum is $(a + (-a)) + (b + (-b))$. Each bracket is 0, so the sum is 0. Two numbers with the sum 0 are opposites, by the last exercises of Chapter 3. So $b - a$ is the opposite of $a - b$.
:::

::: proposition prop:isb-distance-abs (Distance is the absolute value of the difference)
For any two numbers $a$ and $b$, the distance between them is
$$\lvert a - b \rvert = \lvert b - a \rvert.$$
:::

::: proof
By @prop:isb-move, the difference $a - b$ is the move from $b$ to $a$. The size of this move is the number of units from $b$ to $a$, which is the distance. The size of a number is its absolute value, so the distance is $\lvert a - b \rvert$. By @prop:isb-opposite-differences, $b - a$ is the opposite of $a - b$, and opposites have the same absolute value. So the distance is also $\lvert b - a \rvert$.
:::

When $b = 0$, the rule gives $\lvert a - 0 \rvert = \lvert a \rvert$. This is the distance from 0 to $a$, as in Chapter 2.

::: example ex:isb-distance (Distances)
1. Between $-3$ and 5: $\lvert 5 - (-3) \rvert = \lvert 8 \rvert = 8$.
2. Between $-7$ and $-2$: $\lvert -7 - (-2) \rvert = \lvert -5 \rvert = 5$.
3. Between $-4.5$ and 2: $\lvert 2 - (-4.5) \rvert = \lvert 6.5 \rvert = 6.5$.
4. A gull flies at 12 m above sea level, and a fish swims at 9 m below sea level, at $-9$ m. The distance between them is $\lvert 12 - (-9) \rvert = 21$ m. @fig:isb-heights shows it.
:::

::: figure fig:isb-heights {fig=s10-isb-heights width=0.5}
A gull at 12 m and a fish at $-9$ m. The distance between them is $\lvert 12 - (-9) \rvert = 21$ m.
:::

::: example ex:isb-distance-non (A non-example)
Leo finds the distance between $-7$ and $-2$ as $-7 - (-2) = -5$. But a distance is never negative. Leo found the move from $-2$ to $-7$, which goes 5 units left. The distance is its absolute value, $\lvert -5 \rvert = 5$. Mai makes another error: she adds the sizes, $7 + 2 = 9$. But $-7$ and $-2$ are on the same side of 0, so the distances from 0 overlap.
:::

## The range of a list

::: example ex:isb-range (The range of a week)
The lowest temperatures of a week in a mountain town are $-6$, $-2$, $1$, $-9$, $-4$, $0$ and $3$ °C. Find the range of the week.

Step 1. Find the highest value. On the number line, 3 is furthest to the right.

Step 2. Find the lowest value. On the number line, $-9$ is furthest to the left.

Step 3. Subtract the lowest value from the highest: $3 - (-9) = 3 + 9 = 12$.

Step 4. The range is the distance between the two values, so it is 12 degrees. It is positive, because the highest value comes first in the difference.
:::

::: pitfall pit:isb-same-side (Same side or different sides)
When two numbers are on different sides of 0, their distance is the sum of their sizes: between $-3$ and 5 it is $3 + 5 = 8$. When two numbers are on the same side of 0, their distance is the larger size minus the smaller size: between $-7$ and $-2$ it is $7 - 2 = 5$. The rule $\lvert a - b \rvert$ works in both cases, so use it if you are not sure.
:::

::: check chk:isb-distance-between-numbers
1. Find the distance between $-6$ and 4, between $-6$ and $-1$, and between 2.5 and $-1.5$.
2. A lift goes from floor $-3$ up to floor 8. How many floors up does it go?
3. Find the two numbers at a distance 4 from $-1$.
4. You know that $a - b = -7$. Find $b - a$ and the distance between $a$ and $b$.
:::
