---
title: The constant of proportionality
---

In a proportional relationship, the value $y \div x$ is the same for every pair. For the apples it is 4, and for Mai's lemonade it is 2.5. This one number tells you the whole relationship.

## The number $k$

::: definition def:prp-constant (Constant of proportionality) {lean="none: school name for the factor k in y = k x; the proposition below gives the content"}
Let $y$ be proportional to $x$. The **constant of proportionality** is the value $y \div x$ of the pairs with $x$ not 0. It is the same number for every such pair, and we write it $k$.
:::

The constant is the amount of $y$ for 1 unit of $x$. So it is the unit rate of Chapter 3 (@def:urt-unit-rate) and the value of the ratio $y : x$ (@def:eqr-value). For the apples, $k = 4$: the price for 1 kg. For a tap that fills a tank at a steady rate, $k$ is the number of litres for each minute.

::: proposition prop:prp-equation (The equation $y = k \times x$)
Let $k$ be a number. Then $y$ is proportional to $x$ with the constant $k$ exactly when every pair of values that belong together has
$$y = k \times x.$$
:::

::: proof
Let $y$ be proportional to $x$ with the constant $k$. For a pair with $x$ not 0, $y \div x = k$. Multiply both sides by $x$: $y = k \times x$. For a pair with $x = 0$, the ratio $y : 0$ is equivalent to the other ratios only when $y = 0$, and then $y = k \times 0$ holds too.

Now let every pair have $y = k \times x$. For a pair with $x$ not 0, divide both sides by $x$: $y \div x = k$. So all the pairs have the same value $k$, and by @prop:eqr-values their ratios $y : x$ are equivalent.
:::

The equation is a short way to write the whole table. For the apples, "price $= 4 \times$ mass" gives the price of any mass: 7 kg cost $4 \times 7 = 28$, and 2.5 kg cost $4 \times 2.5 = 10$.

@fig:prp-k shows the constant on a double number line. Every number on the bottom line is $k$ times the number above it.

::: figure fig:prp-k {fig=s9-prp-k width=1}
A tap fills a tank with 3 L of water each minute. On the double number line, each number of litres is 3 times the number of minutes above it. The arrows down are $\times 3$ and the arrows up are $\div 3$.
:::

::: example ex:prp-tap (Water from a tap)
A tap gives 3 L of water each minute. Write the equation, and find the water in 12 minutes. How long does it take to give 45 L?

The water $w$ in litres is proportional to the time $t$ in minutes, with $k = 3$. So $w = 3 \times t$. In 12 minutes, $w = 3 \times 12 = 36$ L. For 45 L, $45 = 3 \times t$, so $t = 45 \div 3 = 15$ minutes.
:::

::: example ex:prp-from-one-pair (The constant from one pair)
$y$ is proportional to $x$, and $y = 14$ when $x = 4$. Find $k$, and find $y$ when $x = 10$.

$k = 14 \div 4 = 3.5$. So $y = 3.5 \times x$, and for $x = 10$, $y = 35$.
:::

One pair is enough to find $k$, if you know that the relationship is proportional. But one pair cannot tell you that the relationship is proportional. That needs the story, or more pairs.

## The other way round

If the price is 4 times the mass, then the mass is the price divided by 4. So the mass is proportional to the price too.

::: proposition prop:prp-swap (Swap the two quantities)
Let $y$ be proportional to $x$ with the constant $k$, and $k$ not 0. Then $x$ is proportional to $y$ with the constant $\tfrac{1}{k}$.
:::

::: proof
For every pair, $y = k \times x$. Divide both sides by $k$: $x = \tfrac{1}{k} \times y$. By @prop:prp-equation, $x$ is proportional to $y$ with the constant $\tfrac{1}{k}$.
:::

For the apples, the mass is $\tfrac{1}{4} \times$ price $= 0.25 \times$ price. For each 1 of money you get 0.25 kg.

::: pitfall pit:prp-which-k (Which quantity is $x$?)
A recipe uses 200 g of flour for 4 cakes. Leo writes $k = 4 \div 200 = 0.02$, and Mai writes $k = 200 \div 4 = 50$. Both are right, but they answer different questions. Mai's $k$ is the flour for 1 cake, 50 g: flour $= 50 \times$ cakes. Leo's $k$ is the cakes for 1 g of flour: cakes $= 0.02 \times$ flour. Say which quantity is $y$ and which is $x$ before you find $k$.
:::

::: check chk:prp-constant
1. $y$ is proportional to $x$, and $y = 21$ when $x = 6$. Find $k$, write the equation, and find $y$ when $x = 10$.
2. A printer prints 24 pages in 3 minutes at a steady rate. Write the equation for the pages $p$ in $t$ minutes. How long does it take to print 120 pages?
3. The price of rope is proportional to its length, with $k = 6$ for each metre. Write the length as a multiple of the price.
:::
