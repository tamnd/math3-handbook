---
title: "Make a list"
---

Before we count with a rule, we count with a list. A list shows what we count, and it lets us test a rule on a small case. But a list helps only if it is complete and has no repeats. A list in a fixed order gives both.

## Lists in order

Mai has the digits 1, 2 and 3 on three cards. She puts two cards side by side to make a number with two digits. Which numbers can she make?

A list in a random order, such as 21, 13, 32, 12, 31, is hard to check. Is a number missing? Did we write a number twice? Put the list in order instead. First take the numbers that start with 1, then those that start with 2, then those that start with 3:
$$ 12, \ 13, \qquad 21, \ 23, \qquad 31, \ 32. $$
Each group has 2 numbers, because after the first card two cards are left. Now we see that 23 was missing from the first list, and that there are 6 numbers.

This order is the order of a dictionary. We compare the first symbols first, and only when they are equal we compare the second symbols. A list in dictionary order shows its structure: here it has 3 groups of 2.

::: example ex:mpr-outfits (Shirts and trousers)
Leo has 4 shirts, white, blue, green and red, and 3 pairs of trousers, black, grey and brown. An outfit is one shirt and one pair of trousers. A table lists the outfits, with a row for each shirt and a column for each pair of trousers:

| | black | grey | brown |
| --- | --- | --- | --- |
| white | white, black | white, grey | white, brown |
| blue | blue, black | blue, grey | blue, brown |
| green | green, black | green, grey | green, brown |
| red | red, black | red, grey | red, brown |

Each outfit is in exactly one cell, and each cell is one outfit. The table has 4 rows of 3 cells, so there are 12 outfits.
:::

## Trees

A table has room for two choices. For three or more choices we draw a tree, as in S13. Each level of the tree is one choice, and each path from the root to a leaf is one outcome. The meals of @fig:mpr-opening are a tree with three levels.

A tree also works when the later choices depend on the earlier ones. In Mai's numbers, the second card depends on the first card. After 1 the branches are 2 and 3, after 2 they are 1 and 3, and after 3 they are 1 and 2. The names of the branches change, but their number is always 2.

::: example ex:mpr-games (A match of three games)
Anna and Ben play games until one of them wins two games. No game is a draw. Which results can the match have?

Write A when Anna wins a game and B when Ben wins it. After AA or BB the match is over. After AB or BA there is a third game. The tree gives the list
$$ \text{AA}, \ \text{ABA}, \ \text{ABB}, \ \text{BAA}, \ \text{BAB}, \ \text{BB}. $$
There are 6 results. Here the tree does not have the same number of branches everywhere, so the count is not a simple product. A list is the safe way.
:::

::: pitfall pit:mpr-random-list (A list with no order)
Tom lists the numbers of two different digits from 1, 2, 3 and 4: "12, 21, 34, 43, 13, 31, 24, 42, 14, 41." He finds 10. He forgot 23 and 32. In dictionary order the list has 4 groups, one for each first digit, and each group has 3 numbers. So there are 12 numbers, and a missing group member is easy to see.
:::

::: check chk:mpr-lists
1. List in dictionary order all the numbers of two different digits from 5, 6, 7 and 8. How many are there?
2. A coin is tossed three times. List the results, such as HTH, in dictionary order with H before T.
3. In @ex:mpr-games, the match ends when one player wins three games. How many results end after exactly three games?
:::
