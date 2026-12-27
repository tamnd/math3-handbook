---
title: Distance, speed and time
---

A train goes at a steady 90 km/h. How far does it go in 3 hours? How long does it need for 450 km? Each question gives two of the three quantities, distance, speed and time, and asks for the third. In this section you find all three from groups that repeat.

## Three facts

Think of a trip at a steady speed as a bar of equal boxes, one box for each hour. Each box holds the distance of one hour, which is the speed. @fig:spd-three-facts (a) shows a trip of 3 hours at 60 km/h: three boxes of 60 km.

::: figure fig:spd-three-facts {fig=s9-spd-three-facts width=1}
(a) A trip of 3 hours at 60 km/h as three equal boxes, one for each hour. The whole bar is $3 \times 60 = 180$ km. (b) A memory aid for the three facts. Cover the quantity that you want, and the other two show how to find it.
:::

The bar shows three facts at once. The whole bar is the distance. Each box is the speed. The number of boxes is the time.

::: proposition prop:spd-three-facts (Distance, speed and time)
For a trip at a steady speed, with the units of the speed matching the units of the distance and the time:

$$ \begin{gathered} \text{distance} = \text{speed} \times \text{time}, \\ \text{time} = \text{distance} \div \text{speed}, \\ \text{speed} = \text{distance} \div \text{time}. \end{gathered} $$
:::

::: proof
Take a whole number of hours first, such as 3. Each hour is a group of 1 hour and the speed in kilometres, so 3 hours give 3 groups of the speed, which is $3 \times$ speed (@prop:rat-groups). For a part of an hour, use the fact that equal times give equal distances. Half an hour is one of two equal halves of an hour, so its distance is half the speed. A time of 2.5 hours is 2 hours and a half, so its distance is 2 groups of the speed and half a group, which is $2.5 \times$ speed. So the distance is the speed times the time.

The other two facts come from the bar. To find the time, ask how many boxes of the speed fill the distance. This is division as "how many groups": time is distance divided by speed. To find the speed, share the distance equally among the hours. This is division as "how much in each group": speed is distance divided by time. In each case the division undoes the multiplication of the first fact.
:::

The units must match because 60 km/h is 60 km in each hour: it multiplies a time in hours, not in minutes. If the time is in minutes, change it to hours first.

The triangle in @fig:spd-three-facts (b) holds the three facts in one picture. Cover the quantity that you want. If you cover the distance, you see speed next to time: multiply. If you cover the time or the speed, you see the distance over the other one: divide. The triangle is only a way to remember. The reason is the bar of boxes. If you forget the triangle, draw a few boxes and ask: what is one box, how many boxes, what is the whole bar?

::: example ex:spd-three-uses (The train)
The train goes at a steady 90 km/h.

- In 3 hours it goes $90 \times 3 = 270$ km.
- For 450 km it needs $450 \div 90 = 5$ hours, because 5 boxes of 90 km fill 450 km.
- In 2.5 hours it goes $90 \times 2.5 = 225$ km: two boxes of 90 km and half a box of 45 km.
- A second train goes 150 km in 2 hours. Its speed is $150 \div 2 = 75$ km/h, so it is not at 90 km/h.
:::

::: example ex:spd-not-steady (A non-example: a trip that is not steady)
A bus goes 30 km in its first hour, through a town with many stops. In its second hour it goes 80 km on a main road. The trip is 110 km in 2 hours. How far did the bus go in its first half hour?

The facts of @prop:spd-three-facts do not answer this. They need a steady speed, so that each hour is a box of the same size. Here the two boxes are 30 km and 80 km, so the bar is not made of equal boxes. The division $110 \div 2 = 55$ km/h gives a number, but the bus did not go 55 km in either hour, and $55 \times 0.5 = 27.5$ km is not the distance of the first half hour. The bus may have waited at a stop for 10 minutes of it. The number 55 km/h is the average speed of the trip, which @sec:average-speed explains.
:::

## Hours and minutes

Real times are often in hours and minutes, such as 1 h 30 min. With a speed in km/h, the time must be in hours. @fig:spd-time-line shows minutes and hours as a double number line.

::: figure fig:spd-time-line {fig=s9-spd-time-line width=1}
Minutes on the top line and hours on the bottom line. 60 minutes are 1 hour, so 20 minutes are $\tfrac{1}{3}$ of an hour, 30 minutes are 0.5 hours and 90 minutes are 1.5 hours.
:::

To write minutes as hours, divide the minutes by 60. So 45 min is $\tfrac{45}{60} = \tfrac{3}{4}$ h, or 0.75 h. But 20 min is $\tfrac{20}{60} = \tfrac{1}{3}$ h, and this decimal does not end: 0.3333 h with 3s that go on. Keep such a time as a fraction.

::: example ex:spd-minutes (Times in minutes)
- A bus goes at 45 km/h for 20 minutes. The time is $\tfrac{1}{3}$ h, so the distance is $45 \div 3 = 15$ km.
- A car goes at 80 km/h for 1 h 15 min. The time is $1 + \tfrac{15}{60} = 1.25$ h, so the distance is $80 \times 1.25 = 100$ km.
:::

The way back, from hours to minutes, multiplies by 60. A time of 0.4 h is $0.4 \times 60 = 24$ minutes. A time of 2.25 h is 2 hours and $0.25 \times 60 = 15$ minutes, which is 2 h 15 min.

::: example ex:spd-how-long (How long does it take?)
Mai's aunt drives 75 km to a lake at a steady 90 km/h. How long does the drive take, in hours and minutes?

Step 1. Choose the fact. You know the distance and the speed, and you want the time: time $=$ distance $\div$ speed.

Step 2. Divide, with matching units. The speed is in km/h and the distance in km, so the time comes in hours: $75 \div 90 = \tfrac{75}{90} = \tfrac{5}{6}$ h.

Step 3. Change the hours to minutes. Multiply by 60: $\tfrac{5}{6} \times 60 = 50$ minutes.

Step 4. Check with the first fact. In 50 minutes, which is $\tfrac{5}{6}$ h, the car goes $90 \times \tfrac{5}{6} = 75$ km. The drive takes 50 minutes.
:::

::: pitfall pit:spd-one-thirty (1 h 30 min is not 1.30 h)
A drive of 130 km takes 1 h 30 min. Leo writes 1.30 h and works out a speed of $130 \div 1.3 = 100$ km/h. But 1.30 h is the same number as 1.3 h, and 0.3 h is $0.3 \times 60 = 18$ minutes. So 1.3 h is 1 h 18 min. The digits after the point count tenths and hundredths of an hour, not minutes. Thirty minutes are half an hour, so 1 h 30 min is 1.5 h, and the speed is $130 \div 1.5 \approx 86.7$ km/h.
:::

::: check chk:spd-distance-time
1. A ship goes at a steady 24 km/h for 5 hours. How far does it go?
2. A cyclist goes 54 km at a steady 18 km/h. How long does she take?
3. Write 1 h 45 min and 40 min in hours.
4. A car goes 210 km in 2 h 30 min at a steady speed. Find its speed.
5. A calculator says that a trip takes 3.2 h. Write the time in hours and minutes.
:::
