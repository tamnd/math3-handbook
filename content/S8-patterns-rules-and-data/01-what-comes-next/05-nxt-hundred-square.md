---
title: Patterns on a hundred square and a calendar
---

A hundred square has 10 numbers in each row. So the number under a number is 10 more, and the number to its right is 1 more. Lan colours the list 2, 5, 8, 11, and so on, on a hundred square. It goes up in jumps of 3. @fig:nxt-square shows the result.

::: figure fig:nxt-square {fig=s8-nxt-square width=0.62}
The list 2, 5, 8, 11, and so on, coloured on a hundred square. The coloured squares make lines that slope down to the left.
:::

The coloured squares make lines that slope. Why? Look at 5 and 14. The number 14 is 9 more than 5, and 9 is 3 jumps of 3. On the square, 9 more is one row down and one place to the left. So the coloured squares go down and to the left.

A calendar works in the same way, but with 7 numbers in each row. @fig:nxt-calendar shows the days of one month.

::: figure fig:nxt-calendar {fig=s8-nxt-calendar width=0.75}
The days of a month on a calendar, with a box around four dates: 9, 10, 16 and 17.
:::

::: proposition prop:nxt-calendar (One week later)
On a calendar, the date under a date is 7 more. The date to its right is 1 more.
:::

::: proof (Why it works)
Each row of the calendar is one week, and a week has 7 days. The date under a date is the same day of the next week, so it is 7 days later. The date to the right is the next day.
:::

::: example ex:nxt-box-sums (A box of four dates)
Look at the box in @fig:nxt-calendar. The dates on one slope add up to $9 + 17 = 26$. The dates on the other slope add up to $10 + 16 = 26$ too. This works for every box of four dates. Call the top left date "the first date". The other dates are 1 more, 7 more and 8 more than it. One slope has the first date and 8 more. The other slope has 1 more and 7 more, and $1 + 7 = 8$. So both sums are 2 first dates and 8 more.
:::

::: pitfall pit:nxt-ten-not-seven (A calendar is not a hundred square)
Ben says: "The date under 12 is 22." That is true on a hundred square, with 10 numbers in each row. A calendar has 7 numbers in each row, so the date under 12 is 19.
:::

::: check chk:nxt-hundred-square
1. On the hundred square of @fig:nxt-square, is 50 coloured? Is 52? Explain with the jump.
2. On the calendar of @fig:nxt-calendar, which date is under 20? Which date is two rows above 25?
3. Draw a box around 4, 5, 11 and 12. Check that the sums on the two slopes are equal.
:::
