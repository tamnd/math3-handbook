---
title: The range
---

The simplest way to say how spread out Minh's delays are is to give the shortest and the longest delay. Line A goes from 5 to 7 minutes, and line B from 1 to 10 minutes. The difference of the two ends is one number that measures the spread.

## Greatest minus least

::: definition def:spr-range (Range) {lean="none: the school name for the greatest value of data minus the least value"}
The **range** of numerical data is the greatest value minus the least value.
:::

The range of line A is $7 - 5 = 2$ minutes, and the range of line B is $10 - 1 = 9$ minutes. The larger range says that line B is more spread out. The range is never negative, and it is 0 only when all the values are equal.

::: example ex:spr-temps (Two cities)
In one week, the highest temperatures in a city by the sea were 21, 22, 22, 23, 23, 24 and 26 degrees. In a city in the mountains they were 14, 18, 22, 25, 27, 28 and 27 degrees.

Step 1. The range by the sea is $26 - 21 = 5$ degrees.

Step 2. The least value in the mountains is 14 and the greatest is 28, so the range is $28 - 14 = 14$ degrees.

Step 3. The weather in the mountains changes much more from day to day.
:::

The range keeps the unit of the data. Delays in minutes give a range in minutes, and temperatures in degrees give a range in degrees.

::: proposition prop:spr-range-shift (Moving and stretching the data)
When the same number $k$ is added to each data value, the range does not change. When each value is multiplied by the same positive number $k$, the range is multiplied by $k$.
:::

::: proof
Let $a$ be the least and $b$ the greatest value, so the range is $b - a$. Adding $k$ keeps the order of the values, so the least new value is $a + k$ and the greatest is $b + k$. The new range is $(b + k) - (a + k) = b - a$. Multiplying by a positive $k$ also keeps the order, since $x \leq y$ exactly when $k \times x \leq k \times y$. The new range is $k \times b - k \times a = k \times (b - a)$.
:::

So a bonus of 3 marks for each pupil moves the marks, but it does not spread them. Doubling every price doubles the range of the prices.

::: example ex:spr-not-range (A non-example: "from 1 to 10")
Leo writes: "The range of line B is 1 to 10." This gives the two ends, but it is not the range. The range is one number, the difference $10 - 1 = 9$. Two pairs of ends can give the same range: delays from 1 to 10 and delays from 21 to 30 both have the range 9.
:::

::: pitfall pit:spr-two-values (The range sees only two values)
The range uses only the least and the greatest value. If line A had one bad day with a delay of 25 minutes, its range would jump from 2 to 20. Yet on 8 of the 9 days nothing changed. One outlier can make the range large. Section 3 gives a measure that resists this.
:::

::: check chk:spr-range
1. Find the range of 12, 7, 19, 3, 15.
2. The range of some data is 0. What can you say about the values?
3. The masses of some parcels have the range 4 kg. Each parcel gets 1 kg of packing. What is the new range?
4. Give two data sets with the range 6, one with 3 values and one with 6 values.
:::
