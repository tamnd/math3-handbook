---
title: Drawing a box plot
---

A list of five numbers is short, but a picture is quicker to read. We draw the five-number summary above a scale, as in @fig:box-build. The middle half of the data becomes a box, and the lower and upper quarters become two lines.

::: figure fig:box-build {fig=s13-box-build width=1}
The books read by 11 pupils. Below: the dot plot. Above: the box plot on the same scale, drawn from the five-number summary 2, 5, 8, 12, 21.
:::

## Box and whiskers

::: definition def:box-plot (Box plot) {lean="none: a school picture of the five-number summary above a scale"}
A **box plot** of numerical data is drawn above a scale from the five-number summary. A box goes from $Q_1$ to $Q_3$, with a line across it at the median. Two lines, the whiskers, go from the ends of the box to the least value and to the greatest value.
:::

A box plot is also called a box-and-whisker plot. It can lie along the scale, as in this book, or stand up beside a scale.

::: example ex:box-draw (Drawing the box plot of the books)
Draw the box plot of the books of @ex:box-books.

Step 1. The five-number summary is 2, 5, 8, 12, 21.

Step 2. Draw a scale that covers all the values, from 0 to 24, with equal steps.

Step 3. Above the scale, draw a box from 5 to 12, and a line across the box at 8.

Step 4. Draw a whisker from 2 to the left end of the box, and a whisker from the right end of the box to 21. Give the scale a name: books read in a year.
:::

## Reading a box plot

The four parts of a box plot are the left whisker, the two parts of the box and the right whisker. Each part holds about a quarter of the data. The box holds about half of the data, the middle half. Its length is the interquartile range. The whole plot, from the end of one whisker to the end of the other, is as long as the range.

The parts can have different lengths. In @fig:box-build the right whisker, from 12 to 21, is longer than the left whisker, from 2 to 5. Both whiskers stand for about a quarter of the pupils. The long whisker says that the values of the top quarter are spread out, from 12 to 21 books. The short one says that the values of the bottom quarter lie close together. A box plot whose right part is long shows data that are [[skewed-data|skewed]] to the right.

::: example ex:box-not-bar (A non-example: a bar for the mean)
Sam draws one bar from 0 up to 9.2, the mean of the books. This bar shows the centre, but nothing about the spread. It does not show the quartiles, the least value or the greatest value. It is a bar for one number, not a box plot.
:::

A box plot is short because it keeps only five numbers. The rest of the data is lost. So different data can give the same picture.

::: proposition prop:box-same-plot (Different data, the same box plot)
There are two different data sets with the same box plot.
:::

::: proof
@fig:box-same shows two data sets of 11 values. Data A are 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, and data B are 0, 2, 2, 2, 2, 5, 8, 8, 8, 8, 10. Both have the least value 0, the median 5 at the sixth place and the greatest value 10. The lower half of A is 0, 1, 2, 3, 4, and the lower half of B is 0, 2, 2, 2, 2, so both have $Q_1 = 2$. The upper half of A is 6, 7, 8, 9, 10, and the upper half of B is 8, 8, 8, 8, 10, so both have $Q_3 = 8$. The five-number summaries are equal, so the box plots are equal.
:::

::: figure fig:box-same {fig=s13-box-same width=1}
Data A and data B have different dot plots, but the same five-number summary 0, 2, 5, 8, 10, and so the same box plot.
:::

Data A are spread out evenly, and data B sit in two heaps, at 2 and at 8. The box plot cannot see this. When the shape matters, draw a dot plot or a histogram as well.

::: pitfall pit:box-long-part (A longer part does not hold more values)
Ben sees the long right whisker of the books and says: "Most pupils read between 12 and 21 books." This is wrong. Each of the four parts holds about a quarter of the pupils, whatever its length. A long part means that its values are spread out, and a short part means that they are crowded together.
:::

::: check chk:box-plots
1. A box plot has whiskers from 12 to 20 and from 35 to 50, and a box from 20 to 35 with the median at 26. Give the five-number summary and the interquartile range.
2. In the box plot of question 1, about what fraction of the values lie from 12 to 20? About what fraction lie from 20 to 50?
3. The right whisker of a box plot is three times as long as the left whisker. Are there more values in the right whisker?
4. Can you read the mode from a box plot? Use @fig:box-same.
:::
