---
title: Two numbers with two digits
---

Now both numbers have two digits. Kim draws a rectangle of 24 by 15 squares on squared paper. How many squares are in it? The answer is $24 \times 15$, but 15 is not in the times tables. So Kim cuts the rectangle into parts that are easy to count.

## Cut the rectangle into four parts

Kim cuts the side of 24 squares into 20 and 4, and the side of 15 squares into 10 and 5. She draws the cuts along the lines of the squares, as in @fig:s4-lmul-rect. Now the rectangle has four parts, and each part is easy.

::: figure fig:s4-lmul-rect {fig=s4-lmul-rect width=0.85}
A rectangle of 24 by 15 squares, cut after 20 squares across and after 10 squares down. The four parts hold 200, 40, 100 and 20 squares.
:::

- The big part is 20 by 10. It has $20 \times 10 = 200$ squares.
- The part on the right is 4 by 10. It has $4 \times 10 = 40$ squares.
- The part at the bottom is 20 by 5. It has $20 \times 5 = 100$ squares.
- The small part is 4 by 5. It has $4 \times 5 = 20$ squares.

Each square of the rectangle is in one part, and in only one part. So $24 \times 15 = 200 + 40 + 100 + 20 = 360$.

Each of the four numbers 200, 40, 100 and 20 is a **partial product**: the product of one part of the first number and one part of the second number. The whole product is the sum of the partial products.

To find $20 \times 10$, use Chapter 4: 2 tens times 1 ten is 2 hundreds. In the same way, $40 \times 20 = 800$, because $4 \times 2 = 8$ and tens times tens give hundreds.

## A grid that is not to scale

You do not need to draw every square. A grid with four parts is enough, and its parts need not have the right size. For $46 \times 25$, cut 46 into 40 and 6, and 25 into 20 and 5. Write each partial product in its part, as in @fig:s4-lmul-four-parts.

::: figure fig:s4-lmul-four-parts {fig=s4-lmul-four-parts width=0.85}
The grid for $46 \times 25$. It is not to scale. The four partial products are 800, 120, 200 and 30, and their sum is 1150.
:::

So $46 \times 25 = 800 + 120 + 200 + 30 = 1150$. This is the number of tiles on the floor of the hall, and Kim's answer was right.

::: proposition prop:lmul-four-parts (Four partial products)
To multiply two numbers with two digits, cut each number into its tens and its ones. Multiply each part of the first number by each part of the second number. This gives four partial products. The product is their sum.
:::

::: proof (Why it works)
Think of the product as a rectangle of squares, as in @fig:s4-lmul-rect. The two cuts go along the lines of the squares, so they make four smaller rectangles. The number of squares in each small rectangle is a partial product. Every square of the big rectangle is in one small rectangle, and in only one. So the sum of the four partial products is the number of all the squares.
:::

::: example ex:lmul-32x13 (Rows of chairs)
A hall has 13 rows of 32 chairs. How many chairs are there? Cut 32 into 30 and 2, and 13 into 10 and 3. The partial products are $30 \times 10 = 300$, $2 \times 10 = 20$, $30 \times 3 = 90$ and $2 \times 3 = 6$. So $32 \times 13 = 300 + 20 + 90 + 6 = 416$ chairs.
:::

::: example ex:lmul-add-rows (Add one row at a time)
You can add the partial products in any order. Often it helps to add the two parts of each row of the grid first. In @fig:s4-lmul-four-parts, the top row holds $800 + 120 = 920$, which is $46 \times 20$. The bottom row holds $200 + 30 = 230$, which is $46 \times 5$. Then $920 + 230 = 1150$. Remember these two rows. The next section writes them in columns.
:::

::: pitfall pit:lmul-two-parts (Four parts, not two)
Lan finds $24 \times 15$ like this. "$20 \times 10 = 200$ and $4 \times 5 = 20$, so the answer is 220." She multiplied the tens by the tens and the ones by the ones. But look at @fig:s4-lmul-rect: she counted only the big part and the small part. The two other parts, 40 and 100, are missing. With them, the answer is 360.
:::

::: check chk:lmul-area
1. Draw a grid for $23 \times 16$. Write the four partial products and find the product.
2. Find $35 \times 12$ with a grid.
3. Lan writes $31 \times 22 = 600 + 2 = 602$. Which partial products did she forget? Find the right answer.
:::
