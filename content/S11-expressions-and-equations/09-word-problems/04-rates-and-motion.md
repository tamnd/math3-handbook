---
title: Rates and motion
---

A car drives at a steady speed of 60 km/h. It goes 60 km in 1 hour, 120 km in 2 hours, and $60 \cdot 2.5 = 150$ km in 2.5 hours. The distance is the speed times the time:

$$
\text{distance} = \text{speed} \cdot \text{time}, \qquad d = v \cdot t.
$$

The units must fit. A speed in km/h times a time in hours gives a distance in km. This rule gives the equation in many problems about motion.

## Two cyclists meet

Two towns are 60 km apart. At noon cyclist A leaves the first town at 18 km/h, and cyclist B leaves the second town at 12 km/h. They ride toward each other on the same road. When and where do they meet? @fig:wor-cyclists shows the road after 0, 1 and 2 hours.

::: figure fig:wor-cyclists {fig=s11-wor-cyclists width=0.9}
The road as a number line in km, from the first town. A is the circle and B is the square. (a) At the start they are 60 km apart. (b) After 1 hour they are 30 km apart. (c) After 2 hours they are at the same place, 36 km from the first town.
:::

::: example ex:wor-cyclists (When do the cyclists meet?)
Step 1. Let $t$ be the time after noon, in hours.

Step 2. In $t$ hours A rides $18t$ km and B rides $12t$ km. When they meet, the two distances together are the whole road, so $18t + 12t = 60$.

Step 3. Collect: $30t = 60$. Divide by 30: $t = 2$.

Step 4. They meet at 2 pm. A has then ridden $18 \cdot 2 = 36$ km, so they meet 36 km from the first town. Check: B has ridden $12 \cdot 2 = 24$ km, and $36 + 24 = 60$.
:::

In the figure the gap between A and B gets 30 km smaller each hour. That is the sum of the two speeds. The same reason works for any distance and any two speeds.

::: proposition prop:wor-meet (Meeting time)
Two people start at the same time, a distance $d$ apart, and move toward each other at the steady speeds $v$ and $w$, with $v + w > 0$. Then they meet after the time $t = \frac{d}{v + w}$.
:::

::: proof
After the time $t$ the first person has moved $vt$ and the second person has moved $wt$. They meet when these two distances together are the whole distance $d$, that is when $vt + wt = d$. The left side is $(v + w)t$ by the [[distributive-law]]. Divide both sides by $v + w$, which is not zero: $t = \frac{d}{v + w}$. For the cyclists, $t = \frac{60}{18 + 12} = 2$ hours.
:::

::: lean prop:wor-meet
:::

## A graph of the positions

We can also draw the position of each cyclist against the time. Measure the position in km from the first town. After $t$ hours A is at $18t$, and B is at $60 - 12t$, because B starts at 60 and moves 12 km nearer to the first town each hour. @fig:wor-meet-graph shows the two lines.

::: figure fig:wor-meet-graph {fig=s11-wor-meet-graph width=0.7}
The positions of the two cyclists in km against the time in hours. The two lines cross at $t = 2$ and 36 km, where the cyclists meet.
:::

The cyclists meet when they are at the same place, that is when $18t = 60 - 12t$. This is a second model of the same story. Add $12t$ to both sides: $30t = 60$, so $t = 2$, as before. The point where the lines cross gives the same answer, as in Chapter 7.

The equation $18t = 12t$ is not a model of the meeting. It says that A and B have ridden the same distance. Its only solution is $t = 0$, the start, when neither of them has moved.

::: pitfall pit:wor-units (Use one unit of time)
Sam cycles for 20 minutes at 12 km/h. The product $12 \cdot 20 = 240$ is wrong, because the speed is in km per hour and the time is in minutes. Change the time to hours first: 20 minutes is $\frac{20}{60} = \frac{1}{3}$ of an hour. So Sam rides $12 \cdot \frac{1}{3} = 4$ km. Before you write a model, change all the times to one unit and all the lengths to one unit.
:::

::: check chk:wor-rates
1. A train goes at 90 km/h for 40 minutes. How far does it go?
2. Two walkers are 15 km apart. They walk toward each other at 4 km/h and 6 km/h. After how long do they meet?
3. A runner runs 10 km in 50 minutes. What is the speed in km/h?
:::
