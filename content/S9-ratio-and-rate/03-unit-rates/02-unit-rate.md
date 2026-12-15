---
title: The rate for one unit
---

A market sells 3 kg of oranges for 12. Leo wants 5 kg. What does he pay? The rate "12 per 3 kg" does not tell him at once. But if he knows the price of 1 kg, the question is easy. @fig:urt-unit-bars shows how to find it.

::: figure fig:urt-unit-bars {fig=s9-urt-unit-bars width=1}
Oranges at 12 for 3 kg. (a) Cut the price of 12 into 3 equal boxes, one for each kilogram: $12 \div 3 = 4$ for 1 kg. (b) Then 5 kg are 5 boxes of 4: $5 \times 4 = 20$ for 5 kg.
:::

In panel (a), the bar of the price is cut into 3 equal boxes, one box for each kilogram. Each box is $12 \div 3 = 4$. So 1 kg costs 4. In panel (b), 5 kg are 5 such boxes, and $5 \times 4 = 20$. Leo pays 20.

## The unit rate

::: definition def:urt-unit-rate (Unit rate) {lean="none: school language for the first quantity of a rate when the second quantity is 1 unit"}
A **unit rate** is a rate in which the second quantity is 1 unit. It tells how much of the first quantity goes with 1 unit of the second quantity.
:::

To find a unit rate, divide the first number of the rate by the second number. For the oranges, $12 \div 3 = 4$, and the unit rate is 4 per kg. For the tap of @sec:rates, $12 \div 3 = 4$ again, and the unit rate is 4 litres per minute.

::: example ex:urt-find-unit-rates (Unit rates from rates)
- 150 km in 2 hours: $150 \div 2 = 75$, so 75 km per hour.
- 180 words in 4 minutes: $180 \div 4 = 45$, so 45 words per minute.
- 18 heart beats in 15 seconds: $18 \div 15 = 1.2$, so 1.2 beats per second.
- 6 L of fuel per 100 km: $6 \div 100 = 0.06$, so 0.06 L per km.
:::

A unit rate can be a decimal, as in the last two lines. A heart does not beat 1.2 times, but the rate is still correct: in 5 seconds there are $5 \times 1.2 = 6$ beats.

## Two unit rates for each rate

A rate compares two quantities, so you can make a unit rate in two ways. The oranges cost 12 for 3 kg. You can find the price of 1 kg. You can also find the mass that you get for 1 price unit. @fig:urt-two-unit-rates shows both in one ratio table.

::: figure fig:urt-two-unit-rates {fig=s9-urt-two-unit-rates width=1}
Two unit rates from one rate. Divide both rows by 3 and you get 4 for 1 kg. Divide both rows by 12 and you get $\tfrac{1}{4}$ kg for 1.
:::

- Divide both numbers by 3: 1 kg for 4. This is the price per kg.
- Divide both numbers by 12: $\tfrac{1}{4}$ kg for 1. This is the mass per price unit. In grams, $\tfrac{1}{4}$ kg is 250 g.

Both unit rates come from the same rate, so both are correct. Which one you use depends on the question. To find the price of 5 kg, use the price per kg. To find the mass that you get for 10, use the mass per price unit: $10 \times \tfrac{1}{4} = 2.5$ kg.

::: example ex:urt-two-ways (A printer in two ways)
A printer prints 90 pages in 3 minutes. The unit rate in pages per minute is $90 \div 3 = 30$ pages per minute. The unit rate in minutes per page is $3 \div 90 = \tfrac{1}{30}$ minute per page. A minute has 60 seconds, so this is $60 \div 30 = 2$ seconds per page.
:::

The two unit rates of one rate are reciprocals of each other: $4$ and $\tfrac{1}{4}$, or $30$ and $\tfrac{1}{30}$. When one is large, the other is small.

## Why the unit rate gives the total

The unit rate is useful because one multiplication gives the total for any amount. This is a fact about groups that repeat.

::: proposition prop:urt-times-amount (Unit rate times amount)
A steady rate has a unit rate of $r$ units of the first quantity per 1 unit of the second. Then $n$ units of the second quantity go with $n \times r$ units of the first quantity.
:::

::: proof
Cut the $n$ units of the second quantity into $n$ groups of 1 unit. The rate is steady, so each group of 1 unit goes with the same amount of the first quantity, which is the unit rate $r$. There are $n$ such groups, so the total is $n$ groups of $r$. By the meaning of multiplication, $n$ groups of $r$ is $n \times r$.
:::

The proof works when $n$ is a whole number. In S6 you learned that a product such as $2.5 \times 4$ means 2 groups of 4 and a half of a group of 4. With this meaning the rule also works for a decimal amount: 2.5 kg of oranges cost $2.5 \times 4 = 10$.

::: example ex:urt-typing (Typing a letter)
Mai types at 45 words per minute. Her letter has 360 words. How long does she need?

Step 1. Write the unit rate: 45 words per 1 minute.

Step 2. By @prop:urt-times-amount, $n$ minutes give $n \times 45$ words. We want $n \times 45 = 360$.

Step 3. Find $n$ by division: $360 \div 45 = 8$.

Step 4. Check: $8 \times 45 = 360$. Mai needs 8 minutes.
:::

::: pitfall pit:urt-wrong-order (Dividing in the wrong order)
A shop sells 4 kg of rice for 60. Leo divides $4 \div 60$ and gets about 0.07. He says the price of 1 kg is 0.07. This is not possible: 1 kg is a quarter of 4 kg, so its price is a quarter of 60, which is much more than 0.07. The number $4 \div 60$ is a unit rate, but it is the mass per price unit, about 0.07 kg for 1. The price per kg is $60 \div 4 = 15$. Before you divide, say the unit rate in words: "price per kg" means "price divided by mass".
:::

::: check chk:urt-unit-rate
1. A bus uses 30 L of fuel for 120 km. Find the fuel per km and the distance per litre.
2. A tap gives 45 L in 9 minutes. How many litres does it give in 7 minutes?
3. Leo reads 24 pages in 40 minutes. Is the unit rate "pages per minute" more than 1 or less than 1?
4. 2 kg of beans cost 20. Find the price of 3.5 kg.
:::
