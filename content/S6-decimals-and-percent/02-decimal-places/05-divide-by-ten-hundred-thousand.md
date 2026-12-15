---
title: Dividing by 10, 100 and 1000
---

Division by 10 undoes multiplication by 10. So if the digits move to the left when we multiply, they move to the right when we divide.

## The digits move to the right

Look at @fig:dpl-divide-chart. Each row is the row above divided by 10. Each digit moves one place to the right. When the digits pass the point, we write zeros in the empty places between the point and the first digit.

::: figure fig:dpl-divide-chart {fig=s6-dpl-divide-chart width=1}
A place value chart with the rows 45, 4.5, 0.45 and 0.045. Each row is the row above divided by 10. Arrows join each digit to the same digit one place to the right. Zeros fill the empty places before the digits.
:::

::: proposition prop:dpl-divide-power (Dividing by 10, 100 and 1000)
To divide a decimal by 10, move each digit one place to the right. To divide by 100, move each digit two places to the right. To divide by 1000, move each digit three places to the right. Put zeros in the empty places between the point and the digits.
:::

::: proof (Why it works)
A division asks for the number that we multiply to get back. If we move the digits of 45 one place to the right, we get 4.5. By @prop:dpl-times-power, $10 \times 4.5 = 45$, because the digits move back one place to the left. So $45 \div 10 = 4.5$. The same reason works for 100 and 1000, with two and three places. We can also see it with fractions: dividing by 10 is finding $\frac{1}{10}$ of the number, and $\frac{1}{10}$ of 4 tens is 4 ones.
:::

::: example ex:dpl-one-sheet (How thick is one sheet?)
A packet of 1000 sheets of a thicker paper is 96 mm high. How thick is one sheet? Find $96 \div 1000$. The 9 is in the tens and moves three places to the right, to the hundredths. The 6 moves from the ones to the thousandths. The ones and the tenths are empty, so we write zeros there: $96 \div 1000 = 0.096$. One sheet is 0.096 mm thick, a little less than 0.1 mm.
:::

::: example ex:dpl-whole-divided (A whole number divided by 100)
Find $3 \div 100$. Think of 3 as 3.00. The 3 moves two places to the right, from the ones to the hundredths. So $3 \div 100 = 0.03$. Check: $100 \times 0.03 = 3$.
:::

::: pitfall pit:dpl-missing-zeros (The zeros that hold places)
Ben writes $3 \div 100 = 0.3$. But $100 \times 0.3 = 30$, not 3. He moved the 3 only one place. Count the places as you move the digits, and fill each empty place with a 0. A check with multiplication finds the error.
:::

## Game: Which card?

A game for two players. Make six operation cards: $\times 10$, $\times 100$, $\times 1000$, $\div 10$, $\div 100$ and $\div 1000$. Make number cards with decimals such as 4.8, 0.36, 25, 7.05 and 0.009. @fig:dpl-game-cards shows some of the cards.

::: figure fig:dpl-game-cards {fig=s6-dpl-game-cards width=0.85}
The six operation cards, shaded. Under them, the number card 4.8, a card face down and the answer 0.048.
:::

1. Put the number cards face down in a pile. Player A takes the top number card and shows it.
2. Player A picks one operation card and keeps it secret. Player A works out the answer and writes it on paper. Then Player A puts the card face down, as in the picture.
3. Player B must name the hidden card. For 4.8 and 0.048, the card is $\div 100$, because each digit moved two places to the right.
4. If Player B is right, Player B scores 1 point. If Player A wrote a wrong answer, Player B scores 2 points.
5. Swap roles. The first player to reach 10 points wins.

Play it again with three operation cards in a row, such as $\times 100$ and then $\div 1000$. Can you find one card that does the work of both?

::: check chk:dpl-divide
1. Find $72 \div 10$, $72 \div 100$ and $72 \div 1000$.
2. Find $5.6 \div 100$.
3. 1000 grains of rice have a mass of 25 g. What is the mass of one grain?
:::
