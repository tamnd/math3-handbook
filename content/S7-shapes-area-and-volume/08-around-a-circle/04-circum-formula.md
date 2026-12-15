---
title: The circumference rule
---

You know that $C \div d = \pi$ for every circle. In this section you turn this around into a rule that gives the circumference, with no string and no rolling.

## From the diameter or the radius

If $C \div d = \pi$, then $C$ is $\pi$ diameters. The diameter is two radii, so $C$ is also $2 \times \pi$ radii.

::: proposition prop:circum-formula (The circumference of a circle)
For a circle with diameter $d$ and radius $r$, the circumference is
$$C = \pi \times d = 2 \times \pi \times r.$$
:::

::: proof (Why it works)
The number $\pi$ is the circumference divided by the diameter. A division undoes a multiplication, so the circumference is $\pi$ times the diameter: $C = \pi \times d$. By @prop:circum-diameter, $d = 2 \times r$, so $C = \pi \times 2 \times r = 2 \times \pi \times r$.
:::

To use the rule, put in 3.14 for $\pi$ and multiply as you did in S6.

::: example ex:circum-r10 (A circle with a radius of 10 cm)
The radius is 10 cm, so the diameter is 20 cm. The circumference is about $3.14 \times 20 = 62.8$ cm. With the other form of the rule: $2 \times 3.14 \times 10 = 62.8$ cm. Both ways give the same answer.
:::

::: example ex:circum-plate (A plate)
A plate is 24 cm across. Its circumference is about $3.14 \times 24 = 75.36$ cm. Lan measured 75.5 cm with a string, which is close.
:::

::: example ex:circum-22-7 (With 22/7)
A round table has a diameter of 140 cm. With $\pi \approx \frac{22}{7}$, its circumference is about $\frac{22}{7} \times 140 = 22 \times 20 = 440$ cm, or 4.4 m. With 3.14 you get $3.14 \times 140 = 439.6$ cm. The two answers are close.
:::

::: pitfall pit:circum-radius-for-d (Radius in place of diameter)
A circle has a radius of 5 cm. Ben writes $C = 3.14 \times 5 = 15.7$ cm. This is wrong: 3.14 times the radius is only half the circumference. The rule $C = \pi \times d$ needs the diameter, 10 cm, and the answer is 31.4 cm. If you start from the radius, use $2 \times \pi \times r$.
:::

## From the circumference back to the diameter

You can put a tape around a tree trunk, but not a ruler through it. To find a diameter from a circumference, divide. If $C = \pi \times d$, then $d = C \div \pi$.

::: example ex:circum-tree (How thick is the tree?)
A tape around a tree trunk measures 157 cm. The diameter of the trunk is about $157 \div 3.14 = 50$ cm. Its radius is about 25 cm.
:::

## Wheels and turns

When a wheel turns once without slipping, every point of its tyre touches the ground once. So the wheel goes forward one circumference. In two turns it goes two circumferences, and so on. Look at @fig:circum-wheel-turns.

::: figure fig:circum-wheel-turns {fig=s7-circum-wheel-turns width=0.85}
A wheel 50 cm across goes 157 cm in each turn: 157 cm, 314 cm and 471 cm after 1, 2 and 3 turns.
:::

::: proposition prop:circum-turns (Distance and turns)
A wheel that rolls without slipping goes one circumference in each turn:
$$\text{distance} = \text{number of turns} \times C.$$
:::

::: example ex:circum-bike-100 (100 turns of Ben's wheel)
Ben's wheel is 50 cm across, so its circumference is about $3.14 \times 50 = 157$ cm. In 100 turns it goes $100 \times 157 = 15\,700$ cm, which is 157 m. How many turns does the wheel make in 1 km? One kilometre is 100 000 cm, and $100\,000 \div 157$ is about 636.9. So the wheel makes about 637 turns.
:::

A trundle wheel uses this idea to measure long distances. Look at @fig:circum-trundle. Its wheel is 31.8 cm across, so its circumference is about $3.14 \times 31.8 = 99.852$ cm. That is less than 2 mm short of 1 m. The wheel clicks once in each turn, so each click is 1 m. To measure the length of a playground, push the wheel along it and count the clicks.

::: figure fig:circum-trundle {fig=s7-circum-trundle width=0.8}
A trundle wheel 31.8 cm across. It clicks after 1 m and after 2 m. Here it has gone two and a half turns, and its mark is at the top.
:::

::: check chk:circum-formula
1. Find the circumference of a circle with a diameter of 6 cm, and of a circle with a radius of 6 cm. Use 3.14.
2. Use $\frac{22}{7}$ to find the circumference of a circle with a diameter of 21 cm.
3. A round pond has a circumference of 31.4 m. How far is it across?
4. A wheel has a circumference of 2 m. How many turns does it make in 1 km?
:::
