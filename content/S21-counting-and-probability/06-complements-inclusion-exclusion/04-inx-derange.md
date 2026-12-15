---
title: "Nobody gets their own name"
---

Now we come back to Secret Santa. Number the five friends from 1 to 5, and number their names on the cards in the same way. A draw is an arrangement of the 5 cards: friend 1 gets one card, friend 2 another card, and so on. The draw fails when some friend $i$ gets the card $i$.

::: definition def:inx-derangement (Derangement)
A **derangement** of the objects $1, 2, \dots, n$ is an arrangement of them in the places $1, 2, \dots, n$ in which no object is in its own place. We write $D_n$ for the number of derangements of $n$ objects.
:::

The draws of Secret Santa that do not fail are the derangements of 5 objects. Small cases can be listed. One object has no derangement, since it must go to its own place, so $D_1 = 0$. Two objects have one derangement, 2 1, so $D_2 = 1$. For three objects, write the arrangement as the list of the objects in the places 1, 2 and 3. Of the $3! = 6$ arrangements, only 2 3 1 and 3 1 2 move every object, so $D_3 = 2$. For larger $n$ a list is long, and inclusion-exclusion does the work.

## The count of the derangements

::: theorem thm:inx-derange (The number of derangements)
For each $n \ge 1$,
$$ D_n = n!\left(1 - \frac{1}{1!} + \frac{1}{2!} - \frac{1}{3!} + \dots + (-1)^n \frac{1}{n!}\right). $$
:::

::: proof
Let $U$ be the set of all $n!$ arrangements, and let $A_i$ be the set of the arrangements with the object $i$ in its own place. An arrangement is a derangement exactly when it is in none of the sets $A_1, \dots, A_n$. So by @prop:inx-complement, $D_n = n! - |A_1 \cup \dots \cup A_n|$.

Take $k$ of the sets, say for the objects $i_1, \dots, i_k$. An arrangement in all $k$ sets has these $k$ objects in their own places, and the other $n - k$ objects in any order in the other $n - k$ places. So the intersection has $(n - k)!$ elements, the same for each choice of $k$ sets. There are $\binom{n}{k}$ choices, so
$$ S_k = \binom{n}{k}(n - k)! = \frac{n!}{k!\,(n - k)!}\,(n - k)! = \frac{n!}{k!}. $$
By @thm:inx-principle, $|A_1 \cup \dots \cup A_n| = \frac{n!}{1!} - \frac{n!}{2!} + \dots + (-1)^{n-1}\frac{n!}{n!}$. Subtract this from $n! = \frac{n!}{0!}$, and take out the factor $n!$.
:::

For the five friends,
$$ D_5 = 120 - 120 + 60 - 20 + 5 - 1 = 44. $$
So 44 of the 120 draws do not fail, as we said at the start of the chapter. The other 76 draws fail, so a draw fails more often than it succeeds.

::: example ex:inx-d4 (Four letters in four envelopes)
A secretary puts 4 letters into 4 addressed envelopes at random. In how many ways does no letter go into its own envelope?

By @thm:inx-derange, $D_4 = 24 - 24 + 12 - 4 + 1 = 9$. A list confirms it. The derangements of 1 2 3 4 that start with 2 are 2 1 4 3, 2 3 4 1 and 2 4 1 3. Those that start with 3 are 3 1 4 2, 3 4 1 2 and 3 4 2 1. Those that start with 4 are 4 1 2 3, 4 3 1 2 and 4 3 2 1.
:::

## A number that settles down

The table gives $D_n$ and the fraction $\frac{D_n}{n!}$ of the arrangements that are derangements.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $D_n$ | 0 | 1 | 2 | 9 | 44 | 265 | 1854 | 14 833 |
| $\frac{D_n}{n!}$ | 0 | 0.5 | 0.3333 | 0.375 | 0.3667 | 0.3681 | 0.3679 | 0.3679 |

The fractions jump up and down, and they settle near 0.3679 fast, as @fig:inx-ratio shows. Each new term of the sum in @thm:inx-derange is smaller than the term before, and the signs alternate, so the sums swing round a limit with smaller and smaller steps. The limit is $\frac{1}{e} = 0.367879\ldots$, where $e$ is the [[number-e]] of S18. N1 Calculus proves this with the series of $e^x$. So whether 5 friends or 500 friends play Secret Santa, the draw succeeds about 37 times in 100.

::: figure fig:inx-ratio {fig=s21-inx-ratio width=0.8}
The fraction $\frac{D_n}{n!}$ of the arrangements of $n$ objects that move every object, for $n = 1$ to 10. The points jump above and below the dashed line at $\frac{1}{e} \approx 0.3679$, and from $n = 6$ on they are within 0.0002 of it.
:::

## Some objects in their own places

How many draws of Secret Santa give exactly one friend their own name? Choose the friend, in 5 ways. The other 4 friends must then all miss their own names, which is a derangement of 4 objects, in $D_4 = 9$ ways. So there are $5 \cdot 9 = 45$ such draws. The same argument proves the next rule.

::: proposition prop:inx-fixed (Exactly $k$ in their own places)
Let $0 \le k \le n$. The number of arrangements of $n$ objects with exactly $k$ objects in their own places is $\binom{n}{k} D_{n-k}$, where $D_0 = 1$.
:::

::: proof
Choose the $k$ objects that stay in their own places, in $\binom{n}{k}$ ways. The other $n - k$ objects must all leave their places, in $D_{n-k}$ ways. Each arrangement with exactly $k$ objects in their own places comes from exactly one such choice, so the [[multiplication-principle]] gives the count. For $k = n$ the arrangement that moves nothing is counted once, which is why $D_0 = 1$.
:::

For 5 friends, the numbers of draws with exactly 0, 1, 2, 3, 4 and 5 own names are 44, 45, 20, 10, 0 and 1. Their sum is 120, as it must be. No draw gives exactly 4 friends their own names: if 4 friends have their own names, the last card is the name of the fifth friend.

::: pitfall pit:inx-each-avoids (Each friend avoids one card)
Ben says: "Each of the 5 friends must avoid one card, so each has 4 choices, and there are $4^5 = 1024$ good draws." This is more than all 120 draws. The choices are not free: the friends draw from the same five cards, and each card goes to exactly one friend. The multiplication principle needs the same number of choices at each step whatever came before, and here the choices left depend on the earlier draws.
:::

::: check chk:inx-derange
1. Use @thm:inx-derange to find $D_6$.
2. Write all 6 arrangements of 1 2 3, and mark the derangements. Check that $D_3 = 2$.
3. Six students swap their tests at random for marking. In how many ways does exactly one student get their own test?
4. Why is $D_n$ close to $\frac{n!}{e}$ for large $n$? Compute $\frac{6!}{e}$ and compare it with $D_6$.
:::
