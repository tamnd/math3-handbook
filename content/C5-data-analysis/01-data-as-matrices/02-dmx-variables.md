---
title: Variables and encodings
---

A column of the penguin file can hold three kinds of values. A [numerical variable]{.idx} has values that we can add and subtract, as the flipper length in millimetres. An [ordinal variable]{.idx} has values in an order, but the gaps between them have no fixed size. The quality of a red wine is a grade from 0 to 10 that tasters gave, and in the file only the grades 3 to 8 occur. A [categorical variable]{.idx} has values with no order, as the species or the island of a penguin. S13 called such values [[categorical-data|categorical data]].

A matrix holds numbers, so a categorical column must become numbers before it enters $X$. To write the islands Biscoe, Dream and Torgersen as 1, 2 and 3 is a bad choice. It says that Dream lies between the other two, and that the step from Biscoe to Dream equals the step from Dream to Torgersen. A distance or a linear model then uses this false order.

## One-hot encoding

::: definition def:dmx-one-hot (One-hot encoding)
Let a categorical variable take values in a set of $k$ levels $\{1, \ldots, k\}$, and let $c_i$ be its value for item $i$. The **one-hot encoding** of the variable is the matrix $E \in \{0, 1\}^{n \times k}$ with $e_{ij} = 1$ if $c_i = j$ and $e_{ij} = 0$ otherwise.
:::

::: lean def:dmx-one-hot
:::

Each row of $E$ has exactly one entry 1, so $E \mathbf{1} = \mathbf{1}$. The column sums count the items at each level. For the 342 penguins and the island, the column sums are 167 for Biscoe, 124 for Dream and 51 for Torgersen. All three distances between two rows of $E$ in different levels are $\sqrt 2$, so the encoding puts no level nearer to another.

The columns of $E$ are the [[indicator-variable|indicator variables]] of the levels. P2 used them as regressors and warned against a full set of them next to an intercept (@pit:ols-dummy-trap).

::: proposition prop:dmx-one-hot-rank (The rank of a one-hot encoding)
Let $E \in \{0, 1\}^{n \times k}$ be a one-hot encoding in which each of the $k$ levels occurs at least once. Then $E$ has rank $k$, and the matrix $[\mathbf{1} \ E]$ with $k + 1$ columns also has rank $k$. If we delete any one column of $E$, the matrix $[\mathbf{1} \ E']$ that remains has rank $k$, so its $k$ columns are independent.
:::

::: proof
For each level $j$ choose an item $i_j$ with $c_{i_j} = j$. Rows $i_1, \ldots, i_k$ of $E$ form the $k \times k$ identity matrix, so $E$ has $k$ independent rows and [[rank-of-matrix|rank]] $k$. The column $\mathbf{1}$ equals $E \mathbf{1}$, a sum of columns of $E$. So $[\mathbf{1} \ E]$ has the same column space as $E$, and its rank is $k$. Its $k + 1$ columns are dependent, with the nonzero vector $(1, -1, \ldots, -1)$ in its null space.

Delete column $j$ of $E$ and call the rest $E'$. The column $e_j$ equals $\mathbf{1} - E' \mathbf{1}$, so the column space of $[\mathbf{1} \ E']$ contains all columns of $E$. It is contained in the column space of $E$, so the two are equal and the rank is $k$. The matrix has $k$ columns, so they are independent.
:::

::: lean prop:dmx-one-hot-rank
:::

A [[design-matrix|design matrix]] for a linear model with an intercept and a categorical variable uses $k - 1$ indicators. The level whose column we drop is the reference level, and the coefficient of another level is the difference between its mean response and that of the reference. The fitted values do not depend on which level we drop, because the column space is the same. @exr:dmx-one-hot-rank asks for the rank when there are two categorical variables.

Some methods want the full matrix $E$. A distance between items does not have an intercept, so it uses all $k$ columns. If we drop one column, items at the reference level sit at distance 1 from all others, and items at two other levels sit at distance $\sqrt 2$ from each other. The dropped level then looks nearer to every other level.

## The year and the island of a penguin

The year of a penguin is a number, 2007, 2008 or 2009. As a numerical column in a linear model it gives one coefficient, the change in the response for each year. As a categorical column it gives two indicators and allows any three means. The mean body masses of the three years are 4124.5, 4266.7 and 4210.3 g. These three means do not lie on a line. A numerical year forces a straight trend through them, and a categorical year fits them exactly.

The choice depends on the question. Three years of field work do not say that a penguin of 2010 would be heavier, and the data cannot tell a trend from three separate seasons. So we treat the year as categorical. The island has no order at all, so it must be categorical. The mean masses on the three islands are 4716.0 g on Biscoe, 3712.9 g on Dream and 3706.4 g on Torgersen. All Gentoo penguins live on Biscoe, so the island and the species are confounded. Of the 167 birds on Biscoe, 123 are Gentoo and 44 are Adelie.

An ordinal variable can go either way. The wine grades 3 to 8 occur 10, 53, 681, 638, 199 and 18 times. As a number, the grade enters a regression with one slope. As a category it gives five indicators, and the rare grades 3 and 8 get coefficients that rest on few wines. Chapter 4 predicts the grade as a number.

::: check chk:dmx-variables
1. Write the one-hot encoding of the levels a, b, a, c, b.
2. A model has an intercept, the island as three indicators and the flipper length. Why do the normal equations have more than one solution?
3. Is the month of a measurement numerical, ordinal or categorical? Give a reason for each choice.
:::
