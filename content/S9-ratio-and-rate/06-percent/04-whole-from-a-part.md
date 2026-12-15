---
title: The whole from a part
---

In a school, 30 % of the learners walk to school, and 42 learners walk. How many learners does the school have? Here you know a part and its percent, and you need the whole. You can work back on the percent bar.

## Working back on the bar

@fig:pct-whole shows the percent bar. The part 42 is under 30 %, and the whole under 100 % is the unknown.

::: figure fig:pct-whole {fig=s9-pct-whole width=1}
The whole from a part. 30 % of the learners are 42 learners. 10 % is a third of 30 %, so it is a third of 42, which is 14. The whole, under 100 %, is 10 steps of 14.
:::

Go to 10 %: 30 % is 3 steps of 10 %, so one step is $42 \div 3 = 14$ learners. The whole is 10 steps of 10 %, so it is $10 \times 14 = 140$ learners. Check: 30 % of 140 is $0.3 \times 140 = 42$.

The [[ratio-table]] of @fig:pct-table shows the same moves. It is useful when the bar would be crowded.

::: figure fig:pct-table {fig=s9-pct-table width=0.8}
The same problem in a ratio table. Divide both rows by 3 to go from 30 % to 10 %, then multiply both rows by 10 to go from 10 % to 100 %.
:::

## The rule

::: proposition prop:pct-whole (The whole from a part)
A part $a$ is $p\,\%$ of a whole $w$, with $p$ larger than 0. Then $w = a \times \tfrac{100}{p}$, which is $a \div \tfrac{p}{100}$.
:::

::: proof
By @prop:pct-of, $a = \tfrac{p}{100} \times w$. Multiply both sides by $\tfrac{100}{p}$: $a \times \tfrac{100}{p} = \tfrac{100}{p} \times \tfrac{p}{100} \times w = w$. Multiplying by $\tfrac{100}{p}$ is the same as dividing by $\tfrac{p}{100}$, so the second form follows.
:::

For the school: $w = 42 \times \tfrac{100}{30} = 42 \div 0.3 = 140$. The steps of the bar do the same thing in two moves: divide by 3, then multiply by 10.

::: example ex:pct-whole-1 (A tank of water)
A tank is 40 % full, and it holds 18 L of water. How much water does the full tank hold?

On the bar, 40 % is over 18 L. 10 % is a quarter of 40 %, so it is $18 \div 4 = 4.5$ L. The full tank is 10 steps, $10 \times 4.5 = 45$ L. With the rule: $18 \div 0.4 = 45$ L.
:::

::: example ex:pct-whole-2 (A part that is left)
Leo has read 65 % of a book, and he has 84 pages left. How many pages does the book have?

The pages that are left are $100 - 65 = 35$ % of the book. So 35 % is 84 pages. 5 % is a seventh of 35 %, so it is $84 \div 7 = 12$ pages. The book is 20 steps of 5 %, so it has $20 \times 12 = 240$ pages. Check: 65 % of 240 is 156, and $156 + 84 = 240$.
:::

In @ex:pct-whole-2, the number in the story belongs to the pages that are left, not to the pages that Leo read. Before you work back, match each number with its percent.

::: pitfall pit:pct-wrong-whole (Do not take the percent of the part)
30 % of the learners walk, and 42 learners walk. Mai finds 30 % of 42, which is 12.6, and adds it to 42. This is wrong: 42 is the part, not the whole, so it is not the number to take 30 % of. The whole is unknown. Work back: one step of 10 % is $42 \div 3 = 14$, and the whole is $10 \times 14 = 140$. A check helps: the whole must be larger than the part when the percent is less than 100.
:::

::: check chk:pct-whole
1. 20 % of a number is 15. What is the number?
2. A jug holds 1.2 L when it is 60 % full. How much does it hold when it is full?
3. In a test, Mai got 75 % of the marks, and she lost 10 marks. How many marks was the test out of?
:::
