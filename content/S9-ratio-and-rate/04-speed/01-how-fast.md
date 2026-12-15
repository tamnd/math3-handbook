---
title: How fast?
---

Two runners train on a track. Mai runs 800 m in 4 minutes. Leo runs 1500 m in 6 minutes. Who runs faster? This question is harder than the one of @fig:spd-opening. Leo goes farther, but he also takes more time. The distances do not compare, because the times are different, and the times do not compare, because the distances are different.

The way out is to compare the two runners in the same time. Take one minute. If Mai runs at an even pace, she runs $800 \div 4 = 200$ m in each minute. Leo runs $1500 \div 6 = 250$ m in each minute. Now the times are the same, one minute, and Leo goes farther in it. So Leo is faster.

## Speed as a unit rate

The pace of Mai and Leo is even: each minute is like every other minute. @fig:spd-steady shows a car that goes 60 km in each hour, as a double number line. Each pair of numbers, one above the other, belongs to one moment of the trip.

::: figure fig:spd-steady {fig=s9-spd-steady width=1}
A car at a steady speed of 60 km/h. After 1, 2 and 3 hours it has gone 60, 120 and 180 km. Every pair is in the ratio $1 : 60$. The pair of one hour is marked.
:::

The times and the distances in @fig:spd-steady are in the ratio $1 : 60$. Each hour is a group of 1 hour and 60 km that repeats, as in Chapter 1. This is what we mean by a steady speed.

::: definition def:spd-speed (Speed) {lean="none: school language for motion at a constant rate; the hidden layer states the facts about the numbers"}
Something moves at a **steady speed** when the time and the distance stay in one ratio for every part of the trip: in equal times it goes equal distances. Its **speed** is then the distance that it goes in one unit of time.
:::

So a speed is a [[unit-rate]], as in Chapter 3: a [[rate]] of distance to time, for one unit of time. We write a speed with the unit of distance, a slash and the unit of time. The car goes 60 km in each hour, so its speed is 60 km/h, read "60 kilometres per hour". The word "per" means "in each" or "for each". Mai runs 200 m in each minute, so her speed is 200 m/min, read "200 metres per minute".

::: example ex:spd-speeds (Steady speeds)
- In @fig:spd-opening Mai walks 0.24 km in each 3 minutes. In 15 minutes she makes 5 such steps and goes 1.2 km. In one minute she goes $1.2 \div 15 = 0.08$ km, which is 80 m. Her speed is 80 m/min.
- Leo cycles 3 km in 12 minutes. In one minute he goes $3 \div 12 = 0.25$ km, which is 250 m. His speed is 250 m/min.
- Sound goes through air at about 340 m in each second. Its speed is about 340 m/s, read "metres per second".
:::

Most real trips are not steady. A bus slows down at corners and stops for people. @fig:spd-not-steady shows a car and a bus in the same five minutes.

::: figure fig:spd-not-steady {fig=s9-spd-not-steady width=1}
Where a car and a bus are after each minute, to one scale. The car's gaps are equal: it goes 1 km in each minute. The bus's gaps are not equal, and in the second minute it does not move.
:::

::: example ex:spd-bus (A trip that is not steady)
In the five minutes of @fig:spd-not-steady the bus goes 0.5, 0, 0.8, 0.3 and 0.8 km. Equal times give different distances, so the bus does not move at a steady speed. "The distance in one minute" has no single answer for the bus. In @sec:average-speed you see what speed to give for a trip like this.
:::

## Faster means farther and sooner

We say that Leo is faster than Mai when his speed is greater: in each unit of time he goes farther. The next proposition shows that this fits the two ways that people compare in daily life.

::: proposition prop:spd-faster (Faster means farther and sooner)
Mai and Leo move at steady speeds, and Leo's speed is greater than Mai's. Then in any time Leo goes farther than Mai. And for any distance Leo needs less time than Mai.
:::

::: proof
Take the minute as the unit of time. In a whole number of minutes, such as 7, each of them goes 7 groups of their distance for one minute (@prop:rat-groups). Seven groups of a larger number are more than seven groups of a smaller number, so Leo goes farther. For a part of a minute the reason is the same. At a steady speed, a third of a minute gives a third of the distance of one minute, and a third of the larger distance is larger. So in any time Leo goes farther.

Now let both of them go the same distance, such as from the gate to the school. Look at the moment when Mai gets to the school. By then Leo has gone farther than Mai, so he has passed the school already. So Leo got there first: he needs less time.
:::

## Finding a speed

To find a speed, find the distance in one unit of time. Use the same unit of time for both movers, and the same unit of distance, or the numbers do not compare.

::: example ex:spd-compare (Who is faster?)
A train goes 270 km in 3 hours at a steady speed. A coach goes 340 km in 4 hours at a steady speed. Which one is faster?

Step 1. Write the distance and the time of each one. The train goes 270 km in 3 h. The coach goes 340 km in 4 h.

Step 2. Divide the distance by the number of units of time. The train goes $270 \div 3 = 90$ km in each hour. The coach goes $340 \div 4 = 85$ km in each hour.

Step 3. Compare the speeds, with units. The train goes at 90 km/h and the coach at 85 km/h, so the train is faster. Check: in 3 hours the coach goes $3 \times 85 = 255$ km, which is less than the 270 km of the train.
:::

::: pitfall pit:spd-farther (A longer distance is not a higher speed)
Mai's father drives 20 km to work. Leo cycles 3 km to school. "So the car is faster," says Leo. The distances do not prove it: if the drive took 2 hours in heavy traffic, the car went at 10 km/h. In the same way, a shorter time by itself does not prove a higher speed. A speed needs both numbers, the distance and the time.
:::

::: check chk:spd-how-fast
1. A cyclist goes 45 km in 3 hours at a steady speed. Find the speed in km/h.
2. A tortoise walks 12 m in 4 minutes at an even pace. Find its speed in m/min.
3. Runner A runs 400 m in 2 minutes. Runner B runs 1000 m in 4 minutes. Both run at an even pace. Who is faster?
4. A lift goes up 3 floors, stops for 30 seconds, then goes up 5 floors. Does it move at a steady speed? Say why.
:::
