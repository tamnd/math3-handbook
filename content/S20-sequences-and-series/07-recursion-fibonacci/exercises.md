---
title: Exercises
---

::: exercise exr:rcs-first-terms {level=1}
Write the first five terms of each sequence. (a) $a_1 = 3$ and $a_{n+1} = 2a_n - 1$. (b) $a_1 = 1$ and $a_{n+1} = a_n + 2n$. (c) $a_1 = 1$ and $a_{n+1} = \frac{1}{1 + a_n}$. What do you see in the fractions of (c)?
:::

::: exercise exr:rcs-to-rule {level=1}
Give a recursive rule and an explicit formula for each sequence. (a) 5, 8, 11, 14, and so on. (b) 3, 6, 12, 24, and so on. (c) 1, 4, 9, 16, and so on, with a rule that uses only additions.
:::

::: exercise exr:rcs-fib-table {level=1}
Continue the table of @sec:rcs-rabbits to $F_{25}$. Then use @prop:rcs-sum to find $F_1 + F_2 + \dots + F_{20}$.
:::

::: exercise exr:rcs-backwards {level=1}
Use the rule $F_{n+2} = F_{n+1} + F_n$ backwards to compute $F_0, F_{-1}, F_{-2}, \dots, F_{-6}$. Compare $F_{-n}$ with $F_n$. What is the pattern?
:::

::: exercise exr:rcs-stairs-five {level=1}
List all the ways to climb 5 steps with strides of 1 and 2. Check that there are $F_6$ of them, and sort them by the first stride as in the proof of @prop:rcs-stairs.
:::

::: exercise exr:rcs-pond-limit {level=1}
A tank has 100 litres of water. Each day 10 % of the water leaks out, and then 50 litres flow in. So $a_1 = 100$ and $a_{n+1} = 0.9a_n + 50$. Find the fixed point, the explicit formula and $a_{10}$ to one decimal place.
:::

::: exercise exr:rcs-lucas {level=1}
The Lucas numbers have $L_1 = 1$, $L_2 = 3$ and $L_{n+2} = L_{n+1} + L_n$. Write $L_1$ to $L_{10}$. Check that $L_n = F_{n-1} + F_{n+1}$ for $n = 2$ to $6$.
:::

::: exercise exr:rcs-odd-sum {level=2}
Compute $F_1 + F_3 + F_5 + \dots + F_{2n-1}$ for $n = 1, 2, 3, 4$ and guess a formula. Then prove it with @thm:sig-telescope. Use $F_{2k-1} = F_{2k} - F_{2k-2}$.
:::

::: exercise exr:rcs-even-sum {level=2}
Prove that $F_2 + F_4 + \dots + F_{2n} = F_{2n+1} - 1$. Use @prop:rcs-sum and @exr:rcs-odd-sum, or a telescoping sum.
:::

::: exercise exr:rcs-three {level=2}
Write the remainders of $F_1, F_2, \dots, F_{16}$ on division by 3. Show that the remainders repeat with period 8, and that 3 divides $F_n$ when 4 divides $n$, and only then.
:::

::: exercise exr:rcs-strings {level=2}
A string of length $n$ is a list of $n$ digits, each 0 or 1. Count the strings of length $n$ that have no two neighbour digits both 1, for $n = 1, 2, 3, 4$. Look at the first digit and show that the counts follow the Fibonacci rule. Which Fibonacci number is the count?
:::

::: exercise exr:rcs-three-steps {level=2}
Now you can climb with strides of 1, 2 or 3 steps. Let $t_n$ be the number of ways to climb $n$ steps. Find $t_1$, $t_2$ and $t_3$, give a rule for $t_{n+3}$, and compute $t_4$ to $t_7$.
:::

::: exercise exr:rcs-dose {level=2}
A patient takes 100 mg of a medicine each morning. In one day the body removes 25 % of the medicine that is in it. Let $a_n$ be the mass in the body directly after the dose of day $n$, so $a_1 = 100$. Give the rule for $a_{n+1}$, the fixed point and the explicit formula. How many doses does it take until $a_n$ is more than 390 mg?
:::

::: exercise exr:rcs-golden-power {level=2}
Use $\phi^2 = \phi + 1$ to write $\phi^3$, $\phi^4$ and $\phi^5$ in the form $a\phi + b$ with whole numbers $a$ and $b$. Show that if $\phi^n = F_n \phi + F_{n-1}$, then $\phi^{n+1} = F_{n+1}\phi + F_n$. Use it to compute $\phi^{10}$ to three decimal places.
:::

::: exercise exr:rcs-puzzle-two {level=2}
Cut a square of $13 \times 13$ in the way of @ex:rcs-puzzle, with the lengths 5 and 8 in place of 3 and 5. The pieces seem to fill a rectangle of $8 \times 21$. Compare the areas, and explain the difference with Cassini's identity. Is there a gap or an overlap?
:::

::: exercise exr:rcs-gap {level=3}
Let $d_n = F_{n+1} - \phi F_n$. Use $\phi + \psi = 1$ and $\phi\psi = -1$ to show that $d_{n+1} = \psi d_n$. Then show that $d_n = \psi^n$ for every $n \ge 1$.
:::

::: exercise exr:rcs-gcd {level=3}
Show that two neighbour Fibonacci numbers $F_n$ and $F_{n+1}$ have no common divisor larger than 1.
:::

::: exercise exr:rcs-pell {level=3}
A strip of length $n$ is tiled with dominoes and with squares, and each square is red or blue. Let $p_n$ be the number of tilings. Show that $p_1 = 2$, $p_2 = 5$ and $p_{n+2} = 2p_{n+1} + p_n$. Compute $p_3$ to $p_6$. Near which number do the ratios $\frac{p_{n+1}}{p_n}$ settle?
:::

## Talk about it

1. A recursive rule and an explicit formula can give the same sequence. When is the rule easier to use, and when is the formula easier? Think of a spreadsheet and of a calculator.
2. People often say that the golden ratio is in flowers, shells and famous buildings. How would you test such a claim with a ruler and with numbers? What would count as evidence?
3. The Fibonacci numbers were known in India long before Leonardo (see the notes). Why do you think that the numbers carry his name?
