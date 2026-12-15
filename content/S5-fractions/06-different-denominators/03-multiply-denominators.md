---
title: Multiply the denominators
---

Now back to the ribbons of Lan and Kim: $\frac{1}{2} + \frac{1}{3}$. Here 3 is not a multiple of 2, so we cannot cut halves into thirds. We cannot cut thirds into halves either. We need a third size of part that fits into both. The area model finds it for us.

## Cut one square two ways

Draw a square, the whole. Cut it with one line from top to bottom into 2 equal columns. Shade the left column: that is $\frac{1}{2}$. Now cut the same square with lines across into 3 equal rows. The cuts make $2 \times 3 = 6$ equal cells, so each cell is $\frac{1}{6}$ of the square. Look at @fig:common-area-halves-thirds.

::: figure fig:common-area-halves-thirds {fig=s5-common-area-halves-thirds width=0.95}
(a) The half is the left column, 3 of the 6 cells. (b) The third is the top row, 2 of the 6 cells. (c) Together: 3 sixths and 2 sixths make 5 sixths.
:::

The shaded half covers 3 cells, so $\frac{1}{2} = \frac{3}{6}$. The top row is one third of the square, and it covers 2 cells, so $\frac{1}{3} = \frac{2}{6}$. Now both fractions are in sixths, and we can count:

$$\frac{1}{2} + \frac{1}{3} = \frac{3}{6} + \frac{2}{6} = \frac{5}{6}$$

The ribbon of Lan and Kim is $\frac{5}{6}$ m long. This is more than $\frac{1}{2}$ m, as it must be. The sixths are a [[common-denominator]] of halves and thirds: both halves and thirds can be cut into sixths.

## Why the product always works

In Chapter 4 you used the same square to compare two fractions. It works for any two denominators. Cut the square into columns for the first denominator and into rows for the second. The cells are the parts of the new size. Their number is the product of the two denominators. Each column holds as many cells as there are rows, so the first fraction is a whole number of cells. Each row holds as many cells as there are columns, so the second fraction is a whole number of cells too.

::: example ex:common-two-thirds-quarter (Two thirds and one quarter)
Find $\frac{2}{3} + \frac{1}{4}$. Cut a square into 3 columns and 4 rows. There are $3 \times 4 = 12$ cells, so each cell is a twelfth. In @fig:common-area-proof (a), 2 of the 3 columns are shaded. Each column has 4 cells, so $\frac{2}{3} = \frac{2 \times 4}{3 \times 4} = \frac{8}{12}$. In (b), 1 of the 4 rows is hatched. Each row has 3 cells, so $\frac{1}{4} = \frac{1 \times 3}{4 \times 3} = \frac{3}{12}$. Then $\frac{8}{12} + \frac{3}{12} = \frac{11}{12}$.
:::

::: figure fig:common-area-proof {fig=s5-common-area-proof width=0.95}
(a) A square in 3 columns and 4 rows, with 2 columns shaded: $\frac{2}{3} = \frac{8}{12}$. (b) The same square with 1 row hatched: $\frac{1}{4} = \frac{3}{12}$. (c) Together: 8 twelfths and 3 twelfths make 11 twelfths.
:::

::: proposition prop:common-add-unlike (Add with the product of the denominators)
Let $\frac{a}{b}$ and $\frac{c}{d}$ be two fractions. Then
$$\frac{a}{b} + \frac{c}{d} = \frac{a \times d + c \times b}{b \times d}$$
For example, $\frac{2}{3} + \frac{1}{4} = \frac{2 \times 4 + 1 \times 3}{3 \times 4} = \frac{11}{12}$.
:::

::: proof (Why it works)
Cut a square into $b$ columns and $d$ rows, as in @fig:common-area-proof. There are $b \times d$ equal cells, so each cell is $\frac{1}{b \times d}$ of the square. The fraction $\frac{a}{b}$ is $a$ columns. Each column has $d$ cells, so $\frac{a}{b}$ is $a \times d$ cells. The fraction $\frac{c}{d}$ is $c$ rows. Each row has $b$ cells, so $\frac{c}{d}$ is $c \times b$ cells. Now both fractions are counted in cells of one size. Together they are $a \times d + c \times b$ cells, and each cell is $\frac{1}{b \times d}$. This is the fraction in the proposition.
:::

You do not need to learn the formula by heart. Remember the square: columns for one fraction, rows for the other, and count the cells.

::: example ex:common-half-fifth (A half and a fifth)
Find $\frac{1}{2} + \frac{1}{5}$. The product of the denominators is $2 \times 5 = 10$. So we count in tenths: $\frac{1}{2} = \frac{5}{10}$ and $\frac{1}{5} = \frac{2}{10}$. The sum is $\frac{7}{10}$. With the formula: $\frac{1 \times 5 + 1 \times 2}{2 \times 5} = \frac{7}{10}$.
:::

::: example ex:common-more-than-one (A sum more than one)
Find $\frac{1}{2} + \frac{2}{3}$. We count in sixths: $\frac{1}{2} = \frac{3}{6}$ and $\frac{2}{3} = \frac{4}{6}$. The sum is $\frac{7}{6}$. This is one whole, $\frac{6}{6}$, and one sixth more. In the first section we saw that this sum must be more than 1, and it is. In Chapter 7 you learn to write $\frac{7}{6}$ as $1\frac{1}{6}$.
:::

::: pitfall pit:common-cells-not-columns (Count cells, not columns)
In $\frac{1}{2} + \frac{1}{3}$, the half is 1 column and the third is 1 row. Do not say that the sum is "2 strips". Columns and rows are not the same size. Count the cells: 3 cells and 2 cells, so 5 cells of 6.
:::

::: check chk:multiply-denominators
1. Draw a square to find $\frac{1}{3} + \frac{1}{5}$. How many cells does it have? What is the sum?
2. Use the formula to find $\frac{3}{4} + \frac{1}{5}$.
3. Find $\frac{2}{5} + \frac{1}{3}$. Is the sum less than 1?
:::
