---
title: Long multiplication in columns
---

A grid shows why a product works. But for big numbers it takes much space. Long multiplication writes the same partial products in a short form, in columns, as Ben tried to do.

## Two rows

Cut only the second number. For $46 \times 25$, cut 25 into 20 and 5, and do not cut 46. Then the grid has two rows, as in @fig:s4-lmul-46x25 (a). The bottom row is 5 rows of 46, which is $46 \times 5 = 230$. The top row is 20 rows of 46, which is $46 \times 20 = 920$. These are the two rows that you added at the end of the last section.

::: figure fig:s4-lmul-46x25 {fig=s4-lmul-46x25 width=0.85}
$46 \times 25$ in two rows. (a) The grid cut across only: 20 rows of 46 hold 920, and 5 rows of 46 hold 230. (b) The long multiplication. The first row is $46 \times 5 = 230$. The second row is $46 \times 20 = 920$, and its 0 holds the place of the ones.
:::

**Long multiplication** is a way to multiply on paper in columns. Write one row for each digit of the second number, and then add the rows. Look at @fig:s4-lmul-46x25 (b). These are the steps.

1. *Multiply by the ones.* $46 \times 5 = 230$. Write 230 in the first row, with the carries as in the first section.
2. *Write the 0.* The 2 of 25 is 2 tens. A number times tens gives tens, so it has no ones. Write 0 in the ones column of the second row.
3. *Multiply by the tens.* $46 \times 2 = 92$. Write 92 to the left of the 0. The second row is 920, which is $46 \times 20$.
4. *Add the rows.* $230 + 920 = 1150$.

So $46 \times 25 = 1150$, and each row of the long multiplication is a part of the grid.

::: proposition prop:lmul-rows (The rows of a long multiplication)
In a long multiplication by a number with two digits, the first row is the first number times the ones digit. The second row is the first number times the tens digit, written as tens: it ends in 0. The product is the sum of the two rows.
:::

::: proof (Why it works)
The second number is its tens and its ones, as $25 = 20 + 5$. So the grid cuts into two rows, as in @fig:s4-lmul-46x25 (a), and the product is the sum of the two rows. The second row is $46 \times 20$. In Chapter 4 you saw that $46 \times 20$ is $46 \times 2$ tens, which is 92 tens. And 92 tens is 920: each digit of 92 moves one place to the left, and a 0 fills the ones place.
:::

::: example ex:lmul-24x15 (Long multiplication of 24 by 15)
Find $24 \times 15$. Multiply by the ones: $24 \times 5 = 120$. Write the 0 in the ones of the second row. Multiply by the tens: $24 \times 1 = 24$, so the second row is 240. Add: $120 + 240 = 360$. This is the answer of the rectangle in @fig:s4-lmul-rect.
:::

::: example ex:lmul-37x46 (Carries in both rows)
Find $37 \times 46$. First row: $37 \times 6$. Ones: $7 \times 6 = 42$, write 2, carry 4. Tens: $3 \times 6 = 18$, and $18 + 4 = 22$. The first row is 222. Second row: write 0. Then $37 \times 4$: ones $7 \times 4 = 28$, write 8, carry 2; tens $3 \times 4 = 12$, and $12 + 2 = 14$. The second row is 1480. Add: $222 + 1480 = 1702$. Cross out the carries of the first row before you start the second row, so that you do not add them twice.
:::

## Ben's error

Now look at Ben's work at the start of the chapter. He wrote 230 in the first row and 92 in the second row, as in @fig:s4-lmul-ben-error (a).

::: figure fig:s4-lmul-ben-error {fig=s4-lmul-ben-error width=0.85}
Ben's error. (a) His second row is 92, so his sum is 322. (b) The floor of 46 by 25 tiles. 92 tiles fill only the 2 dark rows. The second row of the work must count 20 rows of 46, which is 920.
:::

::: pitfall pit:lmul-missing-zero (The second row is tens)
Ben wrote $46 \times 2 = 92$ in the second row. But the 2 of 25 is 2 tens, so the second row must be $46 \times 20 = 920$. In @fig:s4-lmul-ben-error (b), 92 tiles fill only 2 rows of the floor, but the second row must count 20 rows. With 920, the sum is $230 + 920 = 1150$. Before you write a second row, ask: "What is this digit worth?" Then write the 0 first.
:::

::: check chk:lmul-columns
1. Find $34 \times 23$ by long multiplication. Say what each row is.
2. Find $58 \times 46$ by long multiplication.
3. Kim finds $63 \times 32$. Her rows are 126 and 189, and her sum is 315. Find her error, and find the right answer.
:::
