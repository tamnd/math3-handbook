---
title: A table of penguins
---

K. B. Gorman and her colleagues measured the penguins of three species on three islands near Palmer Station in Antarctica, from 2007 to 2009 [@gorman2014]. The file has 344 birds. For each bird it gives the species, the island, the length and depth of the bill and the length of the flipper in millimetres, the body mass in grams, the sex and the year. Two birds lack all four measurements, so 342 birds remain with four numbers each.

## The data matrix

Put the four numbers of bird $i$ in row $i$. The result is a $342 \times 4$ matrix, and @fig:dmx-table shows its first rows. A row is one bird, and a column is one variable.

::: figure fig:dmx-table {fig=c5-dmx-table width=0.85}
The first five rows of the $342 \times 4$ penguin matrix. The shaded row $x_2^{\mathsf T}$ holds the four measurements of one bird. The shaded column holds one variable, the flipper length, for all birds. The fourth bird of the file lacks its measurements, so these rows are birds 1, 2, 3, 5 and 6 of the file.
:::

In C5 a [[data-matrix|data matrix]] has $n$ rows and $p$ columns, so $X \in \mathbb{R}^{n \times p}$ and $x_{ij}$ is variable $j$ of item $i$. Row $i$ is $x_i^{\mathsf T}$, with $x_i \in \mathbb{R}^{p}$. A1 wrote $N$ and $d$; statistics writes $n$ and $p$, and so do we. For the penguins $n = 342$ and $p = 4$.

The mean of the data is $\bar{x} = \frac1n \sum_{i} x_i$. The [[centred-data|centred data]] is $X_c = X - \mathbf{1} \bar{x}^{\mathsf T}$, and the [[sample-covariance|sample covariance matrix]] is
$$ S = \frac{1}{n - 1} X_c^{\mathsf T} X_c , \qquad s_{jk} = \frac{1}{n - 1} \sum_{i = 1}^{n} (x_{ij} - \bar{x}_j)(x_{ik} - \bar{x}_k) . $$ {#eq:dmx-covariance}
A1 proved that $S$ is positive semidefinite (@thm:covariance-psd), and that its eigenvectors are the directions of largest variance (@thm:pca-variance). For the penguins,
$$ \bar{x} = (43.92,\ 17.15,\ 200.92,\ 4201.75), \qquad \operatorname{diag}(S) = (29.81,\ 3.90,\ 197.73,\ 643131) . $$
The variance of the body mass is more than 3000 times that of any other column, because grams are small units. @sec:dmx-scaling returns to this.

The first column of $X_c$ tells how much longer than average the bill of each bird is. A positive entry $s_{34} = 9824$ says that birds with long flippers tend to be heavy. Whether two numbers like these are comparable depends on the units, and much of this chapter is about that question.

## The nine data sets

Nine public data sets run through C5, and the table below lists them. Each is a CSV file in `examples/C5/data/`, whose README records the source, the licence, the date of the copy, the changes made and a checksum of each file. The Go package `examples/C5/dataset` loads all nine, and its tests check the sizes in the table.

| data | rows | variables | source | licence |
| --- | --- | --- | --- | --- |
| iris | 150 flowers | 4 measurements, species | [@fisher1936; @anderson1935] | CC BY 4.0 |
| penguins | 344 birds | 4 measurements, species, island, sex, year | [@gorman2014] | CC0 |
| Old Faithful | 299 eruptions | the wait and the duration | [@azzalini1990] | GPL-2 or GPL-3 |
| red wines | 1599 wines | 11 chemical measurements, quality | [@cortez2009] | CC BY 4.0 |
| breast cancer | 569 tumours | 30 measurements of the nuclei, diagnosis | [@street1993] | CC BY 4.0 |
| digits | 1797 images | 64 pixels, and 1024 pixels as bitmaps | [@alpaydin1998] | CC BY 4.0 |
| Auto MPG | 398 cars | 7 numbers and a name | [@quinlan1993] | CC BY 4.0 |
| karate club | 34 members | 78 ties | [@zachary1977] | BSD |
| cities | 20 cities | latitude, longitude | [@geonames] | CC BY 4.0 |

A few facts about the rows matter later.

- The iris file is the corrected copy of Fisher's table in the UCI repository, the file of A1 Chapter 14 [@bezdek1999].
- Of the 344 penguins, 342 have all four body measurements and 333 also have the sex.
- Old Faithful comes from the R package MASS. At night the observers recorded some durations only as short, medium or long, and the file codes them as 2, 3 and 4 minutes. Every use of the durations keeps the 221 eruptions with a measured duration.
- The breast cancer data has 212 malignant and 357 benign tumours. Its 30 columns are the mean, the standard error and the mean of the three largest values of 10 quantities.
- The digits are the 1797 test images of Alpaydin and Kaynak, as counts of 8 by 8 blocks and as binary bitmaps of 32 by 32 pixels.
- Six of the 398 cars of Auto MPG lack the horsepower (@sec:dmx-missing).
- The karate club is Zachary's network of 34 members and 78 ties, as NetworkX distributes it. It has no weights.

A data set is a sample from some population, and the same table can serve many questions. Chapters 2 to 12 ask them: how fuel use depends on weight, which directions carry the variance, which tumours are malignant, how the digits cluster, and how a few entries determine a whole matrix.

::: check chk:dmx-opening
1. What are $n$, $p$ and the meaning of $x_{23}$ for the penguin matrix?
2. Why does each column of $X_c$ add up to 0?
3. In which unit is $s_{44} = 643131$ measured?
:::
