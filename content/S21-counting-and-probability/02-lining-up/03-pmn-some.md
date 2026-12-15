---
title: "Some of the objects in order"
---

Eight runners run in a final. The first three get a gold, a silver and a bronze medal. In how many ways can the medals go to the runners, if there are no ties?

The gold medal can go to any of the 8 runners. For each winner of gold, the silver medal can go to any of the 7 other runners. Then the bronze medal can go to any of the 6 runners who are left. By @cor:mpr-steps there are $8 \cdot 7 \cdot 6 = 336$ ways. Here we put only 3 of the 8 runners in order.

::: definition def:pmn-permutation (Permutation of k objects from n)
Let $S$ be a set of $n$ objects, and let $0 \le k \le n$. A **permutation** of $k$ objects from $S$ is a list of $k$ different objects of $S$, in order.
:::

The results of the final are the permutations of 3 objects from the set of 8 runners. An arrangement of $S$, as in @sec:pmn-orders, is a permutation of all the $n$ objects of $S$.

## The number of permutations

::: theorem thm:pmn-some (Number of permutations)
Let $0 \le k \le n$. The number of permutations of $k$ objects from a set of $n$ objects is
$$ n \cdot (n - 1) \cdots (n - k + 1) = \frac{n!}{(n - k)!}. $$
The product on the left has $k$ factors. For $k = 0$ it is the empty product, which is 1.
:::

::: proof
Fill the $k$ places of the list from the left. For each way to fill the first $j - 1$ places, the place $j$ can take any of the $n - (j - 1)$ objects that are not used yet. By @cor:mpr-steps the number of lists is the product of the numbers $n, n - 1, \dots, n - k + 1$. For $k = 0$ there is one list, the empty list.

For the second form, write $n!$ as the product of the factors from $n$ down to $n - k + 1$ and the factors from $n - k$ down to 1:
$$ n! = \bigl(n \cdot (n - 1) \cdots (n - k + 1)\bigr) \cdot (n - k)!. $$
Divide both sides by $(n - k)!$.
:::

For $k = n$ the theorem gives $\frac{n!}{0!} = n!$, the number of arrangements. For $k = 1$ it gives $n$, because a list of one object is one object.

The two forms of the count have different uses. The product is better for a computation: the permutations of 3 objects from 100 number $100 \cdot 99 \cdot 98 = 970\,200$, and nobody needs to compute $100!$. The quotient of factorials is better for algebra, as in Chapter 3.

::: example ex:pmn-officers (Officers of a club)
A club of 20 members elects a president, a secretary and a treasurer. These are three different people. In how many ways can the club fill the three posts?

A result is a list of 3 different members: first the president, then the secretary, then the treasurer. The order matters, because Ana as president and Bo as secretary is not the same result as Bo as president and Ana as secretary. By @thm:pmn-some there are $20 \cdot 19 \cdot 18 = 6840$ results.
:::

::: example ex:pmn-digits (Numbers with different digits)
How many numbers of 4 digits can you make from the digits 1 to 9, if no digit repeats?

A number is a permutation of 4 digits from the 9 digits. So there are $9 \cdot 8 \cdot 7 \cdot 6 = 3024$ numbers. Compare @ex:mpr-codes, where the digit 0 was also allowed.
:::

## When the order does not matter

::: pitfall pit:pmn-order-matters (A group is not a list)
"Three of the 8 runners go on to the next race. In how many ways can the three be chosen?" The answer is not 336. A group of three runners, such as $\{A, B, C\}$, appears in the list of permutations 6 times, as $ABC$, $ACB$, $BAC$, $BCA$, $CAB$ and $CBA$. So the number of groups is $\frac{336}{6} = 56$. Use permutations only when the order of the chosen objects matters. Chapter 3 counts the groups.
:::

::: check chk:pmn-some
1. In how many ways can the first two places of a race of 5 runners be filled, with no ties?
2. Compute the number of permutations of 2 objects from 10 and of 10 objects from 10.
3. How many strings of 3 different letters from the 26 letters A to Z are there?
4. Which of these counts uses permutations: (a) the codes of 4 different digits for a lock, (b) the teams of 3 players from a class?
:::
