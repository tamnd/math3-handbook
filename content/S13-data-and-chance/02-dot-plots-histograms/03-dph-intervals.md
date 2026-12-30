---
title: Grouping the data
---

Leo's 30 heights go from 136 cm to 171 cm, and almost every height is different. A dot plot of them is long and flat, with columns of one or two dots. To see the shape, Leo cuts the number line into pieces of the same length, 5 cm each, and counts the heights in each piece. @fig:dph-intervals shows the dots and the cuts.

::: figure fig:dph-intervals {fig=s13-dph-intervals width=1}
The 30 heights as a dot plot, cut into intervals of 5 cm. The number above each interval is its count. A height on a cut, such as 150 cm, goes into the interval on its right.
:::

## Class intervals

::: definition def:dph-interval (Class interval and grouped frequency table) {lean="none: the school names for a half-open interval of values used to group numerical data and for the table of the counts in such intervals"}
A **class interval** is a part of the number line from a value $a$ up to a value $b$, which contains $a$ and does not contain $b$. We write it "from $a$ to under $b$". The width of the interval is $b - a$. A **grouped frequency table** lists class intervals that follow one another, and for each interval the number of data values in it.
:::

Why "under $b$"? A height of 150 cm must go into one interval, not two. With the rule "the left end is in, the right end is out", 150 goes into the interval from 150 to under 155, and not into the interval from 145 to under 150.

::: proposition prop:dph-one (Each value lands in exactly one interval)
Take the class intervals of width $w$ that start at $a$: from $a$ to under $a + w$, from $a + w$ to under $a + 2w$, and so on, up to the interval that ends at $a + K \times w$. Each value $v$ with $a \leq v < a + K \times w$ lies in exactly one of these intervals.
:::

::: proof
The interval number $k$, counted from 0, goes from $a + k \times w$ to under $a + (k + 1) \times w$. The value $v$ lies in it exactly when $k \times w \leq v - a < (k + 1) \times w$, that is, when $k \leq \dfrac{v - a}{w} < k + 1$. For a number between 0 and $K$, there is exactly one whole number $k$ with this property: the whole number part of $\dfrac{v - a}{w}$. So $v$ lies in exactly one interval.
:::

So, as in Chapter 1, the frequencies of a grouped frequency table add up to the number of data values, when the intervals cover all the data.

The proof also gives a quick way to find the interval of a value. For $v = 157$, $a = 135$ and $w = 5$: $\dfrac{157 - 135}{5} = 4.4$, so $k = 4$, and 157 is in the interval from $135 + 20 = 155$ to under 160.

::: example ex:dph-table (Leo's grouped frequency table)
Make a grouped frequency table of the 30 heights with intervals of 5 cm.

Step 1. The least height is 136 and the greatest is 171. Start at 135 and end at 175, so that the intervals start at multiples of 5 and cover all the data.

Step 2. Count the heights in each interval, from @fig:dph-intervals. From 135 to under 140: 2. From 140 to under 145: 3. Then 7, 8, 4, 3, 2 and 1.

Step 3. Check: $2 + 3 + 7 + 8 + 4 + 3 + 2 + 1 = 30$.
:::

A grouped table loses some facts. From the table we know that 8 pupils are from 150 to under 155 cm, but we no longer know their exact heights. In return, we see the shape.

::: example ex:dph-bad-intervals (A non-example: intervals that overlap)
Sam uses the intervals 135 to 140, 140 to 145, 145 to 150, and so on, and he puts each height on a cut into both intervals. Six heights lie on a cut: 145, 150, 150, 155, 160 and 165. His table counts each of them twice and has the total 36, not 30. These are not class intervals in our sense, because 150 belongs to two of them. The rule "from $a$ to under $b$" prevents this.
:::

## Choosing the intervals

For school data, 5 to 10 intervals usually work well. Fewer intervals hide the shape, and more intervals leave many intervals with 0 or 1 value. Choose a width that is easy to read, such as 2, 5, 10 or 20, and start the first interval at a multiple of the width. Section 4 shows what happens with a poor width.

When data are rounded, the intervals need care. Leo measured to the nearest centimetre, so a height written as 150 cm is between 149.5 cm and 150.5 cm. For school data we ignore this half centimetre and work with the written values.

::: pitfall pit:dph-gaps-in-table (Intervals with holes)
Kim makes the intervals 135 to 139, 140 to 144, 145 to 149, and so on, for heights in whole centimetres. This works for her whole numbers. But then a height of 139.5 cm fits no interval. Intervals "from $a$ to under $b$" that follow one another leave no holes, for any data.
:::

::: check chk:dph-intervals
1. In which interval of width 5, starting at 135, is the height 165 cm? And 164 cm?
2. Make a grouped frequency table with intervals of width 10, starting at 0, for the data 3, 17, 25, 8, 12, 14, 31, 19, 22, 10, 6, 28.
3. The data go from 47 to 93. Choose a width and a first interval.
4. Why does a grouped frequency table lose some facts about the data?
:::
