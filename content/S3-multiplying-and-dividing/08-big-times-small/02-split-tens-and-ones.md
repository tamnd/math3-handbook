---
title: Split into tens and ones
---

Each bus has 32 seats: 3 tens and 2 ones. @fig:bts-split shows the 3 buses as 3 rows of base ten blocks. The rods of the 3 rows make $3 \times 30 = 90$. The ones of the 3 rows make $3 \times 2 = 6$. So $3 \times 32 = 90 + 6 = 96$.

::: figure fig:bts-split {fig=s3-bts-split width=0.75}
$3 \times 32$: 3 rows of 3 rods and 2 ones. The rods make 90 and the ones make 6.
:::

::: proposition prop:bts-split (Multiply each part)
To multiply a number with tens and ones by a small number, multiply the tens, multiply the ones, and add the two products. For example, $3 \times 32 = 3 \times 30 + 3 \times 2 = 90 + 6 = 96$.
:::

::: proof (Why it works)
Each group of 32 is a group of 30 and a group of 2. So 3 groups of 32 are 3 groups of 30 and 3 groups of 2. Count all the rods, then all the ones, and add.
:::

::: example ex:bts-legs-of-ants (Legs of ants)
An ant has 6 legs. How many legs do 14 ants have? Turn it around: $6 \times 14 = 6 \times 10 + 6 \times 4 = 60 + 24 = 84$. So 14 ants have 84 legs.
:::

::: pitfall pit:bts-only-tens (Multiply the ones too)
Ben writes $3 \times 32 = 90 + 2 = 92$. He multiplied the tens but not the ones. Each bus has 2 more seats, so 3 buses have $3 \times 2 = 6$ more, not 2.
:::

::: check chk:bts-split
1. Find $2 \times 34$ by splitting 34 into tens and ones.
2. Find $4 \times 21$ and $3 \times 13$.
3. A week has 7 days. How many days are in 12 weeks?
:::
