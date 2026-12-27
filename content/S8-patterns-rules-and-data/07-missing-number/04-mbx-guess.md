---
title: Guess, check and improve
---

Kim thinks of a number. She multiplies it by itself, and then she adds the number. She gets 90. What is her number? The equation is $\square \times \square + \square = 90$. Here the box is in three places, so there is no single step to undo. Ben uses another method: guess, check and improve. He puts a guess in the box and works out the left side. If the result is too small, he tries a bigger number. If it is too big, he tries a smaller number. @fig:mbx-guess shows his guesses.

::: figure fig:mbx-guess {fig=s8-mbx-guess width=1}
Guess, check and improve for $\square \times \square + \square = 90$. (a) The table of the guesses and their results. (b) The four guesses on a number line: 5, then 10, then 8, then 9. Each check shows whether the next guess must be bigger or smaller.
:::

His first guess is 5: $5 \times 5 + 5 = 30$, which is too small. His second guess is 10: $10 \times 10 + 10 = 110$, which is too big. So the number is between 5 and 10. He tries 8: $64 + 8 = 72$, too small. He tries 9: $81 + 9 = 90$. That is right, so Kim's number is 9.

Why does "too small" ask for a bigger guess? A bigger number in the box makes each part of the left side bigger, so the result grows with the guess, as in @prop:mbx-one-answer. So each check tells you which way to go.

::: example ex:mbx-card (A card of 40 squares)
A card is a rectangle. Its length is 3 cm more than its width, and it is covered by exactly 40 squares of side 1 cm. How wide is it? Guess the width, add 3 to get the length, and multiply them, as in @fig:mbx-card. Guess 4: $4 \times 7 = 28$, too small. Guess 6: $6 \times 9 = 54$, too big. Guess 5: $5 \times 8 = 40$. The card is 5 cm wide and 8 cm long.
:::

::: figure fig:mbx-card {fig=s8-mbx-card width=1}
Three guesses for the card. Each rectangle is 3 cm longer than it is wide. (a) Width 4: 28 squares. (b) Width 6: 54 squares. (c) Width 5: 40 squares, which is right.
:::

::: pitfall pit:mbx-wild (Guess without a plan)
Ben's friend tries 3, then 20, then 7, and never looks at the results. Each check tells you which way to go. Keep your next guess between the last guess that was too small and the last guess that was too big.
:::

::: check chk:mbx-guess
1. Find the box: $\square \times \square = 144$.
2. Use guess, check and improve: $\square \times \square + \square = 56$.
3. Two whole numbers next to each other, such as 6 and 7, multiply to 132. What are they?
:::
