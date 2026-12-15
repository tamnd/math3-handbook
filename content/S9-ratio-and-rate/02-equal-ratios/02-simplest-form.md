---
title: Simplest form
---

A class has 12 girls and 18 boys. The ratio of girls to boys is $12 : 18$. This ratio is correct, but it is hard to picture. Divide both terms by 2 and you get $6 : 9$. Divide both terms by 3 and you get $2 : 3$. Now the picture is easy: for every 2 girls there are 3 boys. All three ratios are equivalent, by @prop:eqr-same-mix, and $2 : 3$ has the smallest whole numbers.

## The greatest common factor

You can get from $12 : 18$ to $2 : 3$ in one step. The greatest common factor of 12 and 18 is 6. Put the girls in boxes of 6 and the boys in boxes of 6, as in @fig:eqr-gcf. There are 2 boxes of girls and 3 boxes of boys. So $12 : 18 = 2 : 3$.

::: figure fig:eqr-gcf {fig=s9-eqr-gcf width=0.85}
12 girls and 18 boys in boxes of 6. There are 2 boxes of girls and 3 boxes of boys, so $12 : 18 = 2 : 3$. The boxes hold 6 because 6 is the greatest common factor of 12 and 18.
:::

::: definition def:eqr-simplest (Simplest form) {lean="none: school language; the proposition below gives the content"}
A ratio of whole numbers is in its **simplest form** when its terms have no common factor larger than 1.
:::

The ratio $2 : 3$ is in simplest form, because the only common factor of 2 and 3 is 1. The ratio $6 : 9$ is not in simplest form, because 3 is a common factor of 6 and 9. The ratio $4 : 9$ is in simplest form, though neither 4 nor 9 is a prime number. The factors of 4 are 1, 2 and 4, and the factors of 9 are 1, 3 and 9, and only 1 is in both lists.

::: proposition prop:eqr-gcf (Divide by the greatest common factor)
Let $a$ and $b$ be whole numbers larger than 0, and let $g$ be their greatest common factor. Then $a \div g : b \div g$ is equivalent to $a : b$, and it is in simplest form.
:::

::: proof
The ratio $a \div g : b \div g$ is equivalent to $a : b$ by @prop:eqr-same-mix, because we divided both terms by the same number. Now suppose that its terms still had a common factor $f$ larger than 1. Then $a \div g$ is $f$ times a whole number, so $a$ is $f \times g$ times a whole number. In the same way, $b$ is $f \times g$ times a whole number. So $f \times g$ is a common factor of $a$ and $b$, and it is larger than $g$. That is not possible, because $g$ is the greatest common factor. So the terms have no common factor larger than 1.
:::

::: example ex:eqr-simplify (Simplifying a ratio)
Write $24 : 36$ in simplest form.

Step 1. Find the greatest common factor. The factors of 24 are 1, 2, 3, 4, 6, 8, 12, 24. The factors of 36 are 1, 2, 3, 4, 6, 9, 12, 18, 36. The greatest common factor is 12.

Step 2. Divide both terms by it. $24 \div 12 = 2$ and $36 \div 12 = 3$.

Step 3. Write the answer. $24 : 36 = 2 : 3$.
:::

You can also divide in small steps: $24 : 36 = 12 : 18 = 6 : 9 = 2 : 3$. This works, but you must continue until no common factor is left.

A ratio of three terms has a simplest form too. The greatest common factor of 6, 9 and 15 is 3, so $6 : 9 : 15 = 2 : 3 : 5$.

## Decimals and fractions

A recipe uses 1.5 cups of milk for every 2 cups of flour. The ratio $1.5 : 2$ is correct, but a ratio of whole numbers is easier to read. Multiply both terms by 2: $1.5 \times 2 = 3$ and $2 \times 2 = 4$. So $1.5 : 2 = 3 : 4$, as in @fig:eqr-decimals.

::: figure fig:eqr-decimals {fig=s9-eqr-decimals width=0.85}
Changing a ratio to whole numbers. (a) $1.5 : 2$ times 2 is $3 : 4$. (b) $\tfrac{1}{2} : \tfrac{3}{4}$ times 4 is $2 : 3$.
:::

For decimals, multiply by 10, 100 or 1000 until both terms are whole numbers, and then simplify. For fractions, multiply by a common denominator. In $\tfrac{1}{2} : \tfrac{3}{4}$, the common denominator is 4, and $\tfrac{1}{2} \times 4 = 2$ and $\tfrac{3}{4} \times 4 = 3$. So $\tfrac{1}{2} : \tfrac{3}{4} = 2 : 3$.

::: example ex:eqr-decimals (A ratio of decimals)
A rope of 0.6 m and a rope of 1.5 m. Write the ratio of the lengths in simplest form.

Step 1. Make whole numbers. Multiply both terms by 10: $0.6 : 1.5 = 6 : 15$.

Step 2. Simplify. The greatest common factor of 6 and 15 is 3, so $6 : 15 = 2 : 5$.

Step 3. Check. $0.6 \div 2 = 0.3$ and $1.5 \div 5 = 0.3$, so both ropes are made of 0.3 m pieces: 2 pieces and 5 pieces.
:::

When the quantities have different units, change them to one unit first, as in @sec:order-and-units. The ratio of 50 cm to 2 m is $50 : 200$, and this is $1 : 4$ in simplest form.

::: pitfall pit:eqr-stop-early (Do not stop too early)
Leo simplifies $18 : 27$ and divides both terms by 3. He gets $6 : 9$ and stops. But 6 and 9 still have the common factor 3, so $6 : 9$ is not in simplest form. The simplest form is $2 : 3$. Divide by the greatest common factor, or test the answer for a common factor before you stop.
:::

::: check chk:eqr-simplest-form
1. Write $15 : 25$ and $28 : 42$ in simplest form.
2. Is $8 : 15$ in simplest form? Explain.
3. Write $2.5 : 4$ as a ratio of whole numbers in simplest form.
4. Write $\tfrac{2}{3} : \tfrac{5}{6}$ as a ratio of whole numbers in simplest form.
5. Write the ratio of 400 g to 1 kg in simplest form.
:::
