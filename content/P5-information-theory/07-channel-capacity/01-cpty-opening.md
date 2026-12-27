---
title: A bad typewriter
---

Let $X$ be the key and $Y$ the printed letter. If the reader knows the key, the output is one of two letters with equal chances. So $H(Y \mid X) = 1$ for each law of the keys, and by @eq:mutu-forms
$$ I(X; Y) = H(Y) - H(Y \mid X) = H(Y) - 1 . $$ {#eq:cpty-typewriter}

Take every second key with the chance $\frac1{13}$. All 26 letters are printed with the chance $\frac1{26}$. So $H(Y) = \log 26$ and
$$ I(X; Y) = \log 26 - 1 = \log 13 = 3.70 . $$

Now press all 26 keys equally often. The output is again uniform, and @eq:cpty-typewriter gives the same number $\log 13$. With twice as many keys the sender puts $\log 26 = 4.70$ bits into the machine, and one bit is lost.

Can another law do better? No. The output has 26 letters, so $H(Y) \le \log 26$ by @thm:entr-bounds, for each law of the keys. By @eq:cpty-typewriter the information is at most $\log 13$. This closes the question for one stroke. For many strokes the sender could choose whole words, with letters that depend on each other. @sec:cpty-composition shows that this does not help either: $n$ strokes carry at most $n \log 13$ bits.

## A noisy bit

The typewriter is a lucky case, because 13 of its keys are never confused. Most channels have no such keys. Let a bit arrive wrong with the chance 0.1. Both outputs are possible for both inputs, so no output is ever certain proof of the input.

A natural plan is to repeat. Send each bit three times and let the majority decide. The decision is wrong if two or three copies are wrong, and the chance for this is
$$ 3 \cdot 0.1^2 \cdot 0.9 + 0.1^3 = 0.028 . $$
With five copies it is 0.00856. The errors get rare, but we pay with time. Three copies use the channel three times for one bit, and five copies use it five times. If the error has to go to 0 in this way, the number of bits for each use goes to 0 as well.

The formula tells another story. A fair input bit has $I(X; Y) = 1 - h(0.1) = 0.531$ for this channel (@ex:mutu-noisy-bit), and we shall see that no other input law gives more. If information behaves like a liquid, then about 0.531 bits for each use should arrive, with errors as rare as we like. That is far more than $\frac13$ or $\frac15$. Chapter 9 proves that this is possible, and Chapter 8 proves that nothing above 0.531 is possible. Both need the number that we study here.

::: check chk:cpty-opening
1. A typewriter with 26 keys prints the letter of the key, the next one, or the one after it, each with the chance $\frac13$. How large can $I(X; Y)$ be?
2. How many keys of this machine can you use so that the reader is never in doubt? Compare $\log$ of this number with part 1.
:::
