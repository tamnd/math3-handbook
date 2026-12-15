---
title: Far along a pattern
---

Kim wants to know the colour of bead 40. She does not want to put on 40 beads first. Ben numbers the beads, as in @fig:nxt-groups. The white beads are beads 3, 6, 9, 12, and so on. They are the numbers of the table of 3, because each core ends with a white bead.

::: figure fig:nxt-groups {fig=s8-nxt-groups width=1}
The first 20 beads, numbered and cut into cores of 3. Bead 20 is the second bead of a core, so it is purple.
:::

So bead 39 is white, because $13 \times 3 = 39$. Bead 40 comes after it, as the first bead of a new core. It is purple.

You can say this with a division. $40 \div 3 = 13$ remainder 1. There are 13 full cores, and 1 bead more. That bead is the first bead of a core, so it is purple.

::: proposition prop:nxt-far (The place in the core)
A repeating pattern has a core of $k$ things. To find thing number $m$, divide $m$ by $k$. If the remainder is $r$, thing $m$ is the same as thing $r$ of the core. If the remainder is 0, thing $m$ is the last thing of the core.
:::

::: proof (Why it works)
Cut the pattern into cores, as in @fig:nxt-groups. Each core has $k$ things. The division says how many full cores come before thing $m$, and the remainder says how far thing $m$ is into the next core. When the remainder is 0, thing $m$ ends a full core.
:::

::: example ex:nxt-bead-20 (Bead 20)
$20 \div 3 = 6$ remainder 2. So bead 20 is the second bead of a core: purple. Check it in @fig:nxt-groups.
:::

::: example ex:nxt-white-beads (How many white beads?)
The necklace of 40 beads has 13 full cores and 1 bead more. Each core has 1 white bead, and the extra bead is purple. So Kim needs 13 white beads and $40 - 13 = 27$ purple beads.
:::

The days of the week work in the same way, with a core of 7 days. @fig:nxt-week shows the days of two weeks on a strip.

::: figure fig:nxt-week {fig=s8-nxt-week width=1}
Today is Monday. The days after today are numbered 1, 2, 3, and so on. The day 7 days after Monday is Monday again.
:::

::: example ex:nxt-days (In 30 days)
Today is Monday. What day is it in 30 days? $30 \div 7 = 4$ remainder 2. After 4 full weeks it is Monday again. Then 2 more days: Tuesday, Wednesday. So in 30 days it is Wednesday.
:::

::: pitfall pit:nxt-remainder-zero (A remainder of 0)
Lan finds bead 39: $39 \div 3 = 13$ remainder 0. She says: "Remainder 0, so there is no bead." But bead 39 is there. It is the last bead of the 13th core, so it is white.
:::

## Game: What is at place 50?

A game for two players. Each player has 12 tiles or buttons of two or three colours, and a book to hide them. Player A makes a repeating pattern behind the book and shows only the first 6 things. Player B says the core, and the colour of thing 50, with a division. Then Player A makes the pattern long enough to check, or counts with cores. A right answer wins a point. Then change places. The first player with 5 points wins. @fig:nxt-game shows a round.

::: figure fig:nxt-game {fig=s8-nxt-game width=1}
A round of the game. Player A shows 6 tiles, and the rest of the pattern is behind a book. The core has 3 tiles, so tile 50 is the same as tile 2 of the core.
:::

::: check chk:nxt-far
1. What colour is bead 25 of Kim's necklace? Bead 33?
2. A pattern has the core red, blue, green, yellow. What colour is thing 18?
3. Today is Friday. What day is it in 15 days?
:::
