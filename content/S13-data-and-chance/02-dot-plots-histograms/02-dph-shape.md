---
title: The shape of the data
---

Three classes answer three different questions, and each class draws a dot plot. The three pictures in @fig:dph-shapes look different. In (a) the dots rise to a peak in the middle and fall again, the same on both sides. In (b) most dots are on the left, and a few stray far to the right. In (c) there are two groups of dots with an empty space between them. Each shape tells a different story about the group.

::: figure fig:dph-shapes {fig=s13-dph-shapes width=1}
Three shapes of data. (a) Symmetric: the left half is a mirror image of the right half. (b) Skewed to the right: a long tail of large values. (c) Two clusters with a gap from 5 to 6.
:::

## Words for the shape

When we describe data, we first say where the data are and how they are spread. Then we use these words.

- A peak is a value, or a few values next to each other, where the dots pile up higher than around them.
- A cluster is a group of dots close together.
- A gap is an empty part of the line between dots.
- The tail of the data is the part where the columns get lower and lower, at one end.

These are everyday words, and they are not exact. Two people can disagree about whether two dots form a cluster. Two shapes have exact names.

::: definition def:dph-symmetric (Symmetric data and skewed data) {lean="none: the school names for data whose dot plot is its own mirror image about a vertical line, and for data with a long tail on one side"}
Data are **symmetric data** about a value $c$ when, for each number $d$, the value $c - d$ has the same frequency as the value $c + d$. Data are **skewed data** when the dot plot has a long tail on one side and not on the other. They are skewed to the right when the long tail has the large values, and skewed to the left when it has the small values.
:::

The data of (a) are symmetric about 5. The value 4 has the frequency 4, and so does 6. The values 3 and 7 both have the frequency 3, and so on. If we fold the dot plot along a vertical line through 5, each column falls on a column of the same height.

The word "symmetric" is exact, but real data are rarely exactly symmetric. We say "roughly symmetric" when the two sides are nearly mirror images. The word "skewed" is not exact: it says what the eye sees.

::: example ex:dph-describe (Describing a shape)
Describe the data of @fig:dph-dot, the books read by 24 pupils.

Step 1. Where are the data? From 0 to 6 books.

Step 2. Peak: 2 books, with 7 pupils.

Step 3. Tail: the columns fall slowly to the right, from 7 dots at 2 to 1 dot at 6. On the left there are only two columns, at 0 and 1.

Step 4. Shape: the data are skewed to the right. There are no gaps. Most pupils read 1 to 3 books, and a few read many more.
:::

Many data about time or money are skewed to the right. Waiting times, prices of houses and the minutes of reading of a class are of this kind. Nothing can be less than 0, but a few values can be far above the rest. Heights and the marks of a large test are often roughly symmetric.

## What the shape tells us

Two clusters often mean that the data come from two different groups. If the heights of the pupils and of their parents are in one dot plot, we see a cluster of children and a cluster of adults. A gap asks a question: why does no data value fall here? A value far from the rest also asks a question. It can be an error, such as a height of 15 cm written for 150 cm. Or it can be a real and unusual case. In Chapter 3 we call such a value an outlier.

::: example ex:dph-not-symmetric (A non-example: one peak in the middle)
The values 1, 2, 2, 3, 3, 3, 4, 4 have the frequencies 1, 2, 3 and 2. The dot plot rises to a peak at 3. But it is not symmetric about 3: the value 2 has the frequency 2, and the value 4 has the frequency 2, but 1 has the frequency 1 and 5 has the frequency 0. A single peak in the middle does not make data symmetric. Each pair $c - d$ and $c + d$ must match.
:::

::: pitfall pit:dph-tail-side (The tail names the side)
Minh looks at @fig:dph-shapes (b) and says: "The data are skewed to the left, because most of the dots are on the left." But the name comes from the tail, not from the pile. The long tail of (b) points to the right, toward the large values, so the data are skewed to the right.
:::

::: check chk:dph-shape
1. Are the data 2, 3, 3, 4, 4, 4, 5, 5, 6 symmetric? About which value?
2. Describe the shape of the data 1, 1, 1, 2, 2, 2, 2, 3, 3, 4, 6, 9.
3. A dot plot of the ages of the people at a school concert shows two clusters. Give a reason.
4. Are the house prices of a town more likely to be skewed to the right or to the left? Why?
:::
