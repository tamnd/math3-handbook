---
title: The distributive law
---

How much is $6 \cdot 47$? You can find it in your head. Cut $47$ into $40 + 7$. Then $6 \cdot 40 = 240$ and $6 \cdot 7 = 42$, and $240 + 42 = 282$. @fig:lik-mental shows why this is right: a rectangle of $6$ by $47$ is cut into two rectangles.

::: figure fig:lik-mental {fig=s11-lik-mental width=0.6}
A rectangle of $6$ by $47$, cut into a rectangle of $6$ by $40$ and a rectangle of $6$ by $7$. The two areas $240$ and $42$ add up to the whole area, so $6 \cdot 47 = 282$.
:::

The picture uses the area of a rectangle: length times width. We use such pictures in the whole chapter, so we give them a name.

::: definition def:lik-area-model (Area model) {lean="none: a picture for a product, not a statement"}
An **area model** of a product is a rectangle whose sides are the factors, so its area is the product. When a side is a sum, a line cuts the rectangle into parts, one part for each term of the sum.
:::

## The law

The cut of @fig:lik-mental works for all positive numbers, not for $6$, $40$ and $7$ only. We write it with letters.

::: proposition prop:lik-distributive (The distributive law)
For all numbers $a$, $b$ and $c$, we have $a(b + c) = ab + ac$.
:::

::: lean prop:lik-distributive
:::

This rule is the **distributive law**. The factor $a$ in front of the bracket is shared out to each term inside the bracket. @fig:lik-area-law shows it as an area model.

::: figure fig:lik-area-law {fig=s11-lik-area-law width=0.55}
A rectangle of height $a$ and width $b + c$, cut into two parts of areas $ab$ and $ac$. Here $a = 2$, $b = 4$ and $c = 3$, so you can count the cells: $14 = 8 + 6$.
:::

::: proof
We prove the law for positive numbers $a$, $b$ and $c$. Draw a rectangle of height $a$ and width $b + c$, as in @fig:lik-area-law. Its area is $a(b + c)$. A line cuts it into a rectangle of $a$ by $b$ and a rectangle of $a$ by $c$. Their areas are $ab$ and $ac$. The two parts cover the whole rectangle and do not overlap, so their areas add up to the whole area: $a(b + c) = ab + ac$.
:::

::: remark rem:lik-other-numbers (Other numbers)
A side of a rectangle cannot be negative or zero, so the proof by area is for positive numbers. The law is true for all numbers. In fact the rules of signs, such as $(-2) \cdot 3 = -6$, are chosen so that the law stays true. For example, $(-2)(3 + 5) = (-2) \cdot 8 = -16$, and $(-2) \cdot 3 + (-2) \cdot 5 = -6 - 10 = -16$. Because $ba = ab$, the law also gives $(b + c)a = ba + ca$. Because $b - c = b + (-c)$, it gives $a(b - c) = ab - ac$.
:::

## Expanding brackets

The distributive law turns a product into a sum. Take $3(x + 2)$. It is three copies of $x + 2$, as in @fig:lik-three-copies. Collect the like terms of $(x + 2) + (x + 2) + (x + 2)$: there are three $x$ tiles and six unit tiles. So $3(x + 2) = 3x + 6$.

::: figure fig:lik-three-copies {fig=s11-lik-three-copies width=0.5}
Three copies of $x + 2$, one in each loop. Together they hold three $x$ tiles and six unit tiles, so $3(x + 2) = 3x + 6$.
:::

@fig:lik-area-bracket gives the same result as an area model. The rectangle has height $3$ and width $x + 2$. Its two parts have the areas $3 \cdot x = 3x$ and $3 \cdot 2 = 6$.

::: figure fig:lik-area-bracket {fig=s11-lik-area-bracket width=0.5}
The area model of $3(x + 2)$. The rectangle of height $3$ and width $x + 2$ has two parts, of areas $3x$ and $6$.
:::

::: definition def:lik-expand (Expand) {lean="none: the name of a step of work, not a statement"}
To **expand** a product with a bracket is to write it as a sum of terms with the distributive law: you multiply the factor in front by each term in the bracket.
:::

::: example ex:lik-expand (Expand a bracket)
Expand $4(2x - 5)$ and $-2(x + 3)$.

$$
\begin{aligned} 4(2x - 5) &= 4 \cdot 2x + 4 \cdot (-5) && \text{multiply each term, with its sign} \\ &= 8x - 20 && \text{work out the products} \end{aligned}
$$

$$
\begin{aligned} -2(x + 3) &= (-2) \cdot x + (-2) \cdot 3 && \text{multiply each term} \\ &= -2x - 6 && \text{use the rules of signs} \end{aligned}
$$

Check with $x = 1$: $4(2 - 5) = -12$ and $8 - 20 = -12$; $-2(1 + 3) = -8$ and $-2 - 6 = -8$.
:::

The law is for a factor times a sum. In $3 \cdot (2x)$ the bracket holds one term, which is a product, so there is nothing to share out. You multiply once: $3 \cdot (2x) = 6x$. If you multiply both factors by $3$, you get $(3 \cdot 2)(3x) = 18x$, which is wrong: for $x = 1$ the value is $6$, not $18$.

::: pitfall pit:lik-first-term-only (3(x + 2) is not 3x + 2)
The factor multiplies every term in the bracket, not only the first one. For $x = 1$, $3(x + 2) = 3 \cdot 3 = 9$, but $3x + 2 = 5$. The right result is $3x + 6$, which is $9$ for $x = 1$. Draw an arrow from the factor to each term in the bracket.
:::

## A minus sign in front of a bracket

The expression $-(x - 4)$ is the opposite of $x - 4$. It is $(-1)(x - 4)$, so the distributive law gives $(-1) \cdot x + (-1) \cdot (-4) = -x + 4$. Each term in the bracket changes its sign. With tiles, you turn each tile into its opposite, as in @fig:lik-minus-bracket.

::: figure fig:lik-minus-bracket {fig=s11-lik-minus-bracket width=0.7}
The tiles of $x - 4$ and, under (b), the opposite of each tile. The opposite of $x - 4$ is $-x + 4$: one $-x$ tile and four unit tiles.
:::

::: example ex:lik-minus (Take away a bracket)
Simplify $10 - (x - 4)$.

Step 1. Write the minus sign as the factor $-1$: $10 + (-1)(x - 4)$.

Step 2. Expand: $(-1)(x - 4) = -x + 4$.

Step 3. Collect the like terms: $10 - x + 4 = 14 - x$.

Check with $x = 1$: $10 - (1 - 4) = 10 + 3 = 13$, and $14 - 1 = 13$.
:::

::: pitfall pit:lik-minus-bracket (-(x - 4) is -x + 4, not -x - 4)
A minus sign in front of a bracket changes the sign of every term inside, also the last one. For $x = 0$, $-(x - 4) = -(-4) = 4$, but $-x - 4 = -4$. The right result $-x + 4$ is $4$ for $x = 0$.
:::

::: check chk:lik-expand
1. Expand $5(x + 4)$.
2. Expand $-3(2a - 1)$.
3. Remove the bracket: $-(3 - m)$.
4. Find $8 \cdot 53$ in your head with the distributive law.
:::
