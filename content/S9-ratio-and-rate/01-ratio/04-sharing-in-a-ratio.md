---
title: Sharing in a ratio
---

Mai and Leo collect stickers together. Mai paid 3 coins and Leo paid 4 coins for a pack of 35 stickers. They agree to share the stickers in the ratio of what each of them paid, $3 : 4$. How many stickers does each of them get? A share of half each is not fair, because Leo paid more. A share of 3 stickers and 4 stickers uses only 7 of the 35. We need shares that use all 35 stickers and keep the ratio $3 : 4$.

## The method of equal boxes

Draw Mai's share as 3 boxes and Leo's share as 4 boxes of the same size, as in @fig:rat-share. Together the bars are 7 equal boxes, and they hold all 35 stickers. So each box holds $35 \div 7 = 5$ stickers. Mai gets 3 boxes, which is $3 \times 5 = 15$ stickers, and Leo gets 4 boxes, which is $4 \times 5 = 20$ stickers.

::: figure fig:rat-share {fig=s9-rat-share width=0.85}
Sharing 35 stickers in the ratio $3 : 4$. The two bars have 7 equal boxes in all, so each box is $35 \div 7 = 5$. Mai's 3 boxes are 15 and Leo's 4 boxes are 20.
:::

Check the answer in two ways. The shares use all the stickers: $15 + 20 = 35$. The shares are in the ratio $3 : 4$: 15 is 5 groups of 3, and 20 is 5 groups of 4, so there are 3 stickers for Mai for every 4 for Leo.

::: definition def:rat-share (Share in a ratio) {lean="none: the name of a method; the proposition below states what the method gives"}
To **share in a ratio** $a : b$ means to cut an amount into two parts so that the parts are in the ratio $a : b$ and together make the whole amount.
:::

The same words work for three or more parts. To share in the ratio $a : b : c$ means to cut the amount into three parts in that ratio.

::: proposition prop:rat-share (Sharing in a ratio)
An amount $T$ is shared in the ratio $a : b$. Let $u = T \div (a + b)$. Then the shares are $a \times u$ and $b \times u$. These two shares are in the ratio $a : b$, and they add up to $T$.
:::

::: proof
Draw the first share as $a$ boxes and the second share as $b$ boxes, and put $u$ in each box. Then the first share is $a \times u$ and the second share is $b \times u$. All the boxes hold the same amount, and there are $a$ boxes in the first share for every $b$ boxes in the second. So the shares are in the ratio $a : b$. Their sum is $a$ boxes of $u$ and $b$ boxes of $u$, which is $a + b$ boxes of $u$. Each box is $T \div (a + b)$, so $a + b$ boxes are the whole amount $T$.
:::

The number $u$ is the size of one box. In the stickers, $u = 35 \div 7 = 5$. The proof also tells you why the method works for any amount: the boxes always add up to the whole, because there are $a + b$ of them and each one is $\tfrac{1}{a + b}$ of the whole. This is @prop:rat-part-to-whole again.

::: example ex:rat-share-money (Sharing a prize)
Three friends win a prize of 120 coins in a quiz. They share it in the ratio $1 : 2 : 3$, by the number of answers that each one gave. How much does each friend get?

Step 1. Count the boxes. The ratio has $1 + 2 + 3 = 6$ boxes in all.

Step 2. Find the size of one box. $120 \div 6 = 20$, so one box is 20 coins.

Step 3. Multiply each term by the size of one box. The shares are $1 \times 20 = 20$, $2 \times 20 = 40$ and $3 \times 20 = 60$ coins.

Step 4. Check. $20 + 40 + 60 = 120$, and $20 : 40 : 60$ is 20 groups of $1 : 2 : 3$.
:::

The concrete of @fig:rat-concrete is the same kind of problem: 12 buckets shared in the ratio $1 : 2 : 3$. One box is $12 \div 6 = 2$ buckets.

::: pitfall pit:rat-divide-by-terms (Do not divide by each term)
To share 35 in the ratio $3 : 4$, Leo divides 35 by 3 and 35 by 4. He gets about 11.7 and 8.75. These two numbers do not add up to 35. Also, Leo's share comes out smaller than Mai's, but Leo paid more, so his share must be larger. Divide the amount by the total number of boxes, $3 + 4 = 7$, and then multiply by each term.
:::

## When you know a difference

Sometimes the problem gives the difference of the shares and not the total. Mai and Leo collect shells in the ratio $5 : 3$, and Mai has 12 more shells than Leo. How many shells does each of them have? Draw the bars of @fig:rat-share-known (a). Mai's bar has 2 more boxes than Leo's bar, and these 2 boxes are the 12 extra shells.

::: figure fig:rat-share-known {fig=s9-rat-share-known width=1}
Problems with no total. (a) Shells in the ratio $5 : 3$, where Mai has 12 more: the 2 extra boxes are 12, so a box is 6. (b) Money in the ratio $2 : 5$, where Leo has 14: Leo's 2 boxes are 14, so a box is 7.
:::

::: example ex:rat-share-difference (Shells)
Step 1. Find the boxes that the known amount fills. Mai has 5 boxes and Leo has 3 boxes, so Mai has $5 - 3 = 2$ boxes more. These 2 boxes are 12 shells.

Step 2. Find the size of one box. $12 \div 2 = 6$ shells.

Step 3. Multiply each term by the size of one box. Mai has $5 \times 6 = 30$ shells and Leo has $3 \times 6 = 18$ shells.

Step 4. Check. $30 - 18 = 12$, and 30 and 18 are 6 groups of 5 and 6 groups of 3.
:::

## When you know one share

Sometimes the problem gives one share. The ratio of Leo's money to Mai's money is $2 : 5$, and Leo has 14 coins. How much does Mai have, and how much do they have together? In @fig:rat-share-known (b), Leo's 2 boxes hold 14 coins, so one box is $14 \div 2 = 7$ coins. Mai has 5 boxes, which is $5 \times 7 = 35$ coins. Together they have 7 boxes, which is $7 \times 7 = 49$ coins.

The three problems of this section have one method. Find which boxes the known number fills: all the boxes, the extra boxes, or the boxes of one share. Divide to find one box. Then multiply to find what the question asks for.

::: example ex:rat-share-recipe (Back to the pancakes)
Mai's recipe uses 3 cups of flour for every 2 eggs, and she has 10 eggs. Draw the flour as 3 boxes and the eggs as 2 boxes, as in @fig:rat-bars. The known number fills the boxes of one quantity: the 2 boxes of eggs hold 10 eggs. So one box is $10 \div 2 = 5$, and the flour is $3 \times 5 = 15$ cups. This is the answer of @ex:rat-scale-batches, found in another way.
:::

::: check chk:rat-share
1. Share 45 coins in the ratio $4 : 5$.
2. Share 60 m of rope in the ratio $1 : 2 : 3$.
3. Red and white roses in a garden are in the ratio $3 : 1$. There are 24 more red roses than white roses. How many roses of each colour are there?
4. Mai's age and her grandmother's age are in the ratio $1 : 6$. Mai is 11. How old is her grandmother?
:::
