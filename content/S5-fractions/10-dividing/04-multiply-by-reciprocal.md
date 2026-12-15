---
title: Divide by multiplying
---

We now have all the parts of a rule for dividing by any fraction.

## Two steps

How many $\frac{2}{3}$ are in 2? Look at @fig:fdiv-two-steps.

1. First count the thirds in 2. Each whole has 3 thirds, so 2 has $2 \times 3 = 6$ thirds.
2. Then put the thirds in groups of 2 thirds. There are $6 \div 2 = 3$ groups.

::: figure fig:fdiv-two-steps {fig=s5-div-two-steps width=0.9}
Two wholes are 6 thirds. In groups of 2 thirds, they make 3 groups.
:::

So $2 \div \frac{2}{3} = 3$. Look at the two steps. We multiplied by 3, and then we divided by 2. That is the same as to multiply by $\frac{3}{2}$, the reciprocal of $\frac{2}{3}$:

$$2 \div \frac{2}{3} = 2 \times \frac{3}{2} = 3.$$

::: proposition prop:fdiv-invert-multiply (Divide by multiplying by the reciprocal)
For a number $p$ and a fraction $\frac{a}{b}$ with $a$ and $b$ not 0,
$$p \div \frac{a}{b} = p \times \frac{b}{a}.$$
:::

::: proof (Why it works)
$p \div \frac{a}{b}$ asks how many groups of $a$ parts of size $\frac{1}{b}$ are in $p$. Step 1: $p$ is $p \times b$ parts of size $\frac{1}{b}$, because each whole is $b$ parts. Step 2: groups of $a$ parts make $(p \times b) \div a$ groups. To multiply by $b$ and then divide by $a$ is to multiply by $\frac{b}{a}$, as in Chapter 8. So the answer is $p \times \frac{b}{a}$. The picture in @fig:fdiv-two-steps shows the two steps for $p = 2$ and $\frac{a}{b} = \frac{2}{3}$.
:::

In short: to divide by a fraction, multiply by its reciprocal. The first number stays as it is. Only the second number, the one we divide by, is turned upside down.

::: example ex:fdiv-fraction-by-fraction (A fraction divided by a fraction)
Find $\frac{3}{5} \div \frac{3}{10}$. Multiply by the reciprocal: $\frac{3}{5} \times \frac{10}{3} = \frac{30}{15} = 2$. Check with the same denominator: $\frac{3}{5} = \frac{6}{10}$, and $\frac{6}{10} \div \frac{3}{10} = 6 \div 3 = 2$.
:::

## A story for a division

In a study of teachers, Liping Ma asked them to find $1\frac{3}{4} \div \frac{1}{2}$ and to make up a story for it [@ma1999, Chapter 3]. Many of them found the answer with the rule. But many of their stories were stories for a different division, such as "share $1\frac{3}{4}$ pizzas between 2 people". That story is $1\frac{3}{4} \div 2$.

A good story asks how many halves are in $1\frac{3}{4}$. For example: "Kim has $1\frac{3}{4}$ kg of rice. She puts $\frac{1}{2}$ kg in each bag. How many bags can she fill?" Look at @fig:fdiv-ma. Each half is 2 quarters. There are 3 full halves, and 1 quarter is left. That quarter is half of a half.

::: figure fig:fdiv-ma {fig=s5-div-ma width=0.9}
$1\frac{3}{4}$ in halves: 3 halves and $\frac{1}{2}$ of a half.
:::

So Kim fills 3 bags, and a fourth bag is half full. The answer is $3\frac{1}{2}$. With the rule:

$$1\tfrac{3}{4} \div \frac{1}{2} = \frac{7}{4} \times \frac{2}{1} = \frac{14}{4} = 3\tfrac{1}{2}.$$

::: example ex:fdiv-mixed-by-mixed (A mixed number divided by a mixed number)
Kim has $2\frac{1}{2}$ l of water. A bottle holds $1\frac{2}{3}$ l. How many bottles can she fill? First write the mixed numbers as fractions: $2\frac{1}{2} = \frac{5}{2}$ and $1\frac{2}{3} = \frac{5}{3}$. Then multiply by the reciprocal:
$$\frac{5}{2} \div \frac{5}{3} = \frac{5}{2} \times \frac{3}{5} = \frac{15}{10} = 1\tfrac{1}{2}.$$
She fills 1 bottle, and a second bottle is half full. Check: $1\frac{1}{2} \times 1\frac{2}{3} = \frac{3}{2} \times \frac{5}{3} = \frac{5}{2} = 2\frac{1}{2}$.
:::

## Is the answer sensible?

Before you divide, think about the size of the answer.

- If you divide by a number less than 1, more than one piece fits in each whole. The answer is bigger than the first number: $6 \div \frac{2}{3} = 9$.
- If you divide by 1, the answer is the first number: $6 \div 1 = 6$.
- If you divide by a number more than 1, the answer is smaller than the first number: $6 \div \frac{3}{2} = 4$.

This is the same as in Chapter 9, because to divide by $\frac{2}{3}$ is to multiply by $\frac{3}{2}$, which is more than 1. Use it to check your work. If you find $6 \div \frac{2}{3} = 4$, the answer is too small: you multiplied by $\frac{2}{3}$ and not by its reciprocal.

::: pitfall pit:fdiv-flip-wrong (Turn only the divisor)
Some readers turn the first fraction upside down, or both fractions. In $\frac{2}{3} \div \frac{4}{5}$, keep $\frac{2}{3}$ and turn $\frac{4}{5}$: $\frac{2}{3} \times \frac{5}{4} = \frac{10}{12} = \frac{5}{6}$. Check that the answer makes sense: $\frac{4}{5}$ is a little more than $\frac{2}{3}$, so it fits in $\frac{2}{3}$ less than one time.
:::

::: check chk:fdiv-invert
1. Find $3 \div \frac{3}{5}$.
2. Find $\frac{5}{6} \div \frac{1}{3}$.
3. Make up a story for $2 \div \frac{1}{4}$. Then find the answer.
:::
