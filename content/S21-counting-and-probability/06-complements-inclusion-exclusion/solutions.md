---
title: Solutions
---

## Check yourself

::: answer chk:inx-complement
1. The codes with no 0 and no 1 have 8 choices for each digit, so there are $8^4 = 4096$ of them. So $10\,000 - 4096 = 5904$ codes have a 0 or a 1.
2. $26^5 - 21^5 = 11\,881\,376 - 4\,084\,101 = 7\,797\,275$.
3. $\binom{22}{5} - \binom{10}{5} = 26\,334 - 252 = 26\,082$.
4. A team of two girls and a boy, such as Ann, Bea and Cal, comes twice: once with Ann as the first girl and once with Bea. A team of three girls comes three times. The right answer is $\binom{10}{3} - \binom{5}{3} = 120 - 10 = 110$.
:::

::: answer chk:inx-two
1. $32 + 21 - 10 = 43$ people have a cat or a dog, so $50 - 43 = 7$ have neither. The regions hold 22 (only a cat), 10 (both), 11 (only a dog) and 7 (neither).
2. There are 50 multiples of 4 and 33 multiples of 6. A number is divisible by both 4 and 6 exactly when it is divisible by 12, and there are 16 multiples of 12. So $50 + 33 - 16 = 67$.
3. $|A \cap B| = |A| + |B| - |A \cup B| = 12 + 9 - 17 = 4$.
4. $5 \cdot 26 \cdot 26 = 3380$ strings start with a vowel, 3380 end with a vowel, and $5 \cdot 26 \cdot 5 = 650$ do both. So $3380 + 3380 - 650 = 6110$.
:::

::: answer chk:inx-three
1. There are 60, 40 and 24 multiples of 2, 3 and 5, then 20, 12 and 8 multiples of 6, 10 and 15, and 4 multiples of 30. So $60 + 40 + 24 - 20 - 12 - 8 + 4 = 88$ numbers are divisible by 2, 3 or 5, and $120 - 88 = 32$ are divisible by none.
2. $30 + 25 + 20 - 10 - 8 - 6 + 3 = 54$ people speak at least one language, so $60 - 54 = 6$ speak none.
3. $3^4 - 3 \cdot 2^4 + 3 \cdot 1^4 = 81 - 48 + 3 = 36$.
4. $|A \cup B \cup C \cup D| = |A| + |B| + |C| + |D| - |A \cap B| - |A \cap C| - |A \cap D| - |B \cap C| - |B \cap D| - |C \cap D| + |A \cap B \cap C| + |A \cap B \cap D| + |A \cap C \cap D| + |B \cap C \cap D| - |A \cap B \cap C \cap D|$. It has $4 + 6 + 4 + 1 = 15$ terms.
:::

::: answer chk:inx-derange
1. $D_6 = 720 - 720 + 360 - 120 + 30 - 6 + 1 = 265$.
2. The arrangements are 1 2 3, 1 3 2, 2 1 3, 2 3 1, 3 1 2 and 3 2 1. Only 2 3 1 and 3 1 2 move every object.
3. Choose the student, in 6 ways. The other 5 tests form a derangement, in $D_5 = 44$ ways. So there are $6 \cdot 44 = 264$ ways.
4. The sum in the brackets of @thm:inx-derange is close to $\frac{1}{e}$, so $D_n$ is close to $\frac{n!}{e}$. Here $\frac{720}{e} \approx 264.87$, and $D_6 = 265$ is the nearest whole number.
:::

## Exercises

::: solution exr:inx-codes
(a) $10^5 - 9^5 = 100\,000 - 59\,049 = 40\,951$. (b) The codes with no even digit use only 1, 3, 5, 7 and 9, so there are $5^5 = 3125$ of them, and $100\,000 - 3125 = 96\,875$ codes have an even digit. (c) Only 10 codes have five equal digits, so $100\,000 - 10 = 99\,990$ codes do not.
:::

::: solution exr:inx-committee
There are $\binom{14}{5} = 2002$ committees. (a) Only $\binom{6}{5} = 6$ committees have no woman, so $2002 - 6 = 1996$ have at least one woman. (b) Also $\binom{8}{5} = 56$ committees have no man. A committee cannot have neither women nor men, so the two kinds that we do not want do not overlap, and $2002 - 6 - 56 = 1940$ committees have both.
:::

::: solution exr:inx-venn-fill
Both: 15. Only biology: $45 - 15 = 30$. Only physics: $38 - 15 = 23$. At least one subject: $45 + 38 - 15 = 68$, so $100 - 68 = 32$ study neither. So 23 students study physics and not biology.
:::

::: solution exr:inx-divisible
There are 166 multiples of 3, 71 multiples of 7 and 23 multiples of 21. So $166 + 71 - 23 = 214$ numbers are divisible by 3 or by 7, and $500 - 214 = 286$ are divisible by neither.
:::

::: solution exr:inx-three-sets
$|A \cup B \cup C| = 20 + 15 + 12 - 6 - 5 - 4 + 2 = 34$.
:::

::: solution exr:inx-d7
$D_7 = 5040 - 5040 + 2520 - 840 + 210 - 42 + 7 - 1 = 1854$. The fraction is $\frac{1854}{5040} \approx 0.367857$, and $\frac{1}{e} \approx 0.367879$. They differ by about 0.00002.
:::

::: solution exr:inx-lan
Take a hand with exactly $k$ aces. Lan's first step chooses one ace, and the other 4 cards are the rest of the hand. Each of the $k$ aces of the hand can be the first ace, and each choice gives the hand once, so the method makes the hand $k$ times. So Lan's count is
$$ 1 \cdot 778\,320 + 2 \cdot 103\,776 + 3 \cdot 4512 + 4 \cdot 48 = 999\,600. $$
The right count takes each hand once. The difference is $1 \cdot 103\,776 + 2 \cdot 4512 + 3 \cdot 48 = 112\,944$, the extra copies of the hands with 2, 3 and 4 aces.
:::

::: solution exr:inx-dice
(a) $216 - 5^3 = 216 - 125 = 91$. (b) Let $A$ be the outcomes with no 6 and $B$ the outcomes with no 1. Then $|A| = |B| = 125$ and $|A \cap B| = 4^3 = 64$, so $|A \cup B| = 125 + 125 - 64 = 186$. The outcomes with a 6 and a 1 are the complement: $216 - 186 = 30$.
:::

::: solution exr:inx-row
There are $6! = 720$ ways in all. (a) If Ann and Bao sit together, think of them as one block. The block and the other 4 people can be arranged in $5! = 120$ ways, and the block in 2 orders, so there are 240 such ways. So $720 - 240 = 480$ ways keep them apart. (b) Ann is first in $5! = 120$ ways, Bao is last in 120 ways, and both happen in $4! = 24$ ways. So $120 + 120 - 24 = 216$ ways are not wanted, and $720 - 216 = 504$ ways are.
:::

::: solution exr:inx-bits
There are $2^8 = 256$ strings. One string has no digit 1, and 8 strings have exactly one digit 1. So $256 - 1 - 8 = 247$ strings have at least two.
:::

::: solution exr:inx-coprime
Let $A_2$, $A_3$, $A_5$ and $A_7$ be the multiples of 2, 3, 5 and 7 from 1 to 210. Then $S_1 = 105 + 70 + 42 + 30 = 247$. The intersections of two sets are the multiples of 6, 10, 14, 15, 21 and 35, so $S_2 = 35 + 21 + 15 + 14 + 10 + 6 = 101$. The intersections of three sets are the multiples of 30, 42, 70 and 105, so $S_3 = 7 + 5 + 3 + 2 = 17$. Last, $S_4 = 1$, for 210. So the union has $247 - 101 + 17 - 1 = 162$ elements, and $210 - 162 = 48$ numbers are divisible by none of the four primes.
:::

::: solution exr:inx-toys
Let $A_i$ be the ways in which child $i$ gets no toy. Each toy has 3 choices in all, 2 choices if one given child gets nothing, and 1 choice if two given children get nothing. So the answer is $3^6 - 3 \cdot 2^6 + 3 \cdot 1^6 - 0 = 729 - 192 + 3 = 540$.
:::

::: solution exr:inx-six-friends
By @prop:inx-fixed, exactly 2 own names come in $\binom{6}{2} D_4 = 15 \cdot 9 = 135$ draws. At least one own name comes in $6! - D_6 = 720 - 265 = 455$ draws.
:::

::: hint exr:inx-recurrence
In a derangement, object 1 goes to some place $j \ne 1$. Sort the derangements by whether object $j$ goes to place 1 or not.
:::

::: solution exr:inx-recurrence
In a derangement of $1, \dots, n$, the object 1 goes to a place $j \ne 1$, in $n - 1$ ways. Fix $j$. There are two kinds of derangements.

If the object $j$ goes to place 1, then 1 and $j$ swap places. The other $n - 2$ objects fill the other $n - 2$ places, none in its own place. There are $D_{n-2}$ such derangements.

If the object $j$ does not go to place 1, then the $n - 1$ objects other than 1 fill the $n - 1$ places other than $j$. Each object $i \ne j$ must avoid place $i$, and the object $j$ must avoid place 1. Think of place 1 as the own place of $j$. Then these are the derangements of $n - 1$ objects, and there are $D_{n-1}$ of them.

So for each $j$ there are $D_{n-1} + D_{n-2}$ derangements, and in all $(n - 1)(D_{n-1} + D_{n-2})$. Check: $D_5 = 4(9 + 2) = 44$ and $D_6 = 5(44 + 9) = 265$.
:::

::: hint exr:inx-exactly-one
Count how many times the expression counts an element that is in exactly one, two or three of the sets.
:::

::: solution exr:inx-exactly-one
An element in exactly one set is counted once in $|A| + |B| + |C|$ and in no intersection, so it is counted 1 time. An element in exactly two sets is counted 2 times in the first sum and is in one intersection of two sets, so it is counted $2 - 2 \cdot 1 = 0$ times. An element in all three sets is counted $3 - 2 \cdot 3 + 3 \cdot 1 = 0$ times. So the expression counts exactly the elements in one set.
:::

::: hint exr:inx-squares-cubes
A number that is both a square and a cube is a sixth power.
:::

::: solution exr:inx-squares-cubes
The squares are $1^2, \dots, 31^2$, since $31^2 = 961$ and $32^2 = 1024$: 31 numbers. The cubes are $1^3, \dots, 10^3$: 10 numbers. A number that is a square and a cube is a sixth power, and the sixth powers up to 1000 are 1, 64 and 729. So $31 + 10 - 3 = 38$ numbers are a square or a cube, and $1000 - 38 = 962$ are neither.
:::

::: hint exr:inx-couples
Let $A_i$ be the seatings in which couple $i$ sits together. Glue each such couple into one block, and remember the two orders inside a block.
:::

::: solution exr:inx-couples
For $k$ given couples who sit together, glue each of them into a block. Then $8 - k$ blocks and people sit in a row in $(8 - k)!$ ways, and each block has 2 orders. So $N_k = 2^k (8 - k)!$. By the inclusion-exclusion principle, the seatings with at least one couple together number
$$ 4 \cdot 2 \cdot 5040 - 6 \cdot 4 \cdot 720 + 4 \cdot 8 \cdot 120 - 1 \cdot 16 \cdot 24 = 40\,320 - 17\,280 + 3840 - 384 = 26\,496. $$
There are $8! = 40\,320$ seatings, so $40\,320 - 26\,496 = 13\,824$ seatings keep every couple apart.
:::

::: hint exr:inx-parity
For (a), the sum in @thm:inx-derange for $n$ is the sum for $n - 1$ plus one more term. For (b), use (a) and induction on $n$.
:::

::: solution exr:inx-parity
(a) By @thm:inx-derange,
$$ D_n = n \cdot (n - 1)!\left(1 - \frac{1}{1!} + \dots + (-1)^{n-1}\frac{1}{(n-1)!}\right) + n!\,(-1)^n\frac{1}{n!} = n D_{n-1} + (-1)^n. $$

(b) For $n = 1$, $D_1 = 0$ is even. Suppose that the claim is true for $n - 1$. If $n$ is even, then $n D_{n-1}$ is even, so $D_n = n D_{n-1} + 1$ is odd. If $n$ is odd, then $n - 1$ is even, so $D_{n-1}$ is odd, $n D_{n-1}$ is odd, and $D_n = n D_{n-1} - 1$ is even. By induction the claim is true for each $n \ge 1$.
:::
