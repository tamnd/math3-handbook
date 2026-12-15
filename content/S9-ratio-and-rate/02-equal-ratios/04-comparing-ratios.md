---
title: Comparing ratios
---

Back to the two jugs of @fig:eqr-opening. Jug A has 2 cups of squash for every 3 cups of water, and jug B has 3 cups of squash for every 5 cups of water. Neither ratio is a scaled copy of the other: $3 \div 2 = 1.5$, but $3 \times 1.5 = 4.5$, which is not 5. So the mixes are not the same. Which one is stronger? This section gives one number for each mix, so that we can compare two mixes as we compare two numbers.

## One number for each ratio

In jug A there are 2 cups of squash for every 3 cups of water. So for each cup of water there is $2 \div 3 = \tfrac{2}{3}$ of a cup of squash. In jug B, for each cup of water there is $3 \div 5 = \tfrac{3}{5}$ of a cup of squash.

::: definition def:eqr-value (Value of a ratio) {lean="none: school name for the quotient a / b; the proposition below gives the content"}
The **value of a ratio** $a : b$, with $b$ larger than 0, is the number $a \div b = \tfrac{a}{b}$. It tells you how much of the first quantity there is for 1 unit of the second.
:::

The value of $2 : 3$ is $\tfrac{2}{3}$, and the value of $3 : 5$ is $\tfrac{3}{5} = 0.6$. The value of $4 : 6$ is $\tfrac{4}{6} = \tfrac{2}{3}$, the same as the value of $2 : 3$. This is not an accident: $4 : 6$ and $2 : 3$ are equivalent. The value of $6 : 2$ is 3, and the value of $2 : 6$ is $\tfrac{1}{3}$. So the order of the terms changes the value, as it changes the ratio.

::: proposition prop:eqr-values (Equal values)
Two ratios $a : b$ and $c : d$ of numbers larger than 0 are equivalent exactly when their values are equal, that is, when $\tfrac{a}{b} = \tfrac{c}{d}$.
:::

::: proof
There are two things to prove. First, suppose that the ratios are equivalent. Then there is a number $k$ with $c = k \times a$ and $d = k \times b$. So $\tfrac{c}{d} = \tfrac{k \times a}{k \times b}$. When you multiply the numerator and the denominator of a fraction by the same number, you get an equivalent fraction. So $\tfrac{c}{d} = \tfrac{a}{b}$, and the values are equal.

Second, suppose that the values are equal, $\tfrac{a}{b} = \tfrac{c}{d}$. Let $k = c \div a$, so that $c = k \times a$. We must show that $d = k \times b$. The value $\tfrac{c}{d}$ is $c$ divided by $d$, so $d$ is $c$ divided by the value. The value is $\tfrac{a}{b}$, so $d = c \div \tfrac{a}{b} = c \times \tfrac{b}{a} = (c \div a) \times b = k \times b$. So the same number $k$ takes $a$ to $c$ and $b$ to $d$, and the ratios are equivalent.
:::

The proposition gives a test that always works. To test if two ratios are equivalent, find their values and compare them. The values of $6 : 8$ and $9 : 12$ are both 0.75, so $6 : 8 = 9 : 12$. The values of $3 : 4$ and $5 : 6$ are 0.75 and about 0.83, so these ratios are not equivalent.

## Comparing by value

When two ratios compare the same quantities in the same order, the ratio with the larger value has more of the first quantity for each unit of the second. @fig:eqr-values puts the values of the two jugs on a number line.

::: figure fig:eqr-values {fig=s9-eqr-values width=0.85}
Values of ratios on a number line. The value of $3 : 5$ is 0.6. The ratios $2 : 3$ and $4 : 6$ have the same value $\tfrac{2}{3}$, so they are at the same point.
:::

Jug A has the value $\tfrac{2}{3}$, which is about 0.67, and jug B has the value 0.6. Jug A has more squash for each cup of water, so jug A is stronger. This is the answer that we found with the parts of the whole in the opening of the chapter.

::: example ex:eqr-compare-value (Two paints)
Paint P has 5 litres of red for every 4 litres of white. Paint Q has 7 litres of red for every 6 litres of white. Which paint is redder?

Step 1. Write both ratios in the same order: red to white. P is $5 : 4$ and Q is $7 : 6$.

Step 2. Find the values. $5 \div 4 = 1.25$ and $7 \div 6$ is about 1.17.

Step 3. Compare. P has more red for each litre of white, so paint P is redder.
:::

## Comparing with a common term

You can also make one term the same in both ratios, as you make a common denominator for two fractions. The first terms of $2 : 3$ and $3 : 5$ are 2 and 3, and a common multiple is 6. Multiply jug A by 3 and jug B by 2: $2 : 3 = 6 : 9$ and $3 : 5 = 6 : 10$. Now both jugs have 6 cups of squash, as in @fig:eqr-common-term.

::: figure fig:eqr-common-term {fig=s9-eqr-common-term width=0.85}
A common term. (a) Jug A as $6 : 9$. (b) Jug B as $6 : 10$. The squash is the same, and jug B has more water, so jug B is weaker.
:::

With the same squash, the jug with less water is stronger. Jug A has 9 cups of water and jug B has 10 cups. So jug A is stronger, which agrees with the values. You can also make the second terms the same: $2 : 3 = 10 : 15$ and $3 : 5 = 9 : 15$. With the same water, jug A has more squash.

::: example ex:eqr-compare-common (Two classes)
Class X has 12 girls for every 15 boys. Class Y has 8 girls for every 10 boys. Do the classes have the same mix of girls and boys?

Step 1. Choose a common term. The first terms are 12 and 8, and 24 is a common multiple.

Step 2. Scale both ratios. $12 : 15 = 24 : 30$ and $8 : 10 = 24 : 30$.

Step 3. Compare. The ratios are the same, so the classes have the same mix. In simplest form, both are $4 : 5$.
:::

::: pitfall pit:eqr-one-term (Do not compare one term)
Leo says that jug B is stronger because it has 3 cups of squash and jug A has only 2. He looks at one term and forgets the other. A ratio is a comparison of two quantities, so you must use both terms: use the values, or make one term the same. Also check that both ratios are in the same order. The value of squash to water and the value of water to squash give opposite answers.
:::

::: check chk:eqr-comparing-ratios
1. Find the values of $3 : 4$, $9 : 12$ and $4 : 3$. Which two ratios are equivalent?
2. Juice R has 2 cups of orange for every 5 cups of water. Juice S has 3 cups of orange for every 7 cups of water. Which juice is stronger? Use the values.
3. Answer question 2 again with a common first term.
4. Mai's mix of sand to cement is $5 : 2$. Leo's mix of cement to sand is $1 : 3$. Whose mix has more sand for each bucket of cement?
:::
