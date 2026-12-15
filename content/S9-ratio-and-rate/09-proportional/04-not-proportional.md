---
title: When it is not proportional
---

Many quantities change together without being proportional. A taxi fare grows with the distance, the area of a square grows with its side, and Ben's age grows with Leo's age. None of them is proportional. This section collects the tests that tell you so.

## Three tests

The last two sections give three tests. Each test is enough to show that two quantities are proportional, and each one fails for a relationship that is not.

- The table test: the value $y \div x$ is the same for every pair with $x$ not 0 (@def:prp-proportional).
- The equation test: $y = k \times x$ for one number $k$ (@prop:prp-equation).
- The graph test: the points lie on a straight line through the origin (@prop:prp-line and @prop:prp-line-converse).

There is also a quick test that can show that a relationship is not proportional.

::: proposition prop:prp-zero (Zero goes with zero)
Let $y$ be proportional to $x$. Then the value of $y$ that belongs to $x = 0$ is 0.
:::

::: proof
By @prop:prp-equation, $y = k \times x$ for every pair. For $x = 0$, $y = k \times 0 = 0$.
:::

So if $y$ is not 0 when $x$ is 0, the two are not proportional. A taxi ride of 0 km still costs 5, the start fee. So the fare is not proportional to the distance.

## Three kinds of non-examples

@fig:prp-not-origin shows two relationships that are not proportional, on graphs.

::: figure fig:prp-not-origin {fig=s9-prp-not-origin width=1}
Two relationships that are not proportional. (a) A taxi fare of 5 to start and 2 for each kilometre: the points lie on a straight line, but the line starts at 5, not at 0. (b) The area of a square against its side: the points lie on a curve that bends up.
:::

### A start value

The taxi fare is $5 + 2 \times d$ for $d$ km. Its graph is a straight line, because each kilometre adds the same 2. But the line starts at 5. The amount in a bank with [[simple-interest]] in Chapter 8 is the same kind: it starts at the [[principal]].

### A fixed difference

Ben's age is Leo's age $+ 3$. The difference stays the same, not the ratio. Its graph is a straight line that starts at 3.

### A curve

The area of a square of side $s$ is $s \times s$. A side of 1 cm gives 1 cm², a side of 2 cm gives 4 cm², and a side of 3 cm gives 9 cm². The values $y \div x$ are 1, 2 and 3. They are not equal, and the points lie on a curve. Chapter 11 has another curve: in an inverse proportion, $y$ goes down when $x$ goes up.

::: example ex:prp-phone (A phone plan)
A phone plan costs 10 each month, and 3 for each gigabyte of data. Is the cost for a month proportional to the data?

For 0 GB the cost is 10, not 0, so by @prop:prp-zero the cost is not proportional to the data. A table shows it too: 1 GB costs 13 and 2 GB cost 16, and $13 \div 1$ is not $16 \div 2$.
:::

::: example ex:prp-two-plans (A proportional plan)
Another plan has no monthly cost, and 4 for each gigabyte. Is its cost proportional to the data? Which plan is cheaper for 8 GB?

Yes: the cost is $4 \times g$ for $g$ GB, an equation $y = k \times x$ with $k = 4$. For 8 GB, this plan costs 32, and the plan of @ex:prp-phone costs $10 + 3 \times 8 = 34$. So this plan is cheaper for 8 GB. For 12 GB, it costs 48, and the other plan costs 46.
:::

::: pitfall pit:prp-one-pair (One pair proves nothing)
Leo sees that 2 GB cost 16 on the first plan, and he says: "$k = 16 \div 2 = 8$, so 4 GB cost 32." But the plan is not proportional, and 4 GB cost $10 + 12 = 22$. Find $k$ from one pair only when you know that the relationship is proportional.
:::

::: check chk:prp-not
1. A pool holds 500 L of water, and a pump adds 40 L each minute. Is the water in the pool proportional to the time? Give a reason.
2. Which of these are proportional: $y = 7 \times x$, $y = x + 7$, $y = x \times x$, $y = \tfrac{x}{7}$?
3. A table has the pairs $(2, 6)$, $(4, 12)$ and $(5, 16)$. Is $y$ proportional to $x$?
:::
