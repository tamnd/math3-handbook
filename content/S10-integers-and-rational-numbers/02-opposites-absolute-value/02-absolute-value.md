---
title: Absolute value
---

A bird flies 12 m above the sea, and a diver swims 12 m under the surface. Their heights are $12$ m and $-12$ m. But if you ask "how far is each of them from the surface?", the answer is 12 m for both. A taxi driver who goes 5 km east or 5 km west asks for the same fare. Often we need only the distance from 0, and not the side. Which number gives this distance?

## Distance from 0

A distance is never negative. It counts the units between two points, and it does not care about the direction. The distance of a number from 0 has its own name.

::: definition def:opp-absolute-value (Absolute value) {lean="none: school language for the absolute value as a distance on the line; Lean has abs"}
The **absolute value** of a number is its distance from 0 on the number line. We write the absolute value of a number $a$ as $\lvert a \rvert$, with a vertical bar on each side.
:::

@fig:opp-distance shows three absolute values. The number $-5$ is 5 units from 0, so $\lvert -5 \rvert = 5$. The number $5$ is also 5 units from 0, so $\lvert 5 \rvert = 5$. The number $-2.5$ is 2.5 units from 0, so $\lvert -2.5 \rvert = 2.5$.

::: figure fig:opp-distance {fig=s10-opp-distance width=1}
Absolute value as a distance from 0. The numbers $-5$ and $5$ are both 5 units from 0, so $\lvert -5 \rvert = \lvert 5 \rvert = 5$. The number $-2.5$ is 2.5 units from 0, so $\lvert -2.5 \rvert = 2.5$.
:::

::: example ex:opp-abs (Absolute values)
1. $\lvert 7 \rvert = 7$ and $\lvert -7 \rvert = 7$.
2. $\lvert -0.3 \rvert = 0.3$.
3. $\lvert -\tfrac{5}{6} \rvert = \tfrac{5}{6}$.
4. $\lvert 0 \rvert = 0$, because 0 is at the distance 0 from itself.
5. The diver at $-12$ m is $\lvert -12 \rvert = 12$ m from the surface.
:::

::: example ex:opp-abs-non (A non-example)
Is $\lvert -5 \rvert = -5$? No. A distance cannot be negative. The number $-5$ is 5 units from 0, so $\lvert -5 \rvert = 5$. The bars do not copy the number; they ask for its distance from 0.
:::

## Rules of the absolute value

The picture of the number line gives three rules at once.

::: proposition prop:opp-abs-rules (Rules of the absolute value)
1. For each number $a$, $\lvert a \rvert \ge 0$, and $\lvert a \rvert = 0$ only when $a = 0$.
2. A number and its opposite have the same absolute value: $\lvert -a \rvert = \lvert a \rvert$.
3. If $a$ is positive or 0, then $\lvert a \rvert = a$. If $a$ is negative, then $\lvert a \rvert = -a$, the opposite of $a$.
:::

::: proof
1. A distance counts units, so it is 0 or more. The only point at the distance 0 from 0 is 0 itself.
2. The opposite $-a$ is at the same distance from 0 as $a$, by the definition of the opposite. So the two absolute values are the same.
3. A number $a$ that is positive or 0 lies $a$ units to the right of 0, so its distance from 0 is $a$. A negative number $a$ lies to the left of 0. Its opposite $-a$ is positive and has the same distance from 0, by rule 2. So $\lvert a \rvert = \lvert -a \rvert = -a$.
:::

Rule 3 looks strange at first: how can $\lvert a \rvert = -a$ be positive? Remember the pitfall of @sec:opposites. When $a$ is negative, $-a$ is positive. For example, if $a = -6$, then $-a = 6$, and $\lvert -6 \rvert = 6$.

::: example ex:opp-abs-method (Working with bars and dashes)
Find $-\lvert -9 \rvert$.

Step 1. Work inside the bars first. The number $-9$ is 9 units from 0, so $\lvert -9 \rvert = 9$.

Step 2. Apply the dash in front of the bars. It means the opposite. The opposite of $9$ is $-9$.

Step 3. Write the answer. $-\lvert -9 \rvert = -9$. The bars made the number positive, and then the dash made it negative again.
:::

In the same way, $\lvert -(-4) \rvert = \lvert 4 \rvert = 4$, and $-\lvert 4 \rvert = -4$. Do the inside first, as with brackets.

::: pitfall pit:opp-remove-sign (Bars are not an eraser)
"The absolute value removes the minus" is a short way to say rule 3, but it leads to errors. It gives $-\lvert -4 \rvert = 4$, which is wrong: the dash outside the bars is not inside, so the bars do not touch it. Think of the distance: $\lvert -4 \rvert$ is 4, and its opposite is $-4$.
:::

::: check chk:opp-absolute-value
1. Find $\lvert -11 \rvert$, $\lvert 0.75 \rvert$, $\lvert -\tfrac{1}{8} \rvert$ and $\lvert 0 \rvert$.
2. Find $-\lvert -3 \rvert$ and $\lvert -(-3) \rvert$.
3. A lift is at floor $-4$. How many floors is it from floor 0?
4. Is there a number whose absolute value is $-2$? Explain.
:::
