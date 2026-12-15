---
title: Rate, time and principal
---

The formula $I = P \times \tfrac{r}{100} \times t$ joins four numbers: the interest, the principal, the rate and the time. If you know three of them, you can find the fourth. Each problem of this section asks for one of them.

## Finding the rate

A bank pays 90 of interest in one year on 1500. What is the rate? The rate is the percent that 90 is of 1500. @fig:sint-find-rate finds it on a double number line.

::: figure fig:sint-find-rate {fig=s9-sint-find-rate width=1}
Finding the rate. 1 % of 1500 is 15. The interest 90 is 6 steps of 15, so it is 6 % of the principal.
:::

With @prop:pct-what: $\tfrac{90}{1500} \times 100 = 6$, so the rate is 6 % a year. When the time is more than one year, first divide the interest by the time to get the interest for one year.

::: proposition prop:sint-unknowns (The rate, the time and the principal)
Let $I$ be the simple interest on a principal $P$ at $r$ % a year for $t$ years, with $P$, $r$ and $t$ not 0. Then
$$r = \frac{100 \times I}{P \times t}, \qquad t = \frac{100 \times I}{P \times r}, \qquad P = \frac{100 \times I}{r \times t}.$$
:::

::: proof
By @prop:sint-formula, $I = P \times \tfrac{r}{100} \times t$. Multiply both sides by 100: $100 \times I = P \times r \times t$. To find $r$, divide both sides by $P \times t$. To find $t$, divide both sides by $P \times r$. To find $P$, divide both sides by $r \times t$.
:::

You do not need to learn the three forms. Start from $100 \times I = P \times r \times t$ and divide by the two numbers that you know.

::: example ex:sint-find-rate (The rate of a loan)
A loan of 2000 for 3 years costs 360 of simple interest. What is the rate?

The interest for one year is $360 \div 3 = 120$. And $\tfrac{120}{2000} \times 100 = 6$. The rate is 6 % a year. With the form of @prop:sint-unknowns: $r = \tfrac{100 \times 360}{2000 \times 3} = \tfrac{36{,}000}{6000} = 6$.
:::

## Finding the time

Mai saves 800 at 5 % a year. How many years does it take to grow to 1000? The interest for one year is 5 % of 800, which is 40. She needs $1000 - 800 = 200$ of interest. @fig:sint-find-time counts the years.

::: figure fig:sint-find-time {fig=s9-sint-find-time width=1}
Finding the time. Each year adds 40. From 800 to 1000 there are 5 steps of 40, so it takes 5 years.
:::

In one step: $t = \tfrac{100 \times 200}{800 \times 5} = \tfrac{20{,}000}{4000} = 5$ years.

::: example ex:sint-double (How long to double)
How many years does a sum take to double at 4 % a year, with simple interest?

To double, the sum needs interest equal to the principal: $I = P$. Each year adds 4 % of $P$. So it needs $100 \div 4 = 25$ years. The answer does not depend on the principal.
:::

## Finding the principal

Leo wants interest of 150 in 3 years at 5 % a year. How much must he save? The interest for one year is $150 \div 3 = 50$. And 50 is 5 % of the principal. By @prop:pct-whole, the principal is $50 \times \tfrac{100}{5} = 1000$.

::: example ex:sint-find-principal (How much to save)
A family wants 600 of interest each year from a bank that pays 3 % a year. How much must it save?

600 is 3 % of the principal. 1 % is $600 \div 3 = 200$, so 100 % is $100 \times 200 = 20{,}000$. The family must save $20{,}000$.
:::

::: pitfall pit:sint-time-first (Use the interest for one year)
A loan of 1000 costs 240 of interest in 4 years. Leo says that the rate is $\tfrac{240}{1000} \times 100 = 24$ %. But 240 is the interest for 4 years, and the rate is for one year. The interest for one year is $240 \div 4 = 60$, so the rate is 6 % a year.
:::

::: check chk:sint-unknowns
1. 2500 earns 300 of simple interest in 4 years. Find the rate.
2. How many years does 1200 at 5 % a year take to earn 240 of simple interest?
3. What principal earns 90 of simple interest in 2 years at 3 % a year?
:::
