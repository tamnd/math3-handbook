---
title: The same mix
---

Mai likes her squash with 2 cups of squash for every 3 cups of water. Today she has friends at home, so she needs a bigger jug. She puts in 4 cups of squash and 6 cups of water. Does the new jug taste the same as her usual glass? Leo makes a jug too. He adds 2 cups to each term and puts in 4 cups of squash and 5 cups of water. Does his jug taste the same?

## Cutting boxes and repeating groups

Draw Mai's usual mix as bars: 2 boxes of squash and 3 boxes of water, with 1 cup in each box. Now cut each box into 2 equal pieces, as in @fig:eqr-same-mix. Each piece holds half a cup. The squash bar has 4 pieces and the water bar has 6 pieces. Nothing in the drink has changed: we only drew more lines on the bars. So 4 half cups of squash with 6 half cups of water is the same mix as $2 : 3$.

::: figure fig:eqr-same-mix {fig=s9-eqr-same-mix width=0.85}
(a) The mix $2 : 3$ as bars. (b) The same bars with each box cut in two. There are now 4 pieces of squash and 6 pieces of water, so $4 : 6$ is the same mix as $2 : 3$.
:::

Mai's big jug has 4 full cups of squash and 6 full cups of water. That is 2 groups of $2 : 3$, as in @prop:rat-groups. Each group tastes like her usual glass, and two of them poured together also taste the same. So the ratios $2 : 3$ and $4 : 6$ describe the same mix. We say that they are equivalent.

::: definition def:eqr-equivalent (Equivalent ratios) {lean="none: school language for a ratio as a scaled pair; the proposition below gives the rule"}
Two ratios $a : b$ and $c : d$ are **equivalent ratios** when you can multiply both terms of $a : b$ by the same number to get $c : d$. We also say that $a : b$ is equivalent to $c : d$, and we write $a : b = c : d$.
:::

The number that you multiply by is the scale factor. It can be a whole number, a fraction or a decimal, but it must be larger than 0. For $2 : 3$ and $4 : 6$ the scale factor is 2. For $4 : 6$ and $2 : 3$ the scale factor is $\tfrac{1}{2}$, because $4 \times \tfrac{1}{2} = 2$ and $6 \times \tfrac{1}{2} = 3$. Multiplying by $\tfrac{1}{2}$ is the same as dividing by 2.

::: example ex:eqr-equivalent (Ratios equivalent to 2 : 3)
Multiply both terms of $2 : 3$ by 2, 3, 5 and 10:
$$2 : 3 = 4 : 6 = 6 : 9 = 10 : 15 = 20 : 30.$$
Multiply both terms by $1.5$: $2 \times 1.5 = 3$ and $3 \times 1.5 = 4.5$, so $2 : 3 = 3 : 4.5$. All of these ratios describe the same mix. Six cups of squash with 9 cups of water taste the same as Mai's glass.
:::

::: proposition prop:eqr-same-mix (Multiply or divide both terms)
If you multiply both terms of a ratio by the same number, larger than 0, you get an equivalent ratio. If you divide both terms by the same number, larger than 0, you also get an equivalent ratio.
:::

::: proof
Draw the ratio $a : b$ as $a$ boxes of the first quantity and $b$ boxes of the second, with the same amount in each box. Multiply by a whole number $n$: take $n$ groups of the bars. Each group is the same mix, so all the groups together are the same mix, and they have $n \times a$ and $n \times b$ boxes. Now let $m$ be a whole number, and cut each box of $a : b$ into $m$ equal pieces. The bars do not change, and they have $m \times a$ pieces of the first quantity and $m \times b$ pieces of the second. So $a : b$ and $m \times a : m \times b$ are the same mix. Now read this from right to left. Dividing both terms of a ratio by $m$ gives a ratio whose bars, cut into $m$ pieces a box, are the bars of the first ratio. So dividing keeps the mix too. A fraction $\tfrac{n}{m}$ is a multiplication by $n$ followed by a division by $m$, and each step keeps the mix.
:::

The proof tells you why the rule works. A ratio describes how the two quantities fill the same boxes. Cutting boxes or adding whole groups does not change how much of each quantity there is for each part of the other.

## Adding the same amount changes the mix

Now look at Leo's jug. He started from $2 : 3$ and added 2 cups to each term to get $4 : 5$. In Mai's glass, squash is 2 of the 5 cups, so it is $\tfrac{2}{5}$ of the drink. In Leo's jug, squash is 4 of the 9 cups, so it is $\tfrac{4}{9}$ of the drink. @fig:eqr-add-same shows the two drinks as strips of the same length.

::: figure fig:eqr-add-same {fig=s9-eqr-add-same width=0.85}
The part of each drink that is squash. (a) The mix $2 : 3$: squash is $\tfrac{2}{5}$ of the drink. (b) The mix $4 : 5$: squash is $\tfrac{4}{9}$ of the drink, which is more. The dashed line marks $\tfrac{2}{5}$.
:::

With the common denominator 45, $\tfrac{2}{5} = \tfrac{18}{45}$ and $\tfrac{4}{9} = \tfrac{20}{45}$. So Leo's jug is stronger than Mai's glass. Adding the same amount to both terms does not give an equivalent ratio.

::: example ex:eqr-not-equivalent (A non-example)
Is $3 : 4$ equivalent to $5 : 6$? From 3 to 5 you add 2, and from 4 to 6 you add 2. But to get 5 from 3 you must multiply by $\tfrac{5}{3}$, and $4 \times \tfrac{5}{3} = \tfrac{20}{3}$, which is not 6. No single number takes both terms of $3 : 4$ to $5 : 6$. So the ratios are not equivalent.
:::

To test two ratios, find the number that takes the first term to the first term. Then test if the same number takes the second term to the second term.

::: example ex:eqr-test (Testing two ratios)
A paint mix has 6 litres of white for every 4 litres of blue. Is the mix $15 : 10$ the same colour?

Step 1. Find the scale factor of the first terms. $15 \div 6 = 2.5$.

Step 2. Apply it to the second term. $4 \times 2.5 = 10$.

Step 3. Compare. The result is the second term of $15 : 10$, so the ratios are equivalent, and the two mixes have the same colour.
:::

::: pitfall pit:eqr-add-same (Do not add the same number to both terms)
The mixes $1 : 2$ and $11 : 12$ differ by 10 in each term. But 1 cup of squash with 2 cups of water is a strong drink, and 11 cups of squash with 12 cups of water is almost half and half. Equivalent ratios come from multiplying or dividing both terms by the same number. They never come from adding the same number. This is the error of @pit:rat-add-same in a new form.
:::

::: check chk:eqr-same-mix
1. Write three ratios that are equivalent to $3 : 5$.
2. Is $4 : 10$ equivalent to $6 : 15$? Give the scale factor, or show that there is none.
3. Leo says: "$5 : 8$ is equivalent to $7 : 10$, because I added 2 to each term." Is he correct? Explain.
4. A recipe uses 3 eggs for every 2 cups of flour. Is 4.5 eggs for every 3 cups of flour the same recipe?
:::
