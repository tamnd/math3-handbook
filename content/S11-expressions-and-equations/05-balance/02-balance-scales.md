---
title: Balance scales
---

A balance scale compares two weights. Put a box of unknown weight $x$ on a pan, and put units of one kilogram next to it. On the left pan of @fig:bal-level are two boxes and 3 units, so the left side weighs $2x + 3$. The right pan holds 9 units. If each box weighs 3 kilograms, the left side weighs $2 \cdot 3 + 3 = 9$, and the scale is level.

::: figure fig:bal-level {fig=s11-bal-level width=0.5}
The scale for $2x + 3 = 9$ when each box weighs 3. Both pans weigh 9, so the beam is level.
:::

A level scale is an equation that is true. Each pan is one side of the equation, and the scale is level when the two sides have the same value. So the equation $2x + 3 = 9$ asks a question: for which weight $x$ of a box is the scale level?

## A wrong number tilts the scale

If a box weighs 2 kilograms, the left side weighs $7$ and the right side weighs $9$. The heavier right pan goes down. If a box weighs 4 kilograms, the left side weighs $11$, and the left pan goes down. @fig:bal-tilt shows both scales.

::: figure fig:bal-tilt {fig=s11-bal-tilt width=0.85}
The scale for $2x + 3 = 9$ with a wrong weight. In (a) each box weighs 2, and the right pan is heavier. In (b) each box weighs 4, and the left pan is heavier.
:::

A tilted scale is an equation that is false for that number. A number that is too small and a number that is too large both tilt the scale, but in opposite directions. This tells you in which direction to look for the solution.

## Take the same thing from both pans

You can solve $2x + 3 = 9$ on the scale without a guess. The scale is level. If you take 3 units from the left pan and 3 units from the right pan, both pans lose the same weight. So the scale stays level, as in @fig:bal-take-away.

::: figure fig:bal-take-away {fig=s11-bal-take-away width=0.85}
In (a) the crossed units are taken from both pans: 3 from the left and 3 from the right. The scale (b) that is left is still level, and it shows $2x = 6$.
:::

Now two boxes balance 6 units. Cut each pan in half: one box on the left, and half of the 6 units, 3 units, on the right. Half of a level scale is level. @fig:bal-halve shows the last scale, which reads $x = 3$.

::: figure fig:bal-halve {fig=s11-bal-halve width=0.85}
In (a) two boxes balance 6 units. In (b) each pan is halved: one box balances 3 units, so each box weighs 3.
:::

The scale gives us two moves that keep it level.

- Take the same weight from both pans, or put the same weight on both pans.
- Halve both pans, or cut both pans into the same number of equal parts.

Each move changes the equation into a shorter one. When the unknown is on one pan and only units are on the other, you can read the answer.

::: example ex:bal-opening (The flour bags)
Solve the puzzle of the market seller: $3x + 4 = x + 10$. @fig:bal-steps shows each step on a scale.

Step 1. Take one bag from each pan. Then $2x + 4 = 10$.

Step 2. Take 4 units from each pan. Then $2x = 6$.

Step 3. Halve both pans. Then $x = 3$.

Step 4. Check in the first equation: $3 \cdot 3 + 4 = 13$ and $3 + 10 = 13$.

One bag weighs 3 kilograms.
:::

::: figure fig:bal-steps {fig=s11-bal-steps width=0.95}
The puzzle of the market seller as four level scales. The crossed items of each scale are taken from both pans to give the next scale. From (c) to (d) both pans are halved.
:::

In Step 1 we took a box from both pans. A box is an unknown weight, but it is the same on both pans. So we can take away an unknown, as long as we take it from both sides.

## Where the scale stops

A scale holds only weights that are positive. Look at $x + 5 = 2$. If you take 5 units from both pans, the right pan must lose 5 units, but it holds only 2. The solution is $x = -3$, because $-3 + 5 = 2$. No box can weigh $-3$ kilograms, so the scale cannot show it. The moves still work on the equation: we take 5 from both sides and get $x = 2 - 5 = -3$. The scale is a guide to the moves. The proof that the moves are correct uses numbers, and it comes in @sec:equivalent-equations.

::: pitfall pit:bal-one-pan (Change both sides)
A learner solves $2x + 3 = 9$ and writes $2x = 9$ in the next line. The learner took 3 units from the left pan and nothing from the right pan, so the scale tilts. The new equation has a different solution, $4.5$, which does not solve $2x + 3 = 9$. Each move must act on both sides. Check your answer in the first equation: $2 \cdot 4.5 + 3 = 12 \ne 9$.
:::

::: check chk:bal-scales
1. A scale holds 4 boxes and 2 units on the left pan, and 2 boxes and 8 units on the right pan. Write the equation.
2. Solve the equation of question 1 with moves on both pans. Check your answer.
3. For the equation of question 1, which pan goes down if each box weighs 1?
:::
