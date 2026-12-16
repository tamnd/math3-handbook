---
title: "Notes"
---

## History

The idea of correlation grew out of the study of heredity. Around 1875 Francis Galton grew sweet peas from seeds of seven sizes. He found that the offspring of large seeds were large, but on average less large than their parents: their sizes reverted towards the mean [@oconnor2003ga]. Later he plotted the heights of adult children against the heights of their parents, and found the same pull towards the mean [@galton1886]. Chapter 7 returns to this effect.

In 1888 Galton asked how the lengths of two parts of the same body are related, such as the forearm and the height [@galton1888]. He measured each length from its median, in units of its own spread, much as our z-scores do. He then found the slope of the trend line in these units and called it the index of co-relation. This is the first measure of the strength of an association between two measurements [@stigler1986; @oconnor2003ga].

Karl Pearson read Galton's book Natural Inheritance of 1889 and took the work further [@oconnor2003pe]. In a paper of 1896 he found the best value of the correlation for two measurements that follow a normal law [@pearson1896; @stigler1986]. It is the mean of the products of the deviations, divided by the product of the standard deviations. This is the formula of @prop:crr-formula, and $r$ is still often called the Pearson correlation coefficient. In 1901 Pearson, Galton and the zoologist Walter Weldon founded the journal Biometrika for the statistics of living things [@oconnor2003pe].

The warnings of this chapter are younger. In 1950 William Robinson showed with census data that correlations of groups can mislead about persons [@robinson1950]. In 1973 Frank Anscombe published his four data sets to show that a computation needs a plot [@anscombe1973].

## Where it goes

Chapter 7 finds the best line through a scatter plot. Its slope is $r \frac{\sigma_y}{\sigma_x}$, and $r^2$ measures how much of the spread of $y$ the line explains. In P1 the correlation of two random variables is defined in the same way, with expected values in place of means, and the proof of @thm:crr-range becomes the inequality of Cauchy and Schwarz. In linear algebra, $r$ is the cosine of the angle between the two lists of deviations, seen as vectors.

## Other books

Freedman, Pisani and Purves [@freedman2007] give two chapters to correlation, with many scatter plots of real data, such as the heights of fathers and sons, and a careful discussion of ecological correlations. Diez, Çetinkaya-Rundel and Barr [@diez2019] treat correlation in their Chapter 8, with real data and exercises with software. Stigler [@stigler1986] tells the story of Galton and Pearson in detail.
