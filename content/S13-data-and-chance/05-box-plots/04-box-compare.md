---
title: Comparing two groups
---

Now we can answer the question about the long jumps of the two classes. We find the five-number summary of each class and draw the two box plots on one scale, one above the other, as in @fig:box-compare.

::: figure fig:box-compare {fig=s13-box-compare width=1}
The jumps of classes 7A and 7B as box plots on one scale. The median of 7A, 152 cm, lies to the right of the whole box of 7B.
:::

## Box plots side by side

::: definition def:box-parallel (Parallel box plots) {lean="none: a school picture of the box plots of several groups above one scale"}
**Parallel box plots** are the box plots of two or more groups, drawn one above the other above the same scale.
:::

With one scale for all the groups, the eye can compare the positions and the lengths of the parts. To compare two groups, look at four things, and write each one as a sentence about the data:

- the centre: which median is greater, and by how much;
- the spread: which group has the larger interquartile range and the larger range;
- the overlap: how much of one box lies over the other box;
- the outliers: does a group have values far from the rest?

::: example ex:box-jumps (Which class jumps further?)
Compare the jumps of classes 7A and 7B.

Step 1. The five-number summary of 7A is 128, 142, 152, 163, 182, and that of 7B is 118, 132, 140, 148, 160, in centimetres.

Step 2. The centre. The median of 7A is $152 - 140 = 12$ cm greater than the median of 7B. A usual pupil of 7A jumps further than a usual pupil of 7B.

Step 3. The spread. The interquartile range of 7A is $163 - 142 = 21$ cm, and that of 7B is $148 - 132 = 16$ cm. The ranges are 54 cm and 42 cm. The jumps of 7A are more spread out.

Step 4. The overlap and outliers. The boxes overlap from 142 to 148 cm. The median of 7A lies above the whole box of 7B. The fences of 7A are 110.5 and 194.5, and those of 7B are 108 and 172, so there are no outliers.

Step 5. In words: on the whole, class 7A jumps further than class 7B, and its jumps vary more. But the groups overlap, and the best jumps of 7B are better than many jumps of 7A.
:::

The median of 7A, 152, is greater than the upper quartile of 7B, 148. This says more than "7A is a little better".

::: proposition prop:box-median-above (A median above the other box)
Two groups have numerical data. If the median of the first group is greater than the upper quartile $Q_3$ of the second group, then at least half of the values of the first group are greater than this $Q_3$.
:::

::: proof
Let the first group have $n$ values in order. When $n$ is odd, the median is the value at the middle place $\dfrac{n + 1}{2}$. The values from this place to the end are at least the median, and there are $\dfrac{n + 1}{2}$ of them, more than half. When $n$ is even, the median is the mean of the values at the places $\dfrac{n}{2}$ and $\dfrac{n}{2} + 1$. The values from the place $\dfrac{n}{2} + 1$ to the end are at least the median, and there are $\dfrac{n}{2}$ of them, half of the values. In both cases, at least half of the values are at least the median. The median is greater than $Q_3$ of the second group, so these values are greater than this $Q_3$ too.
:::

For the jumps, at least half of 7A, 8 pupils or more, jumped further than 148 cm. In fact 9 pupils of 7A did. In class 7B only 3 pupils did, about a quarter of the class, as the upper quartile says.

::: example ex:box-not-same-scale (A non-example: two scales)
Kim draws the box plot of 7A above a scale from 120 to 190, and the box plot of 7B under it above a scale from 110 to 170. She makes both scales the same width on the page. Now the two boxes seem to be in the same place, though the medians differ by 12 cm. These are not parallel box plots, because the scales are not the same. Box plots can only be compared by eye on one scale.
:::

::: pitfall pit:box-every (A better median is not better for everyone)
Sam says: "The median of 7A is greater, so every pupil of 7A jumps further than every pupil of 7B." This is wrong. The box plots compare the groups, not single pupils. The best pupil of 7B jumped 160 cm, further than 10 pupils of 7A. Write "on the whole" or "a usual pupil", and say how much the groups overlap.
:::

::: check chk:box-compare
1. Group P has the five-number summary 10, 14, 18, 21, 25, and group Q has 8, 15, 22, 26, 31. Which group has the greater median? Which has the larger interquartile range?
2. For the groups of question 1, what does @prop:box-median-above say?
3. Why must parallel box plots use the same scale?
4. Two groups have the same median, but different interquartile ranges. Write one sentence to compare them.
:::
