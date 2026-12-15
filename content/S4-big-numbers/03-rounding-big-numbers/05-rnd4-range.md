---
title: Which numbers round to it?
---

The newspaper says "about $25\,000$ people". How many people can have come? Many numbers round to $25\,000$.

## The numbers that round to 4400

Which whole numbers round to 4400 to the nearest hundred? Look at @fig:s4-rnd4-range.

::: figure fig:s4-rnd4-range {fig=s4-rnd4-range width=1}
The numbers from 4350 to 4449, in the band, round to 4400. 4349 rounds down to 4300, and 4450 rounds up to 4500.
:::

The smallest one is the middle on the left, 4350, because the middle rounds up. 4349 is before that middle, so it rounds to 4300. The biggest one is 4449. The next number, 4450, is the middle on the right, and it rounds up to 4500. So the numbers that round to 4400 are 4350, 4351, and so on up to 4449. That is 100 numbers.

::: proposition prop:rnd4-range (The numbers that round to a number)
Round to the nearest ten, hundred, thousand, and so on, and call half of that place the half step. A whole number rounds to a number $R$ if it is $R$ minus the half step or more, and less than $R$ plus the half step.
:::

For the nearest hundred, the half step is 50. So the numbers that round to 4400 go from $4400 - 50 = 4350$ up to the number before $4400 + 50 = 4450$, as in @fig:s4-rnd4-range.

::: proof (Why it works)
The middle on the left of $R$ is $R$ minus the half step, and it rounds up to $R$, because the middle rounds up. The numbers from there up to $R$ are nearer to $R$. The middle on the right of $R$ is $R$ plus the half step, and it rounds up past $R$. So the numbers that round to $R$ start at $R$ minus the half step, and they stop one before $R$ plus the half step.
:::

::: example ex:rnd4-match (How many people came?)
To the nearest thousand, $25\,000$ people came to a match. What is the smallest number of people that came? What is the biggest?

*Answer.* For the nearest thousand, the half step is 500. The smallest number is $25\,000 - 500 = 24\,500$. The biggest number is one less than $25\,000 + 500 = 25\,500$, so it is $25\,499$. The $24\,873$ people of the board are in this range.
:::

## Rounded numbers in the news

News and books often give rounded numbers. @fig:s4-rnd4-news shows three of them with the exact numbers.

::: figure fig:s4-rnd4-news {fig=s4-rnd4-news width=1}
Three rounded numbers and the exact numbers: about $25\,000$ people for $24\,873$, about 3 million people for $3\,040\,500$, and about 1200 m for 1187 m.
:::

When you read a rounded number, ask: to which place is it rounded? "About 3 million" is to the nearest million. So the city has from $2\,500\,000$ people up to $3\,499\,999$ people. "About 1200 m" is to the nearest hundred, so the bridge is from 1150 m up to 1249 m long.

::: pitfall pit:rnd4-exact (A rounded number is not exact)
Lan reads "about $25\,000$ people" and says that $25\,000$ people came. But the word "about" tells you that the number is rounded. On the board, $24\,873$ people came. A rounded number tells you which numbers the exact number can be, not the exact number.
:::

## Game: Round to the target

A game for two players. You need ten cards with the digits 0 to 9, and paper.

1. Choose a target together, for example 5000 to the nearest thousand.
2. Mix the cards. Each player takes four cards and makes a four-digit number with them, as in @fig:s4-rnd4-game.
3. If the number rounds to the target, you get one point. If your number is also nearer to the target than the number of the other player, you get one more point.
4. Put the cards back and play again. The first player with 10 points wins.

::: figure fig:s4-rnd4-game {fig=s4-rnd4-game width=1}
(a) The cards 4, 9, 5 and 1, and the target 5000 to the nearest thousand. (b) The numbers from 4500 to 5499 round to 5000. The best number from the cards is 4951, only 49 from the target.
:::

With the cards in @fig:s4-rnd4-game, 4951, 5149 and 5194 all round to 5000, but 4951 is the nearest one.

::: check chk:rnd4-range
1. Which is the smallest whole number that rounds to 7000 to the nearest thousand? Which is the biggest?
2. To the nearest ten, a number rounds to 80. Can the number be 84? Can it be 85?
3. A sign says that a path is about 300 m long, to the nearest hundred. Can it be 349 m long? Can it be 350 m long?
:::
