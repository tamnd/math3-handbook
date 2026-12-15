---
title: "Each term is the mean of its neighbours"
---

Take three neighbouring terms of an arithmetic sequence, such as $11, 15, 19$. The middle term is halfway between the other two: $15 = \frac{11 + 19}{2}$. This is true in every arithmetic sequence, and it gives a second test.

## The middle term

::: proposition prop:ari-mean (The middle term)
Three numbers $a, b, c$ are neighbouring terms of an arithmetic sequence, in this order, if and only if
$$ b = \frac{a + c}{2}. $$
:::

::: proof
The numbers $a, b, c$ are neighbouring terms of an arithmetic sequence exactly when the two steps are equal, $b - a = c - b$. Add $a + b$ to both sides: this is the same as $2b = a + c$, and so the same as $b = \frac{a + c}{2}$.
:::

So the middle term is the [[mean]] of its two neighbours. The mean of two numbers is also called their arithmetic mean, and this fits the name of the sequence. On a number line, $b$ is the midpoint of $a$ and $c$, as in @fig:ari-mean (a).

::: figure fig:ari-mean {fig=s20-ari-mean width=1}
(a) Three neighbouring terms $a, b, c$ on a number line: $b$ is the midpoint, with a step $d$ on each side. (b) The terms $2, 3.5, 5, 6.5, 8, 9.5$ in pairs from the two ends. Each pair stacks to the same height 11.5.
:::

From @prop:ari-mean we get a test for a whole sequence: a sequence is arithmetic exactly when each term from the second on is the mean of its two neighbours. Indeed, $a_n = \frac{a_{n-1} + a_{n+1}}{2}$ means $a_n - a_{n-1} = a_{n+1} - a_n$, so all the differences are equal.

::: example ex:ari-three-numbers (Three numbers)
Three numbers form an arithmetic sequence. Their sum is 27 and their product is 585. Find them.

Call the middle number $a$ and the step $d$, so the numbers are $a - d, a, a + d$. This choice makes the sum easy: $(a - d) + a + (a + d) = 3a = 27$, so $a = 9$. The product is $(9 - d) \cdot 9 \cdot (9 + d) = 9(81 - d^2) = 585$. So $81 - d^2 = 65$, $d^2 = 16$, and $d = 4$ or $d = -4$. Both give the numbers $5, 9, 13$, in one order or the other.
:::

## Pairs from the two ends

In @fig:ari-mean (b) the first and the last term add up to 11.5, and so do the second and the fifth, and the third and the fourth. Moving one place in from each end adds $d$ on one side and takes $d$ away on the other side, so the sum stays the same.

::: proposition prop:ari-pairs (Pairs with the same sum)
In an arithmetic sequence, if $m + n = k + l$, then $a_m + a_n = a_k + a_l$. In particular, $a_{n-j} + a_{n+j} = 2a_n$ for $1 \le j < n$.
:::

::: proof
By @prop:ari-nth,
$$ a_m + a_n = 2a_1 + (m - 1)d + (n - 1)d = 2a_1 + (m + n - 2)d. $$
The right side depends only on $m + n$. So $a_k + a_l = 2a_1 + (k + l - 2)d$ is the same number when $k + l = m + n$. For the second claim, note that the indices $n - j$ and $n + j$ add up to $n + n$.
:::

In a list $a_1, a_2, \dots, a_N$, the pairs $a_1 + a_N$, $a_2 + a_{N-1}$, $a_3 + a_{N-2}$, and so on, all have the same sum, because their indices add up to $N + 1$. Chapter 3 turns this fact into a fast way to add up a whole list.

## Numbers in between

Sometimes we know the two ends and want equal steps between them. Suppose that we put $k$ numbers between $a$ and $b$ so that the $k + 2$ numbers form an arithmetic sequence. From $a$ to $b$ there are then $k + 1$ steps, so by @prop:ari-two-terms,
$$ d = \frac{b - a}{k + 1}. $$
For example, to put 4 numbers between 3 and 18 we take $d = \frac{18 - 3}{5} = 3$. The numbers are $6, 9, 12, 15$. With $k = 1$ we get $d = \frac{b - a}{2}$, and the one number in between is $a + \frac{b - a}{2} = \frac{a + b}{2}$, the mean of @prop:ari-mean.

::: example ex:ari-stairs (Equal steps)
The floors of a house are 315 cm apart. A builder wants a flight of 18 stairs, all of the same height. How high is each step, and how high above the lower floor is the top of step 10?

The heights of the step tops form an arithmetic sequence from 0 (the lower floor) to 315 (the upper floor), with 18 steps between them. So each step is $\frac{315}{18} = 17.5$ cm high (@fig:ari-stairs). The top of step $n$ is $17.5n$ cm above the floor, and the top of step 10 is 175 cm above it.
:::

::: figure fig:ari-stairs {fig=s20-ari-stairs width=0.55}
A flight of 18 equal stairs from one floor to the next, 315 cm higher. Each step is 17.5 cm high, and the heights of the step tops form an arithmetic sequence.
:::

::: check chk:ari-middle
1. Find $x$ so that $7, x, 21$ is part of an arithmetic sequence.
2. Are $\frac13, \frac12, \frac23$ neighbouring terms of an arithmetic sequence?
3. In an arithmetic sequence, $a_3 + a_{15} = 50$. Find $a_9$ and $a_7 + a_{11}$.
4. Put 3 numbers between $-2$ and 10 to make an arithmetic sequence.
:::
