---
title: More means less
---

Mai bakes 12 cookies and shares them fairly with her friends. If 2 friends come, each one gets 6 cookies. If 3 friends come, each one gets 4. If 6 friends come, each one gets only 2. @fig:ivp-cookies shows the four ways to share the 12 cookies. In each array, one row is the share of one friend.

::: figure fig:ivp-cookies {fig=s9-ivp-cookies width=1}
Twelve cookies shared fairly. (a) 2 friends get 6 each. (b) 3 friends get 4 each. (c) 4 friends get 3 each. (d) 6 friends get 2 each. The number of rows times the number in a row is always 12.
:::

The more friends there are, the smaller each share is. But the shares do not get smaller in any way they like. The number of cookies does not change, so the number of friends times the size of a share is always 12. This is the idea of the whole chapter.

## Two kinds of change

In Chapter 9 you met [[proportional-relationship>|proportional relationships]]. There, when one quantity is multiplied by 2, the other is multiplied by 2 too. For the cookies the opposite happens. Go from 2 friends to 4 friends: the number of friends is multiplied by 2, and the share goes from 6 to 3, so it is divided by 2. Go from 2 friends to 6 friends: the number of friends is multiplied by 3, and the share goes from 6 to 2, so it is divided by 3.

::: example ex:ivp-cookie-table (The cookie table)
| Friends | 1 | 2 | 3 | 4 | 6 | 12 |
| --- | --- | --- | --- | --- | --- | --- |
| Cookies for each | 12 | 6 | 4 | 3 | 2 | 1 |
| Friends times cookies | 12 | 12 | 12 | 12 | 12 | 12 |

Read the table from left to right. The top row goes up and the middle row goes down. The bottom row stays the same: it is the number of cookies that Mai baked.
:::

::: proposition prop:ivp-fair-share (A fair share)
An amount $T$ is shared fairly among $n$ people. Then each person gets $T \div n$, and the number of people times the size of a share is $T$, for every number of people.
:::

::: proof
To share fairly means to cut the amount into $n$ equal shares, one for each person. So each share is $T \div n$. Put the $n$ shares back together: $n$ equal shares of $T \div n$ make the whole amount again, so $n \times (T \div n) = T$. This does not use the value of $n$, so it holds for every number of people.
:::

## More means less, but not always in this way

Many stories have the form "more of one means less of the other". Not all of them are like the cookies. Here is a story that looks the same but is different.

::: example ex:ivp-tank (A non-example: the water tank)
A tank holds 60 litres of water. A tap at the bottom lets out 10 litres each minute. After 1 minute there are 50 litres left, after 2 minutes 40 litres, and after 6 minutes the tank is empty. @fig:ivp-tank shows the water left.

As the time goes up, the water left goes down. But multiply the two quantities: after 1 minute, $1 \times 50 = 50$; after 2 minutes, $2 \times 40 = 80$; after 3 minutes, $3 \times 30 = 90$. The product changes. The water does not get shared among the minutes. Each minute takes away the same amount, 10 litres, so the water left goes down by subtraction, not by division.
:::

::: figure fig:ivp-tank {fig=s9-ivp-tank width=0.85}
The water left in a tank of 60 L that loses 10 L each minute. The points lie on a straight line that goes down and meets both axes. The time times the water left is not the same for all the points.
:::

So the words "more means less" are not enough. You have to look for what stays the same. For the cookies, the product stays the same. For the tank, the sum of the water left and the water that ran out stays the same: it is always 60 litres.

::: example ex:ivp-more-or-less (More or less?)
For each story, say if more of the first quantity means more or less of the second.

1. The number of buses for a school trip, and the number of learners on each bus. More buses mean fewer learners on each bus.
2. The speed of a car, and the time for a trip of 100 km. More speed means less time.
3. The number of pages that you have read in a book, and the number of pages that are left. More pages read mean fewer pages left.
4. The number of tickets that you buy, and the cost. More tickets mean more cost.

In stories 1 and 2 a total is shared. In story 3 two parts add up to a total. In story 4 the quantities grow together. The tests of @sec:direct-or-inverse tell these stories apart.
:::

::: pitfall pit:ivp-not-every-less (Twice the time, half the water?)
Leo looks at the tank of @fig:ivp-tank. He says: "After 3 minutes the tank has 30 L. Twice the time gives half the water, so after 6 minutes it has 15 L." But after 6 minutes the tank is empty. The rule "twice one, half the other" holds only when the product is fixed. Before you halve, find what stays the same.
:::

::: check chk:ivp-more-less
1. Twenty-four stickers are shared fairly. How many does each person get if there are 3 people? 4 people? 8 people?
2. A candle is 20 cm long and burns 2 cm each hour. Make a table of the length left after 0, 1, 2 and 3 hours. Is the length times the time the same each time?
3. A class of 30 learners works in groups of the same size. Make a table of the number of groups and the size of a group for the groups of 2, 3, 5, 6 and 10. What stays the same?
:::
