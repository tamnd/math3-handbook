---
title: Go to one, then to many
---

Mai's sister helps in a bakery. She works 5 hours on Saturday and gets 60. On Sunday she works 8 hours at the same pay per hour. How much does she get on Sunday? The pay for 8 hours is not in the story. But the pay for 1 hour links the two days. @fig:urt-to-one shows the hours and the pay on two number lines, one above the other.

::: figure fig:urt-to-one {fig=s9-urt-to-one width=1}
Hours and pay on a double number line. The pay is 60 for 5 hours. Go back to 1 hour and the pay is 12. Then go on to 8 hours and the pay is 96.
:::

From 5 hours for 60, divide by 5: 1 hour for 12. From 1 hour for 12, multiply by 8: 8 hours for 96. Mai's sister gets 96 on Sunday. Chapter 5 uses double number lines in full. Here we use them only to show the path through 1.

## The method

::: definition def:urt-unitary-method (Unitary method) {lean="none: school language for a way to solve a problem with a steady rate, not a statement"}
The **unitary method** solves a problem with a steady rate in two steps. First find the amount for 1 unit, by division. Then find the amount for the units that you want, by multiplication.
:::

The first step finds the unit rate, as in @sec:unit-rate. The second step uses @prop:urt-times-amount. So the method is correct for each steady rate.

::: proposition prop:urt-unitary (The unitary method gives the right amount)
A steady rate has $a$ units of the first quantity per $b$ units of the second. Then $n$ units of the second quantity go with $(a \div b) \times n$ units of the first quantity.
:::

::: proof
Cut the $b$ units into $b$ parts of 1 unit. By @prop:urt-steady, each part of 1 unit goes with $a \div b$ units of the first quantity. This is the unit rate. Now $n$ units of the second quantity are $n$ groups of 1 unit. By @prop:urt-times-amount, they go with $n$ groups of $a \div b$, which is $(a \div b) \times n$.
:::

## The method in a table

A ratio table shows the two steps in order. Write the rate in the first column, the unit rate in the second column, and the answer in the third column. @fig:urt-paint-table shows a table for paint.

::: figure fig:urt-paint-table {fig=s9-urt-paint-table width=1}
4 L of paint cover 30 m$^2$ of wall. Divide by 4: 1 L covers 7.5 m$^2$. Then multiply by 10: 10 L cover 75 m$^2$.
:::

::: example ex:urt-paint (Paint for a wall)
4 L of paint cover 30 m$^2$ of wall. What area do 10 L cover?

Step 1. Write the rate in the table, as in @fig:urt-paint-table: 4 L and 30 m$^2$.

Step 2. Go to one. Divide both numbers by 4: 1 L covers $30 \div 4 = 7.5$ m$^2$.

Step 3. Go to many. Multiply both numbers by 10: 10 L cover $7.5 \times 10 = 75$ m$^2$.

Step 4. Check: 10 L are 2.5 times 4 L, and $30 \times 2.5 = 75$. The answer is 75 m$^2$.
:::

You do not always have to go to 1 exactly. Any convenient amount can be the middle step. A car uses 6 L of fuel for each 100 km. How much fuel does it use for 350 km? The numbers 100 and 350 both divide by 50, so go to 50 km first, as in @fig:urt-fuel.

::: figure fig:urt-fuel {fig=s9-urt-fuel width=1}
A car uses 6 L per 100 km. Divide by 2: 3 L for 50 km. Then multiply by 7: 21 L for 350 km.
:::

From 100 km for 6 L, divide by 2: 50 km for 3 L. From 50 km for 3 L, multiply by 7: 350 km for 21 L. The car uses 21 L. If you go to 1 km instead, you get $6 \div 100 = 0.06$ L per km and $0.06 \times 350 = 21$ L. The answer is the same, but the middle number is a small decimal. A convenient middle step makes the arithmetic easier.

## Rates in daily life

The unitary method works for each steady rate. These are rates that you can meet each day.

::: example ex:urt-daily (Rates in daily life)
- Pay per hour. A worker gets 15 per hour. For 6 hours the pay is $6 \times 15 = 90$.
- Fuel use. A bus uses 30 L per 100 km. For 250 km it uses $30 \div 100 \times 250 = 75$ L.
- Typing speed. Leo types 32 words per minute. In 5 minutes he types $5 \times 32 = 160$ words.
- Heart beats. A heart beats 18 times in 15 seconds. That is $18 \div 15 = 1.2$ beats per second, so $60 \times 1.2 = 72$ beats per minute.
- Flow. A hose gives 12 L per minute. A pool of 900 L fills in $900 \div 12 = 75$ minutes.
:::

A speed, such as 60 km per hour, is also a rate of this kind. Chapter 4 is about speed, distance and time, and it uses the same two steps.

## When the method does not work

The method needs a steady rate. Some prices are not steady: they have a fixed part and a part that grows. @fig:urt-taxi shows the price of a taxi ride.

::: figure fig:urt-taxi {fig=s9-urt-taxi width=1}
A taxi has a start fee of 3 and then costs 2 for each kilometre. A ride of 3 km costs 9, but a ride of 6 km costs 15, not $2 \times 9 = 18$.
:::

::: pitfall pit:urt-not-steady (A rate that is not steady)
A taxi ride of 3 km costs 9. Leo says that a ride of 6 km costs $2 \times 9 = 18$. But the taxi has a start fee of 3, and then it costs 2 for each kilometre, as in @fig:urt-taxi. A ride of 6 km costs $3 + 6 \times 2 = 15$. The price of the taxi is not a steady rate: double the distance does not give double the price. Before you use the unitary method, ask: does each unit go with the same amount?
:::

Other stories fail in the same way. A pack of 10 pens may cost less than 10 single pens. A phone plan may have a fixed fee each month. In each case, find the fixed part first, or do not use a rate.

::: check chk:urt-unitary
1. 6 m of cloth cost 48. Use the unitary method to find the price of 11 m.
2. A machine fills 450 bottles in 9 minutes. How many bottles does it fill in 20 minutes?
3. A car uses 8 L per 100 km. How much fuel does it use for 225 km?
4. A gym costs 20 to join and 5 for each visit. Can you use the unitary method to find the price of 10 visits from the price of 2 visits?
:::
