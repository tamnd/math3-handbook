---
title: "The story and the trick"
---

Carl Friedrich Gauss was born on 30 April 1777 in Brunswick, in the north of Germany. He became a famous mathematician, and he worked on numbers, on astronomy and on the shape of the earth [@oconnor1996b]. The story of his sum is told in many forms. We start with the oldest one that we have.

## The oldest account

Gauss died in Göttingen in 1855. In the next year Wolfgang Sartorius von Waltershausen, who knew him in Göttingen, published a short book in his memory [@sartorius1856, pp. 12 and 13]. It tells that Gauss entered the school of a teacher named Büttner in 1784, after his seventh birthday. About a hundred children sat in one low room, and the teacher walked between them with a whip in his hand.

After two years Gauss came into the class for arithmetic. Büttner had hardly set a sum of an arithmetic series when Gauss put his slate on the table and said, in the dialect of Brunswick, "Ligget se'": there it lies. His slate had one number on it, and it was correct. Many of the other answers were wrong. The book says that Gauss told this story often, with pleasure, when he was old.

The book does not say which numbers the class had to add, and it does not say how Gauss found the sum. Later books fill in these details. Many of them say that the numbers were 1 to 100, and that Gauss added them in 50 pairs of 101 [@oconnor1996b]. Brian Hayes collected many versions of the story [@hayes2006]. The numbers, the age of Gauss and the method change from one version to the next, so we cannot know what happened in the room. @fig:gau-timeline puts the dates in order.

::: figure fig:gau-timeline {fig=s20-gau-timeline width=1}
The dates of the story. Gauss is born in 1777, enters the school of Büttner in 1784 and comes into the arithmetic class about two years later. He dies in 1855, and the memoir of Sartorius von Waltershausen tells the story in 1856. In 2006 Hayes compares the versions of it.
:::

## The trick of the pairs

The trick of the story works for any count of numbers that is even. @fig:gau-pairs (a) shows it for the numbers 1 to 10. The first and the last make $1 + 10 = 11$. When we go one step in from each end, the left number goes up by 1 and the right number goes down by 1, so the pair still adds up to 11. The 10 numbers make 5 pairs, and the sum is $5 \cdot 11 = 55$.

::: figure fig:gau-pairs {fig=s20-gau-pairs width=1}
(a) The numbers 1 to 10 make 5 pairs, and each pair adds up to 11. (b) The numbers 1 to 9 make 4 pairs of 10, and the middle number 5 has no partner.
:::

For an odd count, one number is left in the middle. @fig:gau-pairs (b) shows the numbers 1 to 9: four pairs of 10 and the middle number 5, so the sum is $4 \cdot 10 + 5 = 45$. This works, but we must treat the two cases in different ways. A better trick treats them in the same way.

## The trick of the two rows

Write the sum twice, once forwards and once backwards, as in @fig:gau-rows. Each column holds a number and its partner, so each column adds up to the same number.

::: figure fig:gau-rows {fig=s20-gau-rows width=1}
The sum $1 + 2 + \dots + 9$ written forwards and backwards. Each of the 9 columns adds up to 10, so the two rows hold $9 \cdot 10 = 90$, and one row holds 45.
:::

::: proposition prop:gau-first-n (The sum of the first $n$ whole numbers)
For every whole number $n \ge 1$,
$$ 1 + 2 + 3 + \dots + n = \frac{n(n + 1)}{2}. $$
:::

::: proof
Call the sum $S$. Write it forwards and backwards:
$$ S = 1 + 2 + \dots + (n - 1) + n, \qquad S = n + (n - 1) + \dots + 2 + 1. $$
Add the two lines column by column. In column $k$ the top number is $k$ and the bottom number is $n + 1 - k$, so the column adds up to $n + 1$. There are $n$ columns, so $2S = n(n + 1)$. Divide by 2.
:::

The proof does not ask whether $n$ is even or odd. The product $n(n + 1)$ is always even, since one of two neighbours is even, so the formula always gives a whole number.

::: example ex:gau-thousand (Larger sums)
For $n = 100$ the formula gives $\frac{100 \cdot 101}{2} = 5050$, the number of the story. For $n = 1000$ it gives $\frac{1000 \cdot 1001}{2} = 500\,500$.

The sum $51 + 52 + \dots + 100$ is the sum up to 100 less the sum up to 50: $5050 - \frac{50 \cdot 51}{2} = 5050 - 1275 = 3775$. The two rows give it too. There are 50 numbers, and each column adds up to $51 + 100 = 151$, so the sum is $\frac{50 \cdot 151}{2} = 3775$.
:::

::: pitfall pit:gau-odd-pairs (Pairs of an odd count)
Tom adds $1 + 2 + \dots + 99$ in pairs: "Each pair adds up to 100, and 99 numbers make 50 pairs, so the sum is 5000." But 99 numbers make 49 pairs and one middle number, 50. The sum is $49 \cdot 100 + 50 = 4950$. The formula gives $\frac{99 \cdot 100}{2} = 4950$ without any pairs to count.
:::

::: check chk:gau-story
1. What does the oldest account of the story say about the numbers that the class had to add?
2. Find $1 + 2 + \dots + 60$.
3. Find $101 + 102 + \dots + 200$ in two ways.
4. In the proof of @prop:gau-first-n, which two numbers stand in column 7 when $n = 20$?
:::
