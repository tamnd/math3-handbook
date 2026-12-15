---
title: Write the time
---

Some clocks have no hands. A digital clock shows the time with digits, such as 8:20. Phones, ovens and bus timetables write the time in this way, as in @fig:time-opening. @fig:time-digital shows three times on both kinds of clock.

::: figure fig:time-digital {fig=s2-time-digital width=1}
Three times, on a clock with hands and on a digital clock: (a) 9:05, (b) 4:40, (c) 11:55.
:::

The number before the two dots is the hour. The number after the two dots is the minutes past that hour. So 8:20 means 20 minutes past 8. We say "eight twenty".

::: proposition prop:time-digital (Hours, then minutes)
A time written as 4:40 has the hour first and the minutes past the hour second. The minutes go from 00 to 59, and they always have two digits. After 59 minutes comes the next hour, with 00 minutes.
:::

::: proof (Why it works)
An hour has 60 minutes, numbered 0 to 59 after the o'clock. At 60 minutes, the minute hand is back at the 12, and a new hour starts: 4:59 is followed by 5:00, not by 4:60. A number from 0 to 59 needs at most two digits, so two places are enough for the minutes. A small number gets a 0 in front, as in 9:05, so that the minutes always fill two places.
:::

::: example ex:time-two-ways (Say it in two ways)
4:40 is "four forty". It is also 20 minutes to 5, because $40 + 20 = 60$. 3:15 is "three fifteen", or quarter past 3. 6:45 is "six forty-five", or quarter to 7.
:::

::: pitfall pit:time-zero-place (Write 9:05, not 9:5)
Kim writes the time five minutes past 9 as 9:5. A digital clock writes 9:05. The 0 keeps the tens place of the minutes, in the same way as the 0 in 405 keeps the tens place (@sec:zero-keeps-a-place). If you write 9:50, that is a different time: 50 minutes past 9.
:::

::: check chk:time-digital
1. Write as on a digital clock: quarter past 11; half past 2; ten past 7.
2. What does 6:45 mean? Say it in two ways.
3. What time comes one minute after 3:59?
:::
