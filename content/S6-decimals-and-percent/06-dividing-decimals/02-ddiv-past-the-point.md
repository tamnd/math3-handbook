---
title: Going on past the point
---

Kim has a ribbon of 7 m. She cuts it into 4 equal pieces for 4 gifts. How long is each piece?

## A remainder is not the end

In S3 you wrote $7 \div 4 = 1$ remainder 3. For the ribbon, this says: each piece is 1 m, and 3 m of ribbon are left over. But Kim does not want ribbon left over. She can cut the 3 m too. Look at @fig:ddiv-ribbon.

::: figure fig:ddiv-ribbon {fig=s6-ddiv-ribbon width=1}
A ribbon of 7 m over a ruler in metres. It is cut into 4 equal pieces of 1.75 m.
:::

We write 7 as 7.00. This does not change the number: 7 ones are 70 tenths, and 70 tenths are 700 hundredths. Now the division can go on past the point. Look at @fig:ddiv-long-7by4.

::: figure fig:ddiv-long-7by4 {fig=s6-ddiv-long-7by4 width=0.4}
The long division $7.00 \div 4 = 1.75$.
:::

- 7 ones divided by 4 is 1 one, remainder 3 ones.
- 3 ones are 30 tenths. 30 tenths divided by 4 is 7 tenths, remainder 2 tenths.
- 2 tenths are 20 hundredths. 20 hundredths divided by 4 is 5 hundredths, remainder 0.

So $7 \div 4 = 1.75$, and each piece of ribbon is 1.75 m long. Check: $4 \times 1.75 = 7$.

::: pitfall pit:ddiv-remainder-point (A remainder is not a decimal)
Ben writes $7 \div 4 = 1.3$, because the answer is "1 remainder 3". This is wrong. The remainder 3 means 3 ones that are not shared yet. It does not mean 3 tenths. Check: $4 \times 1.3 = 5.2$, not 7. To share the remainder, change it to tenths and go on with the division.
:::

You can add as many zeros after the point as you need. Stop when the remainder is 0. In Chapter 7 you see that for some divisions the remainder never becomes 0.

::: example ex:ddiv-rice (Share 9 among 8)
Lan shares 9 kg of rice into 8 equal bags. Write 9 as 9.000. Then $9 \div 8$: 9 ones give 1 one, remainder 1. 10 tenths give 1 tenth, remainder 2. 20 hundredths give 2 hundredths, remainder 4. 40 thousandths give 5 thousandths, remainder 0. Each bag has 1.125 kg.
:::

## Fractions as decimals

In S5, Chapter 10, you saw that a fraction is a division: $\frac{3}{4} = 3 \div 4$. So a division turns a fraction into a decimal. Write 3 as 3.00. Then $3 \div 4 = 0.75$, and $\frac{3}{4} = 0.75$.

@fig:ddiv-three-quarters shows the same result with hundred squares. Share 3 wholes by 4. Cut each whole into 4 equal blocks of 25 cells, and give one block of each whole to one share. The share gets 3 blocks. Put them together on one hundred square: they fill 75 cells of 100.

::: figure fig:ddiv-three-quarters {fig=s6-ddiv-three-quarters width=0.95}
(a) Three wholes. Each hundred square is cut into 4 equal blocks of 25 cells, and one block of each whole is shaded: the part for one share. (b) The 3 blocks of the share put together on one hundred square: 75 hundredths.
:::

::: proposition prop:ddiv-fraction-division (A fraction is a division)
For whole numbers $a$ and $b$, with $b$ not 0, the fraction $\frac{a}{b}$ and the quotient $a \div b$ are the same number. So the long division of $a$ by $b$, past the point, gives the decimal of $\frac{a}{b}$.
:::

::: proof (Why it works)
Share $a$ wholes into $b$ equal shares. Cut each whole into $b$ equal parts, and give one part of each whole to each share. So each share is $a$ parts of size $\frac{1}{b}$, which is $\frac{a}{b}$. In @fig:ddiv-three-quarters, 3 wholes are shared by 4. One share gets one block of each whole, so 3 blocks of $\frac{1}{4}$, which is $\frac{3}{4}$. Together the 3 blocks fill 75 cells of one hundred square, so $\frac{3}{4} = 0.75$. The long division finds the same share in tenths, hundredths and thousandths.
:::

Here are more fractions that the division turns into decimals:

$$\frac{1}{2} = 0.5, \qquad \frac{1}{4} = 0.25, \qquad \frac{1}{5} = 0.2, \qquad \frac{3}{8} = 0.375, \qquad \frac{7}{20} = 0.35.$$

For $\frac{1}{2}$, $\frac{1}{5}$ and $\frac{7}{20}$ there is a second way: make the denominator 10 or 100, as in S5, Chapter 3. For example, $\frac{7}{20} = \frac{35}{100} = 0.35$. The division works for every fraction, also when no such denominator is easy to see, such as for $\frac{3}{8}$.

::: check chk:ddiv-past-point
1. Find $5 \div 4$ and $3 \div 8$.
2. Ben says that $11 \div 2 = 5.1$. Find his error and the correct answer.
3. Write $\frac{9}{20}$ and $\frac{5}{8}$ as decimals.
:::
