---
title: Sharing a decimal
---

Three children share 0.6 kg of cherries fairly. How much does each child get? This is a sharing question: $0.6 \div 3$.

## Share the tenths

Read 0.6 as 6 tenths. Six tenths shared by 3 are 2 tenths each, as 6 apples shared by 3 are 2 apples each. Look at @fig:ddiv-share-tenths.

::: figure fig:ddiv-share-tenths {fig=s6-ddiv-share-tenths width=0.8}
A strip of one whole cut into 10 tenths. Six tenths are shaded. They make 3 equal groups of 2 tenths.
:::

So $0.6 \div 3 = 0.2$, and each child gets 0.2 kg. Check with a multiplication: $3 \times 0.2 = 0.6$.

In the same way, $0.08 \div 4$ is 8 hundredths shared by 4, which is 2 hundredths. So $0.08 \div 4 = 0.02$.

::: proposition prop:ddiv-share-tenths (Sharing tenths)
If a whole number $a$ divides by the whole number $n$ with no remainder, then $a$ tenths divided by $n$ is $a \div n$ tenths:
$$\frac{a}{10} \div n = \frac{a \div n}{10}.$$
The same is true for hundredths and for thousandths.
:::

::: proof (Why it works)
The tenths are equal parts of one whole, as in @fig:ddiv-share-tenths. To share $a$ tenths into $n$ equal groups, we share $a$ things into $n$ groups. Each group gets $a \div n$ of the things, and the things are tenths. Check with a multiplication: $n$ groups of $a \div n$ tenths make $a$ tenths.
:::

## When the ones do not share evenly

Ben shares 5.2 m of rope into 4 equal pieces. How long is each piece? Here 5 ones do not share evenly by 4. Look at @fig:ddiv-exchange.

::: figure fig:ddiv-exchange {fig=s6-ddiv-exchange width=1}
Base ten pieces for $5.2 \div 4$. A large square is one, and a thin rod is a tenth. Top: 5.2 is 5 ones and 2 tenths. Middle: one of the ones is cut into 10 tenths, so we have 4 ones and 12 tenths. Bottom: 4 equal shares of 1 one and 3 tenths.
:::

1. Share the ones first. Each share gets 1 one, and 1 one is left.
2. Cut the one that is left into 10 tenths. With the 2 tenths, there are now 12 tenths.
3. Share the 12 tenths. Each share gets 3 tenths.

So $5.2 \div 4 = 1.3$, and each piece of rope is 1.3 m long. This is the exchange that you know from S2: 1 ten is 10 ones. Now 1 one is 10 tenths, and 1 tenth is 10 hundredths.

## Long division with a point

Long division does these steps in a short form. Look at @fig:ddiv-long-735. It shows $7.35 \div 3$.

::: figure fig:ddiv-long-735 {fig=s6-ddiv-long-735 width=0.4}
The long division $7.35 \div 3 = 2.45$. The point in the quotient is above the point of 7.35.
:::

- 7 ones divided by 3 is 2 ones, remainder 1 one.
- 1 one and 3 tenths make 13 tenths. 13 tenths divided by 3 is 4 tenths, remainder 1 tenth.
- 1 tenth and 5 hundredths make 15 hundredths. 15 hundredths divided by 3 is 5 hundredths.

The quotient is 2 ones, 4 tenths and 5 hundredths: $7.35 \div 3 = 2.45$. Each digit of the quotient sits above the digit of the same place, so the point of the quotient sits above the point of 7.35.

::: example ex:ddiv-long-zero (A zero in the quotient)
Find $8.12 \div 4$. 8 ones divided by 4 is 2 ones. 1 tenth divided by 4 is 0 tenths, remainder 1 tenth. Write the 0 in the quotient. 1 tenth and 2 hundredths make 12 hundredths, and $12 \div 4 = 3$. So $8.12 \div 4 = 2.03$. Check: $4 \times 2.03 = 8.12$.
:::

::: pitfall pit:ddiv-lost-zero (Do not lose the zero)
In @ex:ddiv-long-zero, some learners write $8.12 \div 4 = 2.3$. They forget the 0 tenths. But $4 \times 2.3 = 9.2$, not 8.12. A digit of 0 holds a place, as in $816 \div 8 = 102$ in S4. A quick estimate also finds the error: 8.12 is about 8, and $8 \div 4 = 2$, so the answer is a little more than 2.
:::

::: check chk:ddiv-sharing
1. Find $0.9 \div 3$ and $0.12 \div 4$.
2. Find $6.4 \div 4$. Say what you exchange.
3. Find $9.45 \div 5$ by long division. Check with a multiplication.
:::
