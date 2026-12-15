---
title: Bigger numbers
---

The first number can have three digits, four digits or more. The long multiplication still has one row for each digit of the second number. Only the rows are longer.

## Three digits times two digits

A box holds 128 crayons. How many crayons are in 34 boxes? We need $128 \times 34$. First look at the grid in @fig:s4-lmul-grid-six. Cut 128 into 100, 20 and 8, and cut 34 into 30 and 4. The grid has six parts.

::: figure fig:s4-lmul-grid-six {fig=s4-lmul-grid-six width=1}
The grid for $128 \times 34$. It is not to scale. The row of 30 holds $3000 + 600 + 240 = 3840$. The row of 4 holds $400 + 80 + 32 = 512$. The product is $3840 + 512 = 4352$.
:::

The row of 4 is $128 \times 4 = 512$. The row of 30 is $128 \times 30 = 3840$. These are the two rows of the long multiplication.

1. *Multiply by the ones.* $8 \times 4 = 32$, so write 2 and carry 3. Then $2 \times 4 = 8$, and $8 + 3 = 11$, so write 1 and carry 1. Then $1 \times 4 = 4$, and $4 + 1 = 5$. The first row is 512.
2. *Write the 0* in the ones of the second row.
3. *Multiply by the tens.* $128 \times 3 = 384$. The second row is 3840.
4. *Add the rows.* $512 + 3840 = 4352$.

So 34 boxes hold 4352 crayons.

::: proposition prop:lmul-any-length (Any number of digits on top)
Multiply a number with any number of digits by a number with two digits. The first row is the number times the ones digit. The second row is the number times the tens digit, with a 0 in the ones place. The product is the sum of the two rows.
:::

::: proof (Why it works)
Cut the second number into its tens and its ones, but do not cut the first number. The grid then has two rows, as in @fig:s4-lmul-grid-six: one row for the ones and one row for the tens. Each row is the first number times one part of the second number. The row for the tens is made of tens, so its ones digit is 0. The two rows make the whole grid, so their sum is the product.
:::

## Four digits times two digits

The steps are the same for four digits. Each row is one digit longer.

::: example ex:lmul-4836x27 (Four digits times two digits)
A printer prints 4836 pages every day. How many pages does it print in 27 days? Find $4836 \times 27$. Look at @fig:s4-lmul-4836x27 (a).

- First row: $4836 \times 7$. Ones: $6 \times 7 = 42$, write 2, carry 4. Tens: $3 \times 7 = 21$, $21 + 4 = 25$, write 5, carry 2. Hundreds: $8 \times 7 = 56$, $56 + 2 = 58$, write 8, carry 5. Thousands: $4 \times 7 = 28$, $28 + 5 = 33$. The first row is $33\,852$.
- Second row: write 0. Then $4836 \times 2 = 9672$. The second row is $96\,720$.
- Add: $33\,852 + 96\,720 = 130\,572$.

So the printer prints $130\,572$ pages in 27 days.
:::

::: figure fig:s4-lmul-4836x27 {fig=s4-lmul-4836x27 width=0.85}
Two long multiplications. (a) $4836 \times 27$: the rows are $33\,852$ and $96\,720$, and the product is $130\,572$. (b) $305 \times 42$: the rows are 610 and $12\,200$, and the product is $12\,810$. The zeros that hold a place are marked.
:::

::: example ex:lmul-305x42 (A 0 inside the top number)
Find $305 \times 42$. Look at @fig:s4-lmul-4836x27 (b). First row: $305 \times 2 = 610$. Second row: write 0, then $305 \times 4 = 1220$, so the row is $12\,200$. Add: $610 + 12\,200 = 12\,810$. The 0 of 305 gives a 0 in each row: there are no tens to multiply.
:::

::: pitfall pit:lmul-lost-zero (Keep the 0 of the top number)
Ben finds $305 \times 2 = 61$. He skipped the 0 tens of 305. But 305 is 3 hundreds and 5 ones, so $305 \times 2$ is 6 hundreds and 10 ones, which is 610. In columns, the 0 tens give 0 tens, and you write the 0. A short check finds this error: $305 \times 2$ is more than $300 \times 2 = 600$, so 61 is far too small.
:::

::: check chk:lmul-bigger
1. Find $216 \times 34$ by long multiplication. Draw the grid with six parts too.
2. Find $1205 \times 23$.
3. A box holds 144 pencils. How many pencils are in 36 boxes?
:::
