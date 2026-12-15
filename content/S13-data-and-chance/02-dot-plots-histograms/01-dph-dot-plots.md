---
title: Dot plots
---

Mai asks the 24 pupils of her class: "How many books did you read last month?". The answers are whole numbers from 0 to 6. She draws a number line from 0 to 6, and for each pupil she puts a dot above the answer. When two pupils give the same answer, the second dot goes on top of the first. The dots pile up into columns, in @fig:dph-dot.

::: figure fig:dph-dot {fig=s13-dph-dot width=0.85}
The books that 24 pupils read last month. Left: a dot plot, one dot for each pupil. Right: the frequency table of the same data. The height of each column is the frequency in the table.
:::

## Drawing a dot plot

::: definition def:dph-dot-plot (Dot plot) {lean="none: the school name for a picture of numerical data with one dot for each data value above its place on a number line"}
A **dot plot** of numerical data draws a number line and puts one dot above the line for each data value, at the place of the value. Dots for equal values stand in a column, one above the other, at equal steps.
:::

A dot plot keeps every data value. In @fig:dph-dot you can count the 24 dots, and you can read that 7 pupils read 2 books and that one pupil read 6 books.

::: proposition prop:dph-same (A dot plot and a frequency table carry the same facts)
From a dot plot we can write the frequency table of its data, and from the frequency table we can draw the dot plot. The number of dots is the number of data values.
:::

::: proof
In a dot plot, the column above a value has one dot for each data value equal to it. So the number of dots in the column is the frequency of the value, and we can write the table. In the other direction, the table gives the frequency $f$ of each value, and we draw a column of $f$ dots above it. Each data value gives exactly one dot, so the number of dots is the number of data values.
:::

So the dot plot and the frequency table are two forms of the same data. The dot plot shows the data at a glance. The table is easier to calculate with.

::: example ex:dph-draw (Goals in football matches)
The numbers of goals in 15 matches are 2, 0, 3, 1, 1, 4, 2, 2, 0, 1, 2, 3, 1, 2, 7. Draw a dot plot.

Step 1. Find the least and the greatest value: 0 and 7. Draw a number line from 0 to 7 with equal steps.

Step 2. Count each value: 0 goals twice, 1 goal four times, 2 goals five times, 3 goals twice, 4 goals once and 7 goals once. There are no matches with 5 or 6 goals.

Step 3. Draw a column of dots for each value: 2, 4, 5, 2, 1, 0, 0 and 1 dots above 0 to 7.

Step 4. Check: $2 + 4 + 5 + 2 + 1 + 1 = 15$, the number of matches.
:::

The empty places above 5 and 6 matter. A dot plot keeps the scale of the number line, so it shows that the match with 7 goals was far from the others.

::: example ex:dph-not-dot (A non-example: a dot plot of names)
Kim draws a dot plot of the favourite colours of her class, with the colours along a line in the order red, blue, green, yellow. This is a picture of counts, like a bar graph. But it is not a dot plot in our sense, because the order and the distances on the line mean nothing. She could put green first, and nothing would change. A dot plot is for numerical data, where the line is a number line.
:::

::: pitfall pit:dph-uneven (Columns with uneven steps)
Ben draws the dots of some columns close together and others far apart. Then a column of 4 dots can look taller than a column of 5. Every dot of a dot plot must take the same step up, so that the heights of the columns compare as the frequencies. Squared paper helps: one dot in each square.
:::

::: check chk:dph-dot-plots
1. Draw a dot plot of the numbers 3, 5, 4, 3, 6, 3, 4, 8, 5, 3.
2. In @fig:dph-dot, how many pupils read at least 4 books?
3. A dot plot has columns of 1, 3, 6, 2 and 3 dots. How many data values does it show?
4. Why is a dot plot a poor choice for the heights of 30 pupils measured to the nearest centimetre?
:::
