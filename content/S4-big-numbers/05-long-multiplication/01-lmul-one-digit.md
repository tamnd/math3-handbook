---
title: A big number times a one-digit number
---

In S3 you found $4 \times 23$ with a grid. You cut 23 into 20 and 3, you multiplied each part by 4, and you added the parts: $80 + 12 = 92$. The same idea works for numbers with three and four digits. There are more parts, but each part is easy.

## Cut the number into its places

A shop packs 246 pencils in a box. How many pencils are in 3 boxes? We need $3 \times 246$.

The number 246 is 2 hundreds, 4 tens and 6 ones, so $246 = 200 + 40 + 6$. Draw a grid with one part for each place, as in @fig:s4-lmul-grid-three (a). Then multiply each part by 3.

- 3 times 2 hundreds is 6 hundreds: $3 \times 200 = 600$.
- 3 times 4 tens is 12 tens: $3 \times 40 = 120$.
- 3 times 6 ones is 18 ones: $3 \times 6 = 18$.

Add the parts: $600 + 120 + 18 = 738$. So 3 boxes hold 738 pencils.

::: figure fig:s4-lmul-grid-three {fig=s4-lmul-grid-three width=1}
$3 \times 246$ two ways. (a) The grid has one part for each place of 246. The parts hold 600, 120 and 18. (b) The same product in columns. The small digits are the tens and hundreds that we carry.
:::

## The same steps in columns

In columns, we do the same steps in a short form, and we start with the ones. Look at @fig:s4-lmul-grid-three (b).

1. *Ones.* $3 \times 6 = 18$. That is 1 ten and 8 ones. Write 8 in the ones column, and carry the 1 ten: write a small 1 over the tens column.
2. *Tens.* $3 \times 4 = 12$ tens, and the 1 ten that we carried makes 13 tens. That is 1 hundred and 3 tens. Write 3 in the tens column, and carry the 1 hundred.
3. *Hundreds.* $3 \times 2 = 6$ hundreds, and the 1 hundred that we carried makes 7 hundreds. Write 7.

The answer is 738, the same as with the grid. The carries hold the same numbers as the grid: the 18 of the grid gives 8 ones and 1 ten, and the 120 gives 2 tens and 1 hundred.

::: proposition prop:lmul-one-digit (Multiply each place)
To multiply a number by a one-digit number, multiply each place of the number, and add the parts. In columns, start with the ones. In each column, multiply, then add the carry. Write the ones digit of the result in the column, and carry the rest to the next column on the left.
:::

::: proof (Why it works)
A number is the sum of its places, as $246 = 200 + 40 + 6$. In the grid of @fig:s4-lmul-grid-three, 3 rows of 246 are 3 rows of 200, 3 rows of 40 and 3 rows of 6. So the product is the sum of the three parts. In columns, a part that is 10 or more in its place is too big for one digit. Ten of a place make 1 of the next place, so we carry them to the left. No part is lost, and no part is counted twice.
:::

## Four digits

The steps do not change when the number has four digits. There is one more place, the thousands.

::: example ex:lmul-1475 (A carry in three places)
Find $6 \times 1475$. Look at @fig:s4-lmul-col-four (a).

- Ones: $6 \times 5 = 30$. Write 0, and carry 3 tens.
- Tens: $6 \times 7 = 42$, and $42 + 3 = 45$. Write 5, and carry 4 hundreds.
- Hundreds: $6 \times 4 = 24$, and $24 + 4 = 28$. Write 8, and carry 2 thousands.
- Thousands: $6 \times 1 = 6$, and $6 + 2 = 8$. Write 8.

So $6 \times 1475 = 8850$.
:::

::: figure fig:s4-lmul-col-four {fig=s4-lmul-col-four width=0.85}
Two products in columns. (a) $6 \times 1475 = 8850$, with a carry in three places. (b) $4 \times 307 = 1228$. The 0 tens of 307 give 0 tens, and the 2 tens that we carry are all the tens.
:::

::: example ex:lmul-307 (A 0 in the top number)
Find $4 \times 307$. Look at @fig:s4-lmul-col-four (b).

- Ones: $4 \times 7 = 28$. Write 8, and carry 2 tens.
- Tens: $4 \times 0 = 0$, and $0 + 2 = 2$. Write 2. There is nothing to carry.
- Hundreds: $4 \times 3 = 12$. Write 12.

So $4 \times 307 = 1228$. Check with the places: $4 \times 300 = 1200$ and $4 \times 7 = 28$, and $1200 + 28 = 1228$.
:::

::: pitfall pit:lmul-lost-carry (A 0 does not lose the carry)
Ben finds $4 \times 307 = 1208$. In the tens, he says "4 times 0 is 0", and he writes 0. But he forgot the 2 tens that he carried from $4 \times 7 = 28$. Multiply first, and then always add the carry: $0 + 2 = 2$. Another error is to add the carry first: $0 + 2 = 2$, then $4 \times 2 = 8$. The carry is already a product, so add it after you multiply.
:::

::: check chk:lmul-one-digit
1. Find $5 \times 342$ with a grid and in columns.
2. Find $7 \times 1268$ in columns. Write the carries.
3. Ben finds $4 \times 509 = 2006$. Find his error, and find the right answer.
:::
