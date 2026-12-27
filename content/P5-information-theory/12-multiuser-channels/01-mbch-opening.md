---
title: Two talk at once
---

Anna and Ben each want to send bits to one receiver. In each step both send a 0 or a 1, and the receiver sees only the sum. It is 0, 1 or 2. For 0 the receiver knows that both sent a 0, and for 2 that both sent a 1. For the sum 1 it knows that the bits differ, but not whose bit is the 1.

The careful plan is to take turns. While Ben sends a 0, the sum is Anna's bit, and in the next step it is Ben's bit. Then one bit in all arrives in each step, without any error.

What if both talk all the time? Let the bits be independent and fair. The sums 0, 1 and 2 have the chances $\frac14$, $\frac12$ and $\frac14$, as in @fig:mbch-adder. So the sum has the entropy 1.5 bits, and it is fixed by the two bits. By @ex:mutu-two-bits the receiver learns 1.5 bits about the pair in each step. This is half a bit more than with turns.

But these 1.5 bits are not a message yet. Half of the sums are 1, and then the receiver does not know who sent what. Can Anna and Ben choose their words so that nearly everything can be read at the end? They cannot talk to each other, and each of them knows only one of the two messages.

A small code shows that something can be won. In two steps Anna sends one of the words 00 and 11, and Ben sends one of the words 00, 01 and 10. The six possible sums are
$$ 00, \; 01, \; 10, \; 11, \; 12, \; 21 . $$ {#eq:mbch-six-sums}
They are all different. So the receiver finds both words without any error. In two steps it gets one of six pairs, and this is $\frac12 \log 6 = 1.292$ bits for each step.

This chapter answers three questions.

1. *Which pairs of rates can two senders reach at the same time?* The answer is no longer a number but a set in the plane (@sec:mbch-mac to @sec:mbch-mac-converse). For the sum of two bits it contains pairs with $R_1 + R_2 = 1.5$, and nothing above. @sec:mbch-gaussian-mac has two radio senders with normal noise.
2. *What about one sender and two receivers?* A transmitter wants to tell a near receiver one thing and a far one another. @sec:mbch-broadcast to @sec:mbch-degraded-converse solve the case in which one receiver is a noisy copy of the other.
3. *What about general networks?* There the answers stop early. @sec:mbch-open says what is known at the end of 2026.

::: check chk:mbch-opening
1. Anna sends 11 and Ben sends 01 in the code of @eq:mbch-six-sums. What does the receiver see, and how does it find both words?
2. Can Ben's list get the fourth word 11 as well?
3. Anna sends fair bits, and Ben always sends 1. How many bits does the receiver learn in each step?
:::
