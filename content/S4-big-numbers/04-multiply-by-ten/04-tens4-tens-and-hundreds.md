---
title: Tens times hundreds
---

In S3 you found $3 \times 40$: it is $3 \times 4 = 12$ tens, which is 120. In this section both numbers end in zeros, as in $30 \times 400$.

## Blocks of a thousand

Look at @fig:tens4-array. It shows a rectangle 400 long and 30 high, as in S3, Chapter 9. Cut 400 into 4 parts of 100, and 30 into 3 parts of 10. You get 3 rows of 4 blocks.

::: figure fig:tens4-array {fig=s4-tens4-array width=0.85}
A rectangle 400 long and 30 high, cut into 3 rows and 4 columns of blocks. Each block is 10 by 100, so it is 1000. There are $3 \times 4 = 12$ blocks: $12\,000$.
:::

Each block is 10 by 100, so it is $10 \times 100 = 1000$. There are $3 \times 4 = 12$ blocks. So the rectangle is 12 thousands: $30 \times 400 = 12\,000$.

::: proposition prop:tens4-multiples (Multiply the digits, then the tens)
To multiply two numbers that end in zeros, such as $30 \times 400$, multiply the numbers in front of the zeros: $3 \times 4 = 12$. Then multiply by 10 for each 0 at the end of the two numbers. Here there are three zeros: $12 \times 1000 = 12\,000$.
:::

::: proof (Why it works)
30 is 3 tens and 400 is 4 hundreds. In @fig:tens4-array, the 3 tens cut the rectangle into 3 rows, and the 4 hundreds cut it into 4 columns. So there are $3 \times 4$ blocks, and each block is $10 \times 100 = 1000$. The three zeros of 10 and 100 are the three zeros of 30 and 400.
:::

::: example ex:tens4-multiples (Tens times hundreds)
Find (a) $20 \times 300$, (b) $60 \times 700$ and (c) $200 \times 3000$.

*Answer.* (a) $2 \times 3 = 6$, and three zeros: 6000. (b) $6 \times 7 = 42$, and three zeros: $42\,000$. (c) $2 \times 3 = 6$, and five zeros: $600\,000$.
:::

::: pitfall pit:tens4-table-zero (A zero from the table)
Ben writes $50 \times 40 = 200$. He found $5 \times 4 = 20$ and put one 0 after it. But 50 and 40 have two zeros, so 20 needs two more zeros: $50 \times 40 = 2000$. The 0 of 20 comes from the table, and it is not one of the two zeros.
:::

## Game: Zero cards

Players: 2 or more. You need cards with the digits 1 to 9, and for each player a card "0" and a card "00". The target is $10\,000$.

1. Each player takes three digit cards.
2. Choose two of your digit cards. Put your 0 card behind one of them and your 00 card behind the other. You get two numbers, such as 30 and 400.
3. Multiply your two numbers and say the product.
4. The player whose product is nearest to $10\,000$ wins the round.
5. Put the digit cards back, mix them, and play again.

@fig:tens4-game shows a round of the game.

::: figure fig:tens4-game {fig=s4-tens4-game width=0.95}
(a) Ben chose the cards 3 and 4: $30 \times 400 = 12\,000$, which is 2000 more than the target. (b) Kim chose the cards 2 and 5: $20 \times 500 = 10\,000$, right on the target.
:::

In this round, Ben had the cards 3, 4 and 7. He chose 3 and 4, because $3 \times 4 = 12$ is near 10. Kim had 2, 5 and 8, and $2 \times 5 = 10$. Kim wins this round.

Talk about the game. Does it matter which digit gets the 00 card? Try $30 \times 400$ and $300 \times 40$. Which two digits should you choose to come near $10\,000$?

::: check chk:tens4-tens-and-hundreds
1. Find $40 \times 200$ and $90 \times 300$.
2. Find $50 \times 60$ and $500 \times 60$.
3. In the game, Lan has the cards 3, 6 and 9. Which two cards should she choose?
:::
