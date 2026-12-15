---
title: Average speed
---

Leo's family drives 120 km to a lake. On the way there the road is open, and they drive at a steady 60 km/h. On the way back the traffic is heavy, and they drive at a steady 40 km/h. What is their speed for the whole trip there and back? Most people say 50 km/h, the number halfway between 60 and 40. This section shows that the answer is 48 km/h, and why.

## Total distance over total time

The trip has no steady speed, so "the distance in one hour" has no single answer, as for the bus of @fig:spd-not-steady. But we can ask a different question. What steady speed would take the family the same total distance in the same total time?

::: definition def:spd-average-speed (Average speed) {lean="none: school language for total distance over total time; the hidden layer states the facts about the numbers"}
The **average speed** of a trip is its total distance divided by its total time:

$$\text{average speed} = \text{total distance} \div \text{total time}.$$

It is the steady speed that goes the same total distance in the same total time.
:::

The total time includes every stop and every slow part. For a trip at a steady speed, the average speed is the steady speed, because the distance divided by the time is the speed (@prop:spd-three-facts).

::: example ex:spd-averages (Average speeds)
- The bus of @fig:spd-not-steady goes 2.4 km in 5 minutes. Its average speed is $2.4 \div 5 = 0.48$ km/min, which is $0.48 \times 60 = 28.8$ km/h. A car at a steady 28.8 km/h would keep pace with the bus over the 5 minutes, but not minute by minute.
- Mai walks 1.2 km to a shop in 15 minutes, spends 10 minutes in the shop, and walks the 1.2 km back in 15 minutes. The total distance is 2.4 km and the total time is 40 minutes, which is $\tfrac{2}{3}$ h. Her average speed is $2.4 \div \tfrac{2}{3} = 3.6$ km/h. Without the stop it is 4.8 km/h.
:::

## Equal times and equal distances

Now back to the lake. @fig:spd-there-back (a) shows the trip as a bar of hours, with the distance of each hour in its box. The 120 km there take $120 \div 60 = 2$ hours, and the 120 km back take $120 \div 40 = 3$ hours.

::: figure fig:spd-there-back {fig=s9-spd-there-back width=1}
Trips at 60 km/h and 40 km/h as bars of hours. Each box is one hour, with its kilometres in it. (a) Equal distances, 120 km each way: 240 km in 5 hours, an average of 48 km/h. (b) Equal times, 1 hour at each speed: 100 km in 2 hours, an average of 50 km/h.
:::

The whole trip is 240 km in 5 hours, so the average speed is $240 \div 5 = 48$ km/h, not 50 km/h. The boxes show why. The family spends 3 hours at 40 km/h and only 2 hours at 60 km/h, so the average is pulled toward the slow speed.

In @fig:spd-there-back (b) the times are equal: 1 hour at 60 km/h and 1 hour at 40 km/h. Then the average is $100 \div 2 = 50$ km/h, halfway between the two speeds. The next two propositions say when the mean of the two speeds, their sum divided by 2, is the average speed.

::: proposition prop:spd-equal-times (Equal times)
A trip has two parts. The first part is at a steady speed $u$ and the second part is at a steady speed $v$, and the two parts take equal times. Then the average speed of the trip is the mean of the two speeds, $(u + v) \div 2$.
:::

::: proof
Let each part take the time $t$. The first part goes $u \times t$ and the second part goes $v \times t$ (@prop:spd-three-facts). Together the two parts go $u \times t + v \times t = (u + v) \times t$. The total time is $2 \times t$. So the average speed is $(u + v) \times t \div (2 \times t)$. The time $t$ is in both the distance and the time, so it cancels, and the average speed is $(u + v) \div 2$.
:::

::: proposition prop:spd-equal-distances (Equal distances)
A trip has two parts of equal distance. The first part is at a steady speed $u$ and the second part at a steady speed $v$, and $v$ is less than $u$. Then the average speed of the trip is less than the mean of the two speeds.
:::

::: proof
The two parts have the same distance, and the second part is slower, so it takes more time (@prop:spd-faster). Split the slow part into two pieces. The first piece takes the same time as the fast part. The second piece is the extra time.

The fast part and the first piece of the slow part have equal times. So by @prop:spd-equal-times their average speed is the mean $m = (u + v) \div 2$. If the trip went on at $m$ for the extra time too, its average would stay $m$. But in the extra time it goes at $v$, which is less than $m$, so in the extra time it goes a shorter distance than it would at $m$. So the whole trip goes a shorter distance than a trip at a steady $m$ in the same total time. The total distance divided by the total time is less than $m$.
:::

So the mean of two speeds is the average speed when the times are equal, and it is too large when the distances are equal, as on a trip there and back.

::: example ex:spd-there-back (There and back)
Mai cycles 12 km up a hill at 8 km/h and comes back down the same road at 24 km/h. Find her average speed.

Step 1. Find the time of each part. Up the hill: $12 \div 8 = 1.5$ h. Down the hill: $12 \div 24 = 0.5$ h.

Step 2. Find the total distance and the total time. The distance is $12 + 12 = 24$ km. The time is $1.5 + 0.5 = 2$ h.

Step 3. Divide. The average speed is $24 \div 2 = 12$ km/h.

Step 4. Compare with the mean, as a check. The mean of 8 and 24 is 16. The average, 12 km/h, is less, as @prop:spd-equal-distances says. Mai spends 1.5 h at the slow speed and only 0.5 h at the fast speed.
:::

::: pitfall pit:spd-mean-of-speeds (Taking the mean of the speeds)
Leo's mother drives 60 km at 30 km/h and then 60 km at 90 km/h. Leo says that her average speed is $(30 + 90) \div 2 = 60$ km/h. But the first part takes 2 hours and the second only $\tfrac{2}{3}$ h. The trip is 120 km in $2\tfrac{2}{3}$ h, and $120 \div 2\tfrac{2}{3} = 45$ km/h. Do not take the mean of the speeds unless the times are equal. Find the total distance and the total time, stops included, and divide.
:::

::: check chk:spd-average
1. A car goes 150 km in 2 hours, stops for 30 minutes, and then goes 50 km in 30 minutes. Find its average speed for the whole trip.
2. A boat goes for 1 hour at 10 km/h and then for 1 hour at 20 km/h. Find its average speed.
3. A boat goes 20 km at 10 km/h and then 20 km at 20 km/h. Find its average speed.
4. Why are the answers to questions 2 and 3 different?
:::
