---
title: "Sharing equal objects"
---

A mother shares 7 equal apples among her 3 children. A child may get no apple. In how many ways can she share the apples?

The apples are equal, so a share is fixed by the numbers of apples that the children get. For example, 2 apples to the first child, 4 to the second and 1 to the third is one share. We write it $(2, 4, 1)$. The order of the numbers matters, because the children are different people. But this is not a list of different objects, and it is not a subset. We need a new match.

## Stars and bars

Draw the 7 apples as 7 stars in a row. Put 2 bars between the stars to cut the row into 3 parts. The stars before the first bar go to the first child, the stars between the bars to the second child, and the stars after the second bar to the third child. For example,
$$ \star\star \mid \star\star\star\star \mid \star \quad \text{gives} \quad (2, 4, 1), \qquad \star\star\star\star\star\star\star \mid \mid \quad \text{gives} \quad (7, 0, 0). $$
Two bars side by side give a child no apple. Each share gives exactly one row of 7 stars and 2 bars, and each such row gives exactly one share. This method of counting is called **stars and bars**. @fig:cmb-stars shows three such rows.

::: figure fig:cmb-stars {fig=s21-cmb-stars width=0.75}
Three shares of 7 equal apples among 3 children, each as a row of 7 stars and 2 bars. The numbers on the right are the shares of the three children.
:::

A row of 7 stars and 2 bars has 9 places, and it is fixed when we know the 2 places of the bars. So there are $\binom{9}{2} = 36$ shares.

::: theorem thm:cmb-stars (Sharing equal objects)
Let $n \ge 0$ and $k \ge 1$. The number of ways to share $n$ equal objects among $k$ different people, where a person may get no object, is
$$ \binom{n + k - 1}{k - 1}. $$
This is also the number of solutions of $x_1 + x_2 + \dots + x_k = n$ in whole numbers $x_1, \dots, x_k \ge 0$.
:::

::: proof
A share is a list $(x_1, \dots, x_k)$ of whole numbers $x_j \ge 0$ with sum $n$, where $x_j$ is the number of objects of person $j$. So the two counts of the theorem are the same count. Match each share with the row of $x_1$ stars, a bar, $x_2$ stars, a bar, and so on, with $x_k$ stars at the end. The row has $n$ stars and $k - 1$ bars. Conversely, each row of $n$ stars and $k - 1$ bars gives one share: count the stars before the first bar, between the bars, and after the last bar. So the match is one to one. A row has $n + k - 1$ places, and it is fixed by the $k - 1$ places of the bars. By @thm:cmb-formula there are $\binom{n + k - 1}{k - 1}$ rows.
:::

## Each person gets at least one

::: corollary cor:cmb-stars-positive (At least one object each)
Let $1 \le k \le n$. The number of ways to share $n$ equal objects among $k$ different people, so that each person gets at least one object, is $\binom{n - 1}{k - 1}$.
:::

::: proof
First give one object to each person. Then share the other $n - k$ objects freely. Each share of the first kind comes from exactly one share of the $n - k$ objects. By @thm:cmb-stars there are $\binom{(n - k) + k - 1}{k - 1} = \binom{n - 1}{k - 1}$ shares.
:::

For the apples, there are $\binom{6}{2} = 15$ shares in which each child gets at least one apple.

::: example ex:cmb-equation (Solutions of an equation)
How many solutions has $x + y + z = 10$ in whole numbers $x, y, z \ge 0$? By @thm:cmb-stars with $n = 10$ and $k = 3$, there are $\binom{12}{2} = 66$. If $x, y, z \ge 1$, there are $\binom{9}{2} = 36$, by @cor:cmb-stars-positive.
:::

::: example ex:cmb-ice-cream (Ice cream with repeats)
A shop has 4 flavours of ice cream. You buy 6 cups, and two cups may have the same flavour. In how many ways can you choose the cups?

The cups of the same flavour are equal, and the order of the cups does not matter. So a choice is fixed by the numbers of cups of each flavour. These numbers are whole numbers with sum 6. Share 6 cups among the 4 flavours: there are $\binom{6 + 3}{3} = \binom{9}{3} = 84$ ways.
:::

::: pitfall pit:cmb-stars-different (Stars are equal objects)
A grandmother gives 7 different books to her 3 grandchildren. Stars and bars do not count these gifts, because two books cannot change places in a row of equal stars. Here each book chooses one of 3 grandchildren, so there are $3^7 = 2187$ ways, by @thm:mpr-strings. Use stars and bars only when the objects that you share are equal.
:::

::: check chk:cmb-stars
1. In how many ways can 5 equal coins go into 3 different boxes?
2. In how many ways, if each box gets at least one coin?
3. How many solutions has $a + b + c + d = 8$ in whole numbers $a, b, c, d \ge 0$?
4. A bakery has 3 kinds of bread. In how many ways can you buy 10 loaves?
:::
