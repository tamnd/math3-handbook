---
title: Units of speed
---

A cheetah can run at about 30 m/s for a short time. A car on a country road goes at 72 km/h. Which is faster? The number 72 is larger than 30, but the units are different. To compare the two speeds, write them in one unit.

## Three common units

A speed is a distance in one unit of time, so its unit has a unit of distance and a unit of time. Three units are common.

- Kilometres per hour, km/h, for cars, trains and long trips.
- Metres per second, m/s, for runners, wind, sound and science.
- Metres per minute, m/min, for walkers and short trips.

The number of a speed changes with the unit, but the speed does not. In @sec:how-fast Mai walks 80 m in each minute. In 60 minutes she walks $60 \times 80 = 4800$ m, which is 4.8 km. So her speed is 80 m/min and also 4.8 km/h.

## From kilometres per hour to metres per second

::: proposition prop:spd-kmh-ms (36 km/h is 10 m/s)
A speed of 36 km/h is the same as a speed of 10 m/s. In general, to change a speed from km/h to m/s, divide it by 3.6. To change a speed from m/s to km/h, multiply it by 3.6.
:::

::: proof
A speed of 36 km/h means 36 km in each hour. One kilometre is 1000 m, so 36 km is $36 \times 1000 = 36{,}000$ m. One hour is 60 minutes of 60 seconds, so 1 h is $60 \times 60 = 3600$ s. So the speed is 36,000 m in each 3600 s. At a steady speed, equal times give equal distances, so in one second the distance is $36{,}000 \div 3600 = 10$ m. That is 10 m/s.

The same steps work for any speed. A speed of $v$ km/h is $1000 \times v$ m in each 3600 s. In one second it is $1000 \times v \div 3600$ m. Since $3600 \div 1000 = 3.6$, this is $v \div 3.6$ m in each second. Going back, a speed of $w$ m/s is $w$ m in each second, so it is $3600 \times w$ m in an hour, which is $3600 \times w \div 1000 = 3.6 \times w$ km in an hour.
:::

@fig:spd-convert shows the proof as a [[ratio-table]]. The first column is 36,000 m in 3600 s. Divide both numbers by 60, and you have 600 m in 60 s, the distance of one minute. Divide both by 60 again, and you have 10 m in 1 s, the distance of one second. The ratio of metres to seconds stays the same in every column, because each step divides both rows by the same number.

::: figure fig:spd-convert {fig=s9-spd-convert width=1}
The speed 36 km/h as a ratio table of metres and seconds. Each arrow divides both rows by 60. The last column says 10 m in 1 s, so 36 km/h is 10 m/s.
:::

The number 3.6 is a conversion factor: it changes the number of a speed from one unit to another. Chapter 5 is about conversion factors of all kinds. @fig:spd-chart shows the factor 3.6 as a double number line, which you can use as a chart.

::: figure fig:spd-chart {fig=s9-spd-chart width=1}
A chart of speeds: metres per second on the top line and kilometres per hour on the bottom line. Each number on the bottom line is 3.6 times the number above it. The pair 10 m/s and 36 km/h is marked.
:::

::: example ex:spd-units (Speeds in two units)
- The cheetah runs at about 30 m/s. That is $30 \times 3.6 = 108$ km/h. The car at 72 km/h goes at $72 \div 3.6 = 20$ m/s. So the cheetah is faster.
- A top runner runs 100 m in about 10 seconds. That is about 10 m/s, and $10 \times 3.6 = 36$ km/h.
- Leo cycles at 250 m/min. In an hour he goes $60 \times 250 = 15{,}000$ m, which is 15 km. His speed is 15 km/h.
- A wind of 54 km/h is $54 \div 3.6 = 15$ m/s.
:::

::: example ex:spd-not-speed (A rate that is not a speed)
A car uses 1 litre of fuel for every 15 km. People write this as 15 km/L, "15 kilometres per litre". The unit has a slash, and it is a rate, but it is not a speed. Its second unit is a volume, not a time. The car goes 15 km for each litre of fuel, at any speed. You cannot change 15 km/L to km/h, because the rate says nothing about time. A unit of speed always has a unit of time after the slash.
:::

## Changing any unit of speed

You do not need to remember a factor for every pair of units. Write the speed as a distance in a time, change each unit, and divide to get one unit of time.

::: example ex:spd-change-units (A walker in m/min and km/h)
A walker goes at 5.4 km/h. Find the speed in m/min and in m/s.

Step 1. Write the speed as a distance in a time. The walker goes 5.4 km in 1 h.

Step 2. Change each unit. 5.4 km is $5.4 \times 1000 = 5400$ m, and 1 h is 60 min. So the walker goes 5400 m in 60 min.

Step 3. Divide to get one unit of time. In one minute the walker goes $5400 \div 60 = 90$ m, so the speed is 90 m/min. One minute is 60 s, so in one second the walker goes $90 \div 60 = 1.5$ m, and the speed is 1.5 m/s.

Step 4. Check with the factor. $5.4 \div 3.6 = 1.5$, so 5.4 km/h is 1.5 m/s.
:::

::: pitfall pit:spd-wrong-way (Multiplying where you must divide)
Leo changes 36 km/h to m/s. He remembers the number 3.6 and works out $36 \times 3.6 = 129.6$ m/s. That is faster than a racing car, so something is wrong. In one second you do not go far, so the number in m/s is always smaller than the number in km/h: divide by 3.6. Test each answer with sense. A walker goes at about 1 or 2 m/s, a cyclist at about 5 m/s and a car on a motorway at about 30 m/s.
:::

::: check chk:spd-units
1. Change 90 km/h to m/s.
2. Change 25 m/s to km/h.
3. A swimmer swims at 1.2 m/s. A boat goes at 4 km/h. Which is faster?
4. Change 3 km/h to m/min.
:::
