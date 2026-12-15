---
title: "Game: Prime catch"
---

Primes are hard to spot in a list of numbers. This game trains your eyes. You need two dice, a board as in @fig:prime-game, and counters of two colours.

::: figure fig:prime-game {fig=s4-prime-game width=0.8}
The board of "Prime catch": the numbers that two dice can make, from 11 to 66. The two dice show 3 and 1, so the player can make 13 or 31.
:::

## How to play

Players: 2. Each player has counters of one colour.

1. On your turn, roll the two dice. Make a two digit number with them: one die gives the tens digit and the other gives the ones digit. With 3 and 1 you can make 13 or 31.
2. If you can make a prime that is not covered yet, say why it is prime. Then put a counter on it.
3. If neither number is a prime, or both primes are covered, you miss your turn.
4. The other player checks your reason. A wrong prime goes back.
5. When all the primes on the board are covered, the player with the most counters wins.

## Talk about the game

In @fig:prime-game the dice show 3 and 1. Both 13 and 31 are prime, so the player can choose. Which numbers on the board can never be prime, whatever you roll? Look at the column of 2, 4 and 6 in the ones place: these numbers are even. The column of 5 holds multiples of 5. So the primes can stand only in the columns of 1 and 3. There are eight primes on the board: 11, 13, 23, 31, 41, 43, 53 and 61.

::: example ex:prime-game-roll (A roll of 2 and 5)
A player rolls 2 and 5. Can she put a counter on the board?

*Answer.* She can make 25 or 52. 25 ends in 5, and $25 = 5 \times 5$. 52 is even, so $52 = 2 \times 26$. Neither is prime, so she misses her turn.
:::

::: pitfall pit:prime-game-33 (Two equal digits)
Kim rolls 3 and 3 and puts a counter on 33. But $33 = 3 \times 11$. A number with two equal digits, such as 22, 33 or 55, is a multiple of 11, so it is never prime on this board. Only 11 is prime.
:::

::: check chk:prime-game
1. A player rolls 1 and 4. Which numbers can she make? Which of them is prime?
2. Which rolls give no prime at all? Give two.
:::
