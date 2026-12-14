---
title: Collecting like terms
---

The tiles of @fig:lik-opening are a way to see an expression. We use them in the whole chapter, so we give them a name.

::: definition def:lik-tiles (Algebra tiles) {lean="none: a picture for expressions, not a statement"}
**Algebra tiles** are flat pieces that stand for the terms of an expression. A small square stands for $1$. A long tile stands for $x$: its length is not a whole number of small squares, because $x$ can be any number. A large square stands for $x^2$. A white tile with a dashed edge stands for the opposite of the coloured tile of the same shape.
:::

@fig:lik-tile-set shows each kind of tile. An **algebra tile** is a picture of a number. You can lay tiles on a table, draw them, or cut them from card.

::: figure fig:lik-tile-set {fig=s11-lik-tile-set width=0.8}
The six kinds of algebra tiles. The coloured tiles are $1$, $x$ and $x^2$; each white dashed tile is the opposite of the coloured tile of the same shape.
:::

## Put the same kinds together

Lay out the tiles of $2x + 3$ and of $3x + 1$, as in @fig:lik-collect. Then put the long tiles together and the small squares together. There are $5$ long tiles and $4$ small squares, so $2x + 3 + 3x + 1 = 5x + 4$.

::: figure fig:lik-collect {fig=s11-lik-collect width=0.9}
The tiles of $2x + 3$ and $3x + 1$, sorted by shape: five $x$ tiles and four unit tiles, so the sum is $5x + 4$.
:::

The terms $2x$ and $3x$ could go together because they are of the same kind. The terms $3$ and $1$ are of the same kind too.

::: definition def:lik-like-terms (Like terms) {lean="none: a word of school algebra; Lean collects terms with ring_nf"}
Two terms are **like terms** when they have the same letters with the same powers. Only their coefficients can differ. Constant terms are like terms of each other.
:::

::: example ex:lik-like (Like or not)
- $3x$ and $-5x$ are like terms.
- $4ab$ and $ba$ are like terms, because $ba = ab$.
- $7$ and $-2$ are like terms: both are constant terms.
- $2x$ and $2x^2$ are not like terms: the powers of $x$ differ.
- $3x$ and $3y$ are not like terms: the letters differ.
:::

To collect like terms is to add them into one term. Count the tiles: two $x$ tiles and three $x$ tiles make five $x$ tiles. So you add the coefficients and keep the letter: $2x + 3x = 5x$. In words, $x + x$ and then $x + x + x$ is $x + x + x + x + x$, which is $5x$ for every number $x$. @fig:lik-value-table checks some numbers.

::: figure fig:lik-value-table {fig=s11-lik-value-table width=0.65}
The table of values of $2x + 3x$ and of $5x$. In each column the two values are equal, as the count of the tiles says.
:::

## Zero pairs

A coloured tile and a white tile of the same shape make $x + (-x) = 0$ or $1 + (-1) = 0$. We call them a zero pair. You can take a zero pair away, or put one in, and the value does not change.

::: example ex:lik-zero-pairs (Collect with negative terms)
Collect the like terms of $3x + 2 - x - 5$.

Step 1. Read it as a sum: $3x + 2 + (-x) + (-5)$.

Step 2. Lay out the tiles: three $x$ tiles, one $-x$ tile, two unit tiles and five $-1$ tiles, as in @fig:lik-zero-pairs.

Step 3. Loop the zero pairs: one pair of $x$ and $-x$, two pairs of $1$ and $-1$.

Step 4. Count what is left: two $x$ tiles and three $-1$ tiles.

So $3x + 2 - x - 5 = 2x - 3$. With the coefficients: $3 - 1 = 2$ and $2 - 5 = -3$.
:::

::: figure fig:lik-zero-pairs {fig=s11-lik-zero-pairs width=0.6}
The tiles of $3x + 2 - x - 5$. Each loop holds a zero pair. After the loops are taken away, two $x$ tiles and three $-1$ tiles are left: $2x - 3$.
:::

Terms that are not like terms stay apart. The expression $2x + 3y$ is as short as it can be: an $x$ tile and a $y$ tile are different shapes, and no tile stands for their sum.

::: pitfall pit:lik-5xy (2x + 3y is not 5xy)
You cannot add unlike terms. For $x = 2$ and $y = 1$ the value of $2x + 3y$ is $4 + 3 = 7$, but $5xy$ is $5 \cdot 2 \cdot 1 = 10$. One pair of numbers where the values differ is enough to show that the two expressions are not the same.
:::

::: pitfall pit:lik-x-plus-x (x + x is 2x, not x squared)
Adding $x$ to $x$ gives two of them, $2x$. Multiplying $x$ by $x$ gives $x^2$. @fig:lik-x-plus-x shows that these are different shapes, and for $x = 3$ the values $6$ and $9$ differ.
:::

::: figure fig:lik-x-plus-x {fig=s11-lik-x-plus-x width=0.5}
Two $x$ tiles side by side make $2x$. The square $x^2$ is a different shape and, for most numbers, a different value: for $x = 3$ they are $6$ and $9$.
:::

::: check chk:lik-collect
1. Collect the like terms: $4a + 7 + 2a - 3$.
2. Collect the like terms: $5x - 8x + 1$.
3. Can you collect $3m + 3n$? Why or why not?
4. Is $y + y + y$ equal to $3y$ or to $y^3$?
:::
