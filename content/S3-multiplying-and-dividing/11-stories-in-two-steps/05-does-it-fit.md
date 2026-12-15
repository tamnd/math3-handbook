---
title: Does the answer fit?
---

In @sec:find-the-hidden-number, Lan's mother bought 3 boxes of 6 eggs and used 7 eggs, and 11 eggs remained. Is 11 right? Work back from the answer. Undo the last step first: she used 7 eggs, so put them back, $11 + 7 = 18$. Then undo the first step: 18 eggs in 3 boxes make $18 \div 3 = 6$ eggs in each box. You come back to the 6 eggs of the story, as in @fig:tws-check. The answer fits.

::: figure fig:tws-check {fig=s3-tws-check width=1}
Work back to check. The top row goes forward: 6 eggs, times 3 gives 18, take away 7 gives 11. The bottom row goes back with the opposite operations: 11, add 7 gives 18, divide by 3 gives 6.
:::

::: proposition prop:tws-back (Work back to check)
To check the answer to a story, start from your answer and undo the steps, the last step first. Use the opposite operation for each step: subtract for add, add for subtract, divide for multiply, multiply for divide. If you come back to the numbers of the story, the answer fits.
:::

::: proof (Why it works)
Each operation has an opposite that undoes it. Taking away undoes adding (@prop:bar-four-facts), and dividing undoes multiplying (@prop:shr-tables). The last step is the first one to undo, as you take off your shoes before your socks. So the steps back take you from the answer to the numbers that you started with.
:::

::: example ex:tws-estimate (Estimate to check)
A school buys 4 boxes of 19 balls. 15 balls are flat. How many good balls does the school have? Step 1: $4 \times 19 = 76$ balls. Step 2: $76 - 15 = 61$ good balls. Estimate: 19 is near 20, and $4 \times 20 = 80$, and $80 - 15 = 65$. The answer 61 is near 65, so it fits.
:::

::: pitfall pit:tws-cannot-be (An answer that cannot be true)
A bag has 24 sweets. 4 children share them equally. Ben multiplies: $24 \times 4 = 96$, and he says that each child gets 96 sweets. But a share of a bag cannot be bigger than the whole bag. Read your answer in the story. Does it make sense? Here it does not: each child gets $24 \div 4 = 6$ sweets.
:::

::: check chk:tws-check
1. Kim says that 3 bags of 8 oranges, less 5 bad oranges, make 19 good oranges. Work back to check her answer.
2. Estimate first, then find the answer: a cinema has 6 rows of 21 seats, and 30 seats are empty. How many people sit in the cinema?
3. Ben says: "4 friends share 36 stickers, so each friend gets 40." Without a sum, explain why his answer cannot be true.
:::
