---
title: "Choices in several steps"
---

Many counts need combinations together with the multiplication principle and the addition principle of Chapter 1. Split the choice into steps. In each step, apply the test of @sec:cmb-order.

## Choices from two groups

::: example ex:cmb-women-men (A committee from two groups)
A club has 6 women and 4 men. A committee of 4 members has exactly 2 women and 2 men. How many such committees are there?

Choose the women first: $\binom{6}{2} = 15$ ways. For each choice of the women, choose the men: $\binom{4}{2} = 6$ ways. By @thm:mpr-product there are $15 \cdot 6 = 90$ committees.
:::

::: example ex:cmb-full-house (A full house)
A full house is a hand of 5 cards with three cards of one rank and two cards of another rank, such as three kings and two sevens. A pack has 13 ranks with 4 cards of each rank. How many hands are full houses?

Choose the rank of the three cards: 13 ways. Choose three of its 4 cards: $\binom{4}{3} = 4$ ways. Choose the rank of the two cards from the 12 other ranks: 12 ways. Choose two of its 4 cards: $\binom{4}{2} = 6$ ways. So there are $13 \cdot 4 \cdot 12 \cdot 6 = 3744$ full houses. The two ranks are chosen in order here, because they have different roles: three kings and two sevens is not the same hand as three sevens and two kings.
:::

## A committee with a chair

::: example ex:cmb-chair (Count in two orders)
A club of 10 members chooses a committee of 4 members, and one of the 4 is the chair. In how many ways can it do this?

First way: choose the committee, $\binom{10}{4} = 210$ ways, and then the chair from its 4 members. This gives $210 \cdot 4 = 840$. Second way: choose the chair from all 10 members, and then the 3 other members from the 9 other people, $\binom{9}{3} = 84$ ways. This gives $10 \cdot 84 = 840$. The two ways count the same objects, so they must agree.
:::

The two ways of @ex:cmb-chair give an identity for all $n$ and $k$.

::: proposition prop:cmb-chair (Committees with a chair)
Let $1 \le k \le n$. Then
$$ k \binom{n}{k} = n \binom{n - 1}{k - 1}. $$
:::

::: proof
Count the committees of $k$ people from $n$ people with one member as the chair. If we choose the committee first and then its chair, there are $\binom{n}{k} \cdot k$ ways. If we choose the chair first and then the $k - 1$ other members from the $n - 1$ other people, there are $n \cdot \binom{n - 1}{k - 1}$ ways. Both numbers count the same set, so they are equal.
:::

A proof of this kind is a proof by counting in two ways. Chapter 4 uses it again for Pascal's rule.

## Cases

::: example ex:cmb-at-least (At least one woman)
In the club of @ex:cmb-women-men, how many committees of 4 have at least one woman?

Split by the number of women, 1, 2, 3 or 4. These cases do not overlap. By the two principles of Chapter 1 the count is
$$ \binom{6}{1}\binom{4}{3} + \binom{6}{2}\binom{4}{2} + \binom{6}{3}\binom{4}{1} + \binom{6}{4}\binom{4}{0} = 24 + 90 + 80 + 15 = 209. $$
There is a shorter way. All the committees number $\binom{10}{4} = 210$, and only one committee has no woman: the 4 men. So $210 - 1 = 209$. Chapter 6 develops this way of counting (@sec:inx-complement).
:::

::: pitfall pit:cmb-double-count (Choose one, then the rest)
For @ex:cmb-at-least, Rui says: "Choose one woman, 6 ways, to make sure there is a woman. Then choose the 3 other members from the 9 people who are left, $\binom{9}{3} = 84$ ways. So there are $6 \cdot 84 = 504$ committees." Take the committee of the two women Ann and Bea and the two men Cy and Dan. Rui counts it twice: once with Ann as the woman chosen first, and once with Bea. The answer must be 209, which is less than all 210 committees. Check that each object is made in exactly one way.
:::

::: check chk:cmb-mixed
1. A team of 5 has 3 girls from 8 girls and 2 boys from 7 boys. How many teams are there?
2. Ten points lie on a circle. How many segments join two of them? How many triangles have three of them as vertices?
3. A polygon with 12 sides has how many diagonals? A diagonal joins two vertices that are not side by side.
4. Check @prop:cmb-chair for $n = 6$ and $k = 2$.
:::
