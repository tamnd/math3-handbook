---
title: Looking at data
---

Before we fit a model, we look at the data. A plot shows clusters, outliers, curves and coding errors that a summary number hides. J. W. Tukey made this looking into a method of its own, exploratory data analysis [@tukey1977]. A screen has two dimensions, so each plot of a table with $p > 2$ columns shows only part of it. This section gives three plots that show more than one pair of columns at once.

## The scatterplot matrix

A [[scatter-plot|scatter plot]] shows two columns. The scatterplot matrix shows all $p(p - 1)/2$ pairs, in a $p \times p$ grid whose panel in row $j$ and column $k$ plots column $k$ across and column $j$ up. @fig:dmx-scatter-matrix shows the four penguin measurements.

::: figure fig:dmx-scatter-matrix {fig=c5-dmx-scatter-matrix width=0.95}
The scatterplot matrix of the four measurements of the 342 penguins, with Adelie birds as dots, Chinstrap birds as triangles and Gentoo birds as squares. Below the diagonal each panel plots two variables, each scaled to its range. The diagonal names the variables with their ranges, and above it each cell gives the sample correlation of the pair.
:::

The panel of bill length and bill depth holds a surprise. Over all birds the correlation is $-0.235$, so longer bills seem to be shallower. Within each species it is positive: 0.391 for Adelie, 0.654 for Chinstrap and 0.643 for Gentoo. The Gentoo penguins have long and shallow bills, and they pull the overall correlation below 0. A correlation over a mixture of groups can have the opposite sign to the correlation inside every group. This is [Simpson's paradox]{.idx}, and the remedy is to look at the groups. The bill depth and the body mass show the same effect, with $-0.472$ overall and 0.576, 0.604 and 0.719 within the species.

## The parallel coordinate plot

A scatterplot matrix needs $p^2$ panels and shows only pairs. A parallel coordinate plot draws $p$ vertical axes side by side, one for each column, each scaled from the least to the largest value. An item becomes a broken line that crosses axis $j$ at the height of $x_{ij}$. @fig:dmx-parallel shows the 150 iris flowers of Fisher [@fisher1936].

::: figure fig:dmx-parallel {fig=c5-dmx-parallel width=0.85}
The parallel coordinate plot of the 150 iris flowers, with the sepal length, sepal width, petal length and petal width on four axes. Each flower is a broken line, solid for setosa, dashed for versicolor and dotted for virginica. On the two petal axes the setosa lines lie apart from the others.
:::

The plot shows that the petals separate the setosa flowers: their petal lengths run up to 1.9 cm, and those of the other two species start at 3.0 cm. Two columns with a positive correlation give lines that run nearly parallel between their axes, as the petal length and width do, with $r = 0.963$. A negative correlation gives lines that cross between the axes. The order of the axes matters, because only neighbouring axes can be compared, and with many items the lines merge into a band of ink. The plot works best for tens of columns and hundreds of items.

## The heat map of a correlation matrix

For 11 or more columns, even the pairs are too many to plot. A heat map of $R$ shows each $r_{jk}$ as the colour of a cell. @fig:dmx-correlation shows the 11 chemical measurements of the 1599 red wines of Cortez and his colleagues [@cortez2009].

::: figure fig:dmx-correlation {fig=c5-dmx-correlation width=0.95}
The sample correlation matrix of the 11 measurements of the red wines as a heat map. One colour marks positive correlations and the other marks negative ones, and the strength of the colour grows with $\lvert r_{jk} \rvert$. The cells with $\lvert r_{jk} \rvert > 0.5$ carry their values.
:::

Six pairs have $\lvert r \rvert > 0.5$. The fixed acidity correlates with the citric acid (0.672) and the density (0.668), and against the pH ($-0.683$), as chemistry predicts, since more acid means a lower pH. The free and the total sulfur dioxide correlate at 0.668, because the second contains the first. The alcohol and the density have $-0.496$, because alcohol is lighter than water. Correlated columns like these make least squares coefficients unstable, and Chapter 4 starts from this matrix.

## A plot is a projection

Each panel of a scatterplot matrix is a projection of the $n$ points of $\mathbb{R}^p$ onto a coordinate plane. A projection maps distinct points to the same place, and two items far apart in $\mathbb{R}^p$ can lie on top of each other in every panel. Clusters can hide in this way. No plane shows everything when $p > 2$, but some planes show more than others. Chapter 3 chooses the plane that keeps the most variance, the span of the first two principal directions (@thm:best-subspace). @sec:dmx-scaling showed that its answer depends on the scaling of the columns.

This chapter has left out much. Tukey's book gives the stem and leaf display, the box plot and many ways to re-express a column. Robust estimates of a whole covariance matrix, as the minimum covariance determinant, protect the Mahalanobis distance against outliers. Multiple imputation fills each hole several times and so accounts for the uncertainty of the fill. Data that comes as a graph, as the karate club, needs other tools, and Chapter 9 gives them.

::: check chk:dmx-plots
1. How many panels below the diagonal does a scatterplot matrix of 6 columns have?
2. In a parallel coordinate plot two columns have correlation $-1$. What do the lines between their axes look like?
3. Can two groups of points that are well separated in $\mathbb{R}^3$ overlap in all three coordinate planes? Give an example.
:::
