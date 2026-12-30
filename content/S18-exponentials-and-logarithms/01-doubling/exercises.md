---
title: Exercises
---

::: exercise exr:dbl-squares {level=1}
On the chessboard of this chapter, how many grains are on square 5, on square 12 and on square 20? How many grains are on squares 1 to 20 together?
:::

::: exercise exr:dbl-tables {level=1}
Which rows grow or decay by a fixed factor? For each one, give the initial value, the factor and the rule $Q_n = a \cdot b^n$.

(a) 2, 10, 50, 250 (b) 64, 48, 36, 27 (c) 1, 4, 9, 16 (d) 10, 7, 4, 1
:::

::: exercise exr:dbl-factors {level=1}
Give the factor of each change, and say whether it is a growth or a decay.

(a) up 12 % (b) down 12 % (c) up 200 % (d) down 2.5 %
:::

::: exercise exr:dbl-values {level=1}
Let $P_n = 3 \cdot 2^n$ and $R_n = 50 \cdot 0.8^n$. Compute $P_0$, $P_4$ and $P_{10}$, and $R_0$, $R_1$ and $R_3$.
:::

::: exercise exr:dbl-past {level=1}
A quantity is $Q(t) = 48 \cdot 2^t$ at time $t$ in years, with $t = 0$ now. Compute $Q(-1)$, $Q(-3)$ and $Q(-4)$. What do these numbers mean?
:::

::: exercise exr:dbl-fold-metre {level=1}
A sheet of paper is 0.1 mm thick. How thick is the stack after 7 folds? After how many folds would the stack first be thicker than 1 m?
:::

::: exercise exr:dbl-half-sum {level=2}
Prove that $\frac12 + \frac14 + \dots + \frac{1}{2^n} = 1 - \frac{1}{2^n}$ for every whole number $n \ge 1$. Use the method of @prop:dbl-sum, or use @prop:dbl-sum itself.
:::

::: exercise exr:dbl-triple-sum {level=2}
(a) Prove that $1 + 3 + 9 + \dots + 3^{n-1} = \frac{3^n - 1}{2}$.

(b) Let $b \ne 1$. Prove that $1 + b + b^2 + \dots + b^{n-1} = \frac{b^n - 1}{b - 1}$.
:::

::: exercise exr:dbl-two-values {level=2}
A quantity grows by a fixed factor. After 2 steps it is 18, and after 5 steps it is 486. Find the factor and the initial value.
:::

::: exercise exr:dbl-offers {level=2}
Two jobs pay 2000 coins a month in the first year. Job A adds 100 coins to the monthly pay each year. Job B adds 4 % each year. Write the monthly pay in year $n + 1$ for each job. In which year does job B first pay more? Use a calculator.
:::

::: exercise exr:dbl-up-down {level=2}
A price rises by 10 % and then falls by 10 %. A second price falls by 10 % and then rises by 10 %. Compare the two final prices with the starting prices. Then prove that a rise of $p$ % followed by a fall of $p$ % always ends below the start, for $0 < p < 100$.
:::

::: exercise exr:dbl-bernoulli-two {level=2}
Let $r \ge 0$. Prove that $(1 + r)^n \ge 1 + nr + \frac{n(n - 1)}{2} r^2$ for every whole number $n \ge 0$. Climb from $n$ to $n + 1$ as in the proof of @prop:dbl-bernoulli.
:::

::: exercise exr:dbl-medicine-tenth {level=2}
The body removes 30 % of a medicine each hour, as in @ex:dbl-medicine. After how many whole hours is less than one tenth of the dose left? Does the answer depend on the dose?
:::

::: exercise exr:dbl-century {level=2}
The people of a country double every 25 years. In 1900 there were 1 million people. By which factor do they grow in a century? How many people were there in 2000, and in 1850, if the rule held?
:::

::: exercise exr:dbl-rows {level=3}
(a) Show that row $k$ of the chessboard, the squares $8k - 7$ to $8k$, holds $255 \cdot 2^{8(k - 1)}$ grains.

(b) Show that the last row holds more than 99 % of all the rice on the board.
:::

::: exercise exr:dbl-hanoi {level=3}
The puzzle of the towers of Hanoi has three pegs and $n$ discs of different sizes. At the start all discs sit on the first peg, the largest at the bottom. A move takes the top disc of a peg to another peg, and a disc may never lie on a smaller disc. The goal is to move all discs to the third peg. Let $M_n$ be the least number of moves. Show that $M_{n+1} = 2M_n + 1$, and deduce that $M_n = 2^n - 1$.
:::

::: exercise exr:dbl-equality {level=3}
For which $r \ge -1$ and whole numbers $n \ge 0$ is the inequality of Bernoulli an equality, $(1 + r)^n = 1 + nr$? Prove your answer.
:::

::: exercise exr:dbl-slow-factor {level=3}
Use @prop:dbl-wins to give a whole number $n$ with $1.01^n > 1000n$. A computer finds that the first such $n \ge 1$ is 1424. Why is your $n$ so much larger?
:::

::: exercise exr:dbl-squaring {level=3 source=biruni1879}
About the year 1000, al-Biruni computed the rice on the chessboard by squaring. Square 2 holds $2$ grains, and squaring gives the count on square 3, then on square 5, then on square 9.

(a) Explain why squaring the count on square $k$ gives the count on square $2k - 1$.

(b) Which squares does the chain of squarings reach? How many squarings give $2^{64}$, and so the total $2^{64} - 1$?

(c) Repeated doubling needs 63 multiplications to reach $2^{63}$. How many multiplications does squaring need for $2^{63} = 2^{32} \cdot 2^{16} \cdot 2^{8} \cdot 2^{4} \cdot 2^{2} \cdot 2^{1}$?
:::

## Talk about it

1. News reports often say that something "grows exponentially" when it grows fast. Is fast growth the same as exponential growth? Find a quantity that grows fast but not by a fixed factor, and one that grows by a fixed factor but slowly at the start.
2. Water lilies cover a pond. Their area doubles each day, and on day 30 they cover the whole pond. On which day did they cover half of it? A quarter? Why does this story surprise people?
3. Project: fold a sheet of paper as often as you can, and measure the thickness after each fold with a ruler. Compare your numbers with $0.1 \cdot 2^n$ mm. Why does folding stop?
4. Find a quantity in your life that decays by a fixed factor: the heat of a cup of tea, the charge of a phone, the price of a used car. How would you check the rule with data?
