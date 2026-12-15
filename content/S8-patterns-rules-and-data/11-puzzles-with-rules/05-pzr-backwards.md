---
title: Win by working backwards
---

Two players count from 1 up to 21. They take turns, and in each turn a player says the next 1, 2 or 3 numbers. The player who says 21 wins. For example, Kim says "1, 2", Ben says "3", Kim says "4, 5, 6", and so on.

Is there a way to win each time? Start at the end. You want to say 21. Then you want to say 17. Whatever Ben says after 17, he stops at 18, 19 or 20, and you can count on to 21. In the same way you want to say 13 before 17, and 9, 5 and 1 before that, as in @fig:pzr-track.

::: figure fig:pzr-track {fig=s8-pzr-track width=0.95}
The numbers 1 to 21. The winning numbers 1, 5, 9, 13, 17 and 21 are 4 apart.
:::

::: proposition prop:pzr-four (The winning numbers)
In the game to 21 with 1, 2 or 3 numbers in a turn, the winning numbers are 1, 5, 9, 13, 17 and 21. These are the numbers $4 \times n + 1$. The first player says 1 and wins.
:::

::: proof
The two players together can always say 4 numbers in a round. If Ben says 1 number, you say 3. If he says 2, you say 2. If he says 3, you say 1. So from a winning number you can always reach the next one, 4 later, and you reach 21.
:::

::: example ex:pzr-twenty (The game to 20)
Change the end to 20. Work backwards in steps of 4: 20, 16, 12, 8 and 4. The first player cannot say 4, because 1 to 3 numbers stop at 1, 2 or 3. So the second player says 4, and the second player wins.
:::

::: pitfall pit:pzr-late (Wait until the end)
Ben plays at random and tries to win only near 21. But when Kim says 17, he has already lost. Plan from the end, not from the start.
:::

::: check chk:pzr-backwards
1. Kim says 13. Ben says "14, 15". What does Kim say?
2. In the game to 21 with 1 or 2 numbers in a turn, which numbers win?
3. In the game to 30 with 1, 2 or 3 numbers in a turn, should you play first or second? What do you say?
:::

## Game: Say 21

For 2 players. Take turns to count on from 1, with 1, 2 or 3 numbers in a turn. The player who says 21 wins.

Play a few games against a friend who does not know the rule. Then change the game: count to 30, or say 1 to 4 numbers in a turn. Find the new winning numbers by working backwards before you play.
