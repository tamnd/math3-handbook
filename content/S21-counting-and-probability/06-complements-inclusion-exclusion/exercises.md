---
title: Exercises
---

::: exercise exr:inx-codes {level=1}
A code has 5 digits, from 00000 to 99999. How many codes (a) contain at least one 0, (b) contain at least one even digit, (c) do not have all five digits equal?
:::

::: exercise exr:inx-committee {level=1}
A club has 8 women and 6 men. A committee of 5 members is chosen. How many committees (a) have at least one woman, (b) have at least one woman and at least one man?
:::

::: exercise exr:inx-venn-fill {level=1}
Of 100 students, 45 study biology, 38 study physics, and 15 study both. Draw the Venn diagram with the number of students in each region. How many students study neither subject? How many study physics and not biology?
:::

::: exercise exr:inx-divisible {level=1}
How many of the numbers from 1 to 500 are divisible by 3 or by 7? How many are divisible by neither?
:::

::: exercise exr:inx-three-sets {level=1}
The sets $A$, $B$ and $C$ have $|A| = 20$, $|B| = 15$ and $|C| = 12$. Also $|A \cap B| = 6$, $|A \cap C| = 5$, $|B \cap C| = 4$ and $|A \cap B \cap C| = 2$. Find $|A \cup B \cup C|$.
:::

::: exercise exr:inx-d7 {level=1}
Use @thm:inx-derange to find $D_7$. What fraction of the arrangements of 7 objects are derangements? Compare it with $\frac{1}{e}$.
:::

::: exercise exr:inx-lan {level=2}
In @pit:inx-double Lan found 999 600 hands, and the right count is 886 656. Show that Lan's method makes a hand with exactly $k$ aces $k$ times. Use the table of @sec:inx-complement to explain the difference 112 944.
:::

::: exercise exr:inx-dice {level=2}
Three dice, red, white and blue, are rolled. Of the $6^3 = 216$ outcomes, how many show (a) at least one 6, (b) at least one 6 and at least one 1?
:::

::: exercise exr:inx-row {level=2}
Six people, among them Ann and Bao, sit in a row of 6 chairs. In how many ways (a) do Ann and Bao not sit next to each other, (b) is Ann not in the first chair and Bao not in the last chair?
:::

::: exercise exr:inx-bits {level=2}
A string of 8 bits is a string of 8 digits, each 0 or 1. How many strings of 8 bits contain at least two digits 1?
:::

::: exercise exr:inx-coprime {level=2}
The number 210 is $2 \cdot 3 \cdot 5 \cdot 7$. How many of the numbers from 1 to 210 are divisible by none of 2, 3, 5 and 7? Use the inclusion-exclusion principle for four sets.
:::

::: exercise exr:inx-toys {level=2}
Six different toys are given to 3 children, and a child can get any number of toys. In how many ways does each child get at least one toy?
:::

::: exercise exr:inx-six-friends {level=2}
Six friends play Secret Santa. In how many draws do exactly 2 friends get their own names? In how many draws does at least one friend get their own name?
:::

::: exercise exr:inx-recurrence {level=3}
Prove that $D_n = (n - 1)(D_{n-1} + D_{n-2})$ for $n \ge 3$, by a count. Check the rule with the table of @sec:inx-derange.
:::

::: exercise exr:inx-exactly-one {level=3}
Prove that the number of elements that are in exactly one of the sets $A$, $B$ and $C$ is
$$ |A| + |B| + |C| - 2\left(|A \cap B| + |A \cap C| + |B \cap C|\right) + 3|A \cap B \cap C|. $$
:::

::: exercise exr:inx-squares-cubes {level=3}
How many of the numbers from 1 to 1000 are neither a square nor a cube of a whole number?
:::

::: exercise exr:inx-couples {level=4}
Four married couples sit in a row of 8 chairs. In how many ways can they sit so that no husband sits next to his wife?
:::

::: exercise exr:inx-parity {level=4}
(a) Use @thm:inx-derange to prove that $D_n = n D_{n-1} + (-1)^n$ for $n \ge 2$.

(b) Prove that $D_n$ is even when $n$ is odd, and odd when $n$ is even.
:::

## Talk about it

1. Lan's method in @pit:inx-double feels natural, and many people make the same mistake. Why does "first choose one ace" feel safe? How can you test a method of counting before you trust it?
2. When is complementary counting easier than a direct count? Find a problem where it is not easier.
3. In the proof of @thm:inx-three, we count how many times each element is counted. Explain this idea to a friend with the numbers from 1 to 30 and the sets of the multiples of 2, 3 and 5.
4. Project. Play Secret Santa with 5 cards many times, or ask each person in a class of 30 to mix 5 numbered cards and deal them in a row. Record whether some card lands in its own place. Compare the fraction of deals with no card in its own place with $\frac{44}{120} \approx 0.37$. Then do the same with 10 cards. Does the fraction change?
