---
title: Proportion
---

For a school party Mai makes a squash that is weaker than her usual one, with 3 cups of squash for every 5 cups of water. She has a large bowl, and she wants to use 40 cups of water. How many cups of squash must she put in? She needs a ratio ? : 40 that is the same mix as $3 : 5$. A statement that two ratios are equal has its own name.

## Two equal ratios

::: definition def:eqr-proportion (Proportion) {lean="none: school language for the statement that two ratios are equivalent; the proposition below gives the test"}
A **proportion** is a statement that two ratios are equal, $a : b = c : d$. We read it "$a$ is to $b$ as $c$ is to $d$".
:::

The statement $2 : 3 = 4 : 6$ is a proportion, and it is true. The statement $2 : 3 = 4 : 5$ is a proportion too, but it is false, because the ratios are not equivalent. Mai's bowl gives the proportion $3 : 5 = ? : 40$, with one missing term. Her task is to find the number that makes it true.

The four numbers of a proportion have fixed places. In $a : b = c : d$, the numbers $a$ and $c$ are amounts of the first quantity, and $b$ and $d$ are amounts of the second. If $a$ is squash, then $c$ must be squash too.

## A test with products

There is a quick test for a proportion. Look at $2 : 3 = 4 : 6$. Multiply the first term of the first ratio by the second term of the second ratio: $2 \times 6 = 12$. Multiply the other two terms: $3 \times 4 = 12$. The two products are equal. @fig:eqr-cross shows them as two rectangles of 12 squares.

::: figure fig:eqr-cross {fig=s9-eqr-cross width=0.85}
The two products of the proportion $2 : 3 = 4 : 6$. (a) A rectangle 2 by 6 has 12 squares. (b) A rectangle 3 by 4 has 12 squares too.
:::

::: proposition prop:eqr-products (The product test)
Let $a$, $b$, $c$ and $d$ be numbers larger than 0. Then $a : b = c : d$ is a true proportion exactly when $a \times d = b \times c$.
:::

::: proof
By @prop:eqr-values, the proportion is true exactly when the values are equal, $\tfrac{a}{b} = \tfrac{c}{d}$. Write both fractions with the common denominator $b \times d$. Multiply the numerator and the denominator of $\tfrac{a}{b}$ by $d$ to get $\tfrac{a \times d}{b \times d}$. Multiply the numerator and the denominator of $\tfrac{c}{d}$ by $b$ to get $\tfrac{b \times c}{b \times d}$. Two fractions with the same denominator are equal exactly when their numerators are equal. So the values are equal exactly when $a \times d = b \times c$.
:::

The two products are the product of the outer terms, $a$ and $d$, and the product of the inner terms, $b$ and $c$. In S11 this test comes back as [[cross-multiplication>]].

::: example ex:eqr-product-test (Testing a proportion)
Is $6 : 8 = 9 : 12$ true?

Step 1. Multiply the outer terms. $6 \times 12 = 72$.

Step 2. Multiply the inner terms. $8 \times 9 = 72$.

Step 3. Compare. The products are equal, so the proportion is true.
:::

For $3 : 4 = 5 : 6$, the outer product is $3 \times 6 = 18$ and the inner product is $4 \times 5 = 20$. The products are not equal, so this proportion is false. This is the non-example of @sec:same-mix again.

## Finding a missing term

You now have three ways to find the missing term of a proportion: a ratio table, the value of a ratio, and the product test. Use them on Mai's bowl, $3 : 5 = ? : 40$.

With a ratio table: put 3 and 5 in the first column and 40 under the empty box, as in @fig:eqr-missing. From 5 to 40 is $\times 8$. The same hop on the top row gives $3 \times 8 = 24$. So Mai needs 24 cups of squash.

::: figure fig:eqr-missing {fig=s9-eqr-missing width=0.7}
Finding a missing term with a ratio table. From 5 cups of water to 40 cups is $\times 8$, so the squash goes from 3 cups to $3 \times 8 = 24$ cups.
:::

With the value: the value of $3 : 5$ is 0.6, so there are 0.6 cups of squash for each cup of water. For 40 cups of water you need $40 \times 0.6 = 24$ cups of squash.

With the products: the outer product $3 \times 40 = 120$ must be equal to the inner product, 5 times the missing term. So the missing term is $120 \div 5 = 24$.

::: example ex:eqr-missing (A plan of a room)
On a plan, 4 cm stands for 6 m. A wall is 10 cm long on the plan. How long is the real wall?

Step 1. Write the proportion in the order cm to m. $4 : 6 = 10 : ?$.

Step 2. Find the factor inside the first ratio. The second term is $6 \div 4 = 1.5$ times the first term.

Step 3. Use the same factor in the second ratio. $10 \times 1.5 = 15$, so the real wall is 15 m long.

Step 4. Check with the products. $4 \times 15 = 60$ and $6 \times 10 = 60$.
:::

The example uses a factor inside one ratio, 1.5, and the ratio table used a factor between the two ratios, 8. Both work. Choose the factor that is a whole number or an easy decimal.

::: pitfall pit:eqr-places (Keep the quantities in their places)
Leo writes Mai's bowl as $3 : 5 = 40 : ?$. That puts the water in the place of the squash, and his answer of about 66.7 cups is wrong. Before you write a proportion, say the names of the quantities in order, "squash to water as squash to water", and put each number in its place.
:::

::: check chk:eqr-proportion
1. Is $5 : 7 = 15 : 21$ a true proportion? Use the product test.
2. Is $4 : 9 = 6 : 13$ a true proportion?
3. Find the missing term: $2 : 5 = ? : 35$.
4. A recipe uses 250 g of flour for every 2 eggs. How much flour do 7 eggs need?
:::
