---
title: Carrying across the point
---

In S2 you carried when a column had 10 or more: 10 ones make 1 ten. Decimals work in the same way. 10 hundredths make 1 tenth, and 10 tenths make 1 one. A carry can go from the hundredths to the tenths, and from the tenths over the point to the ones.

## Ten hundredths make a tenth

Find $0.47 + 0.35$ on a hundred square. In @fig:dadd-carry-square, the first 47 cells are shaded: 4 full columns and 7 cells. Then 35 cells are hatched. The hatching goes on down the columns, after the shaded cells.

::: figure fig:dadd-carry-square {fig=s6-dadd-carry-square width=0.4}
A hundred square. The first 47 cells are shaded. The next 35 cells are hatched. Together they fill 8 columns and 2 more cells.
:::

Count the full columns and the single cells. The 4 shaded columns and the 3 hatched columns make 7 columns. The 7 shaded single cells and the 5 hatched single cells make 12 cells. Ten of them fill one more column, and 2 cells are left. So there are 8 full columns and 2 cells: $0.47 + 0.35 = 0.82$.

The full column that the 12 cells make is the carry. In the column method, we write 2 in the hundredths and carry 1 to the tenths.

## Ten tenths make a one

Find $3.67 + 2.85$. @fig:dadd-carry-steps shows the work one place at a time, from the right.

::: figure fig:dadd-carry-steps {fig=s6-dadd-carry-steps width=0.95}
3.67 + 2.85 in columns, in three steps. The place that is worked on is tinted. (a) The hundredths: $7 + 5 = 12$. Write 2 and carry 1 tenth. (b) The tenths: $1 + 6 + 8 = 15$. Write 5 and carry 1 one. (c) The ones: $1 + 3 + 2 = 6$.
:::

- *Hundredths.* $7 + 5 = 12$ hundredths. This is 1 tenth and 2 hundredths. Write 2, and carry 1 to the tenths column.
- *Tenths.* $1 + 6 + 8 = 15$ tenths. This is 1 one and 5 tenths. Write 5, and carry 1 over the point to the ones column.
- *Ones.* $1 + 3 + 2 = 6$ ones. Write 6.

Put the point of the answer under the other points. So $3.67 + 2.85 = 6.52$.

The point is a mark between the ones and the tenths. It is not a column of its own, and a carry goes over it as if it were not there. This is because 10 tenths make 1 one, in the same way as 10 ones make 1 ten.

::: proposition prop:dadd-whole-numbers (A sum of decimals is a sum of whole numbers)
When two decimals have the same number of digits after the point, their sum has the digits of the sum of the two whole numbers that we get when we leave out the points. The point of the sum has the same number of digits after it.
:::

::: proof (Why it works)
Take two numbers with two digits after the point, such as 3.67 and 2.85. In hundredths they are $\frac{367}{100}$ and $\frac{285}{100}$. By @prop:dadd-same-place, the sum is $\frac{367 + 285}{100} = \frac{652}{100}$, which is 6.52. The column method adds 367 and 285 as whole numbers, with the same carries. Numbers with one digit or three digits after the point work in the same way, with tenths or thousandths.
:::

So the carries need no new rule. Fill the empty places with zeros so that both numbers have the same number of digits after the point. Then add as with whole numbers, and put the point back.

::: example ex:dadd-race (Two runs)
Ben runs round the track in 58.75 seconds. Then he runs a second time and takes 61.4 seconds. How long does he run in all? Write $58.75 + 61.40$. The hundredths: $5 + 0 = 5$. The tenths: $7 + 4 = 11$. Write 1 and carry 1. The ones: $1 + 8 + 1 = 10$. Write 0 and carry 1. The tens: $1 + 5 + 6 = 12$. Write 12. So Ben runs for 120.15 seconds in all.
:::

::: pitfall pit:dadd-carry-lost (A carry over the point is easy to forget)
Some readers write $3.67 + 2.85 = 5.52$. They carry from the hundredths to the tenths, but they forget the carry from the tenths to the ones, because the point is in the way. An estimate shows the error. 3.67 is near 4 and 2.85 is near 3, so the sum must be near 7. The sum 5.52 is too small.
:::

::: check chk:dadd-carrying
1. Find $0.58 + 0.34$. Draw a hundred square.
2. Find $4.76 + 3.48$ in columns. Show the carries.
3. Find $9.9 + 0.1$ and $0.99 + 0.01$.
:::
