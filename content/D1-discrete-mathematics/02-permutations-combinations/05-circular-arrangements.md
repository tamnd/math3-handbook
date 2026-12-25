---
title: Circular arrangements
---

Five friends sit at a round table. If two seatings differ only by a turn of the whole table, each person has the same left and right neighbour in both, and we count them as the same seating. This section counts such arrangements by a division rule, and then shows where that rule stops working.

## The division rule

The earlier sections divided by $k!$ for subsets and by $k_1! \cdots k_m!$ for anagrams. Both times a set of easy objects fell into classes of the same size. The rule below states this once.

::: proposition prop:sel-division-rule (The division rule)
Let $X$ be a finite set, and let $\sim$ be an [[equivalence-relation|equivalence relation]] on $X$ whose [[equivalence-class|equivalence classes]] all have exactly $d \ge 1$ elements. Then the number of classes is $\lvert X \rvert / d$.
:::

::: proof
Let $Y$ be the set of classes, and let $R \subseteq X \times Y$ hold the pairs $(x, C)$ with $x \in C$. Each $x$ lies in exactly one class, so $\lvert R \rvert = \lvert X \rvert$. Each class $C$ has $d$ elements, so $\lvert R \rvert = d \lvert Y \rvert$ by @thm:double-counting. Hence $\lvert Y \rvert = \lvert X \rvert / d$.
:::

::: lean prop:sel-division-rule
:::

For subsets, $X$ is the set of $k$-arrangements and two arrangements are equivalent when they have the same letters; each class has $k!$ elements. For BOOK, $X$ is the set of 24 marked arrangements, and each class has 2. The hard part in each use is the proof that all classes have the same size.

## Seatings at a round table

Number the seats of a round table $0, 1, \dots, n - 1$ in clockwise order. A seating of $n$ people is a bijection from the people to the seats, so there are $n!$ seatings. Turning the table by one place moves the person in seat $i$ to seat $i + 1$, and the person in seat $n - 1$ to seat 0. Two seatings are equivalent when some number of turns takes one to the other. This is an equivalence relation: zero turns show that it is reflexive, $n - r$ turns undo $r$ turns, and turns add up. @fig:round-table shows the four turns of one seating of 4 people.

::: figure fig:round-table {fig=d1-round-table width=0.9}
The four turns of one seating of A, B, C, D at a round table. As lines they are the four different words ABCD, BCDA, CDAB, DABC, but at the table each person has the same neighbours in all four. So the $4! = 24$ seatings fall into $24 / 4 = 6$ round seatings.
:::

::: proposition prop:sel-round-table (Round tables)
The $n \ge 1$ people can sit at a round table in $(n - 1)!$ ways, when two seatings that differ by a turn count as the same.
:::

::: proof
Fix a seating $s$. Its $n$ turns by $0, 1, \dots, n - 1$ places are different seatings, since they put a fixed person in $n$ different seats. Turning $n$ times is the same as not turning, so there are no other turns, and the class of $s$ has exactly $n$ elements. By @prop:sel-division-rule there are $n! / n = (n - 1)!$ classes.
:::

::: lean prop:sel-round-table
:::

A second proof seats a fixed person first. Since turns do not matter, we may turn the table so that this person sits in seat 0. The other $n - 1$ people fill the other seats in $(n - 1)!$ ways, and different fillings are not turns of each other.

::: example ex:sel-dinner (A dinner table)
Six guests sit at a round table in $5! = 120$ ways. If seatings that are mirror images also count as the same, since each person then has the same two neighbours, each class doubles in size. For $n \ge 3$ a seating and its mirror image are never turns of each other, so there are $120 / 2 = 60$ seatings. If two of the guests must sit together, glue them into one block: 5 blocks sit in $4! = 24$ ways, and the two people in the block can swap, for $48$ seatings.
:::

## Necklaces: where division fails

A necklace with $n$ beads, each of one of $k$ colours, is a word of length $n$ over the $k$ colours, read around a circle. Two words give the same necklace when a turn takes one to the other. For example 0011, 0110, 1100 and 1001 are one necklace with two black and two white beads next to each other. There are $k^n$ words, so a division rule would give $k^n / n$ necklaces. @fig:necklace-rotations tests this guess for $n = 4$ and $k = 2$.

::: figure fig:necklace-rotations {fig=d1-necklace-rotations width=0.95}
The 16 words of length 4 over two colours, grouped into necklaces. The six classes have sizes 1, 4, 4, 2, 4 and 1, so $16 / 4$ is not the number of necklaces, which is 6.
:::

For $n = 4$ and $k = 2$ the guess is $16 / 4 = 4$, but the figure shows 6 necklaces. The word 0000 is the same after each turn, so its class has 1 element. The word 0101 comes back after 2 turns, so its class has 2 elements. The classes do not have the same size, and the hypothesis of @prop:sel-division-rule fails. A count of necklaces must handle the words that a turn fixes. @exr:sel-burnside proves a formula that does this, Burnside's lemma, by double counting the pairs (turn, fixed word).

::: pitfall pit:sel-symmetric-objects (Objects with symmetry)
The division rule needs each class to have the same size. Seatings of $n$ different people have this property, since no turn other than zero fixes a seating. Necklaces with repeated colours do not, since a turn can fix a word. When the objects can repeat, check whether some of them have a symmetry before you divide.
:::

::: check chk:sel-circular
1. In how many ways can 8 people sit at a round table, turns counting as the same?
2. Why does the proof of @prop:sel-round-table fail for the words of length 4 over two colours?
3. List the necklaces with 3 beads in 2 colours. How many are there?
:::
