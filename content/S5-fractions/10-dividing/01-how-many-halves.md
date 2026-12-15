---
title: How many halves are in three?
---

For whole numbers, $12 \div 3$ can mean "How many 3s are in 12?" You count groups of 3 in 12, and you get 4 groups. We use this meaning to divide by a fraction.

## Count the hops

How many halves are in 3? Look at @fig:fdiv-halves-line. We start at 0 and hop $\frac{1}{2}$ at a time. We count the hops until we reach 3.

::: figure fig:fdiv-halves-line {fig=s5-div-halves-line width=0.95}
Hops of $\frac{1}{2}$ from 0 to 3. There are 6 hops.
:::

There are 6 hops. So $3 \div \frac{1}{2} = 6$. Each whole has 2 halves, and there are 3 wholes, so there are $3 \times 2 = 6$ halves.

## Count the parts

How many thirds are in 2? Look at @fig:fdiv-thirds-strips. Two wholes, each cut into thirds, have 6 parts. So $2 \div \frac{1}{3} = 6$.

::: figure fig:fdiv-thirds-strips {fig=s5-div-thirds-strips width=0.85}
Two wholes cut into thirds. There are 6 thirds in 2.
:::

Each whole has 3 thirds. Two wholes have $2 \times 3 = 6$ thirds.

::: proposition prop:fdiv-whole-by-unit (A whole number divided by a unit fraction)
For whole numbers $n$ and $b$, with $b$ not 0, $n \div \frac{1}{b} = n \times b$.
:::

::: proof (Why it works)
$n \div \frac{1}{b}$ asks how many parts of size $\frac{1}{b}$ are in $n$. One whole is $b$ parts of size $\frac{1}{b}$, as in @fig:fdiv-thirds-strips. So $n$ wholes are $n \times b$ of these parts.
:::

::: example ex:fdiv-four-by-fifth (Glasses of juice)
A bottle has 4 litres of juice. A glass holds $\frac{1}{5}$ of a litre. How many glasses can Kim fill? Each litre fills 5 glasses. So 4 litres fill $4 \div \frac{1}{5} = 4 \times 5 = 20$ glasses.
:::

::: example ex:fdiv-ribbon-quarters (Pieces of ribbon)
Ben has 6 m of ribbon. He cuts pieces of $\frac{1}{4}$ m. How many pieces does he get? There are 4 quarters in each metre, so $6 \div \frac{1}{4} = 6 \times 4 = 24$ pieces.
:::

## A division can give a bigger number

With whole numbers, $12 \div 3$ is smaller than 12. But $3 \div \frac{1}{2}$ is bigger than 3. Why? When we divide by a number less than 1, we count small parts, and many small parts fit in a whole. The smaller the parts, the more of them there are.

::: pitfall pit:fdiv-half-not-two (Dividing by a half is not dividing by 2)
Some readers write $3 \div \frac{1}{2} = 1\frac{1}{2}$. That is $3 \div 2$, or half of 3. "Divide by $\frac{1}{2}$" asks how many halves are in 3. "Divide by 2" asks how much each of 2 equal shares is. They are different questions.
:::

::: check chk:fdiv-how-many
1. How many quarters are in 2? Draw a number line.
2. Find $5 \div \frac{1}{3}$.
3. Which is bigger, $6 \div \frac{1}{2}$ or $6 \div 2$? Why?
:::
