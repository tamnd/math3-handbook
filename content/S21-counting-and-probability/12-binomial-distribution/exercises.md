---
title: Exercises
---

::: exercise exr:bdi-which {level=1}
Which of these are $n$ Bernoulli trials for a fixed $n$? Give $n$ and $p$ when they are. (a) A die is rolled 10 times, and a number above 4 is the success. (b) Five cards are dealt from a deck, and a spade is the success. (c) A player takes free throws until the first miss. (d) Each of 50 seeds in a large bag of seeds grows with the probability 0.8, independently, and a seed that grows is the success.
:::

::: exercise exr:bdi-family {level=1}
A family has 4 children. Suppose that each child is a boy with the probability $\frac{1}{2}$, independently. Find the probability of 2 boys and 2 girls. Find the probability that one sex has 3 children and the other has 1. Which is more likely?
:::

::: exercise exr:bdi-shooter {level=1}
A player scores with each shot with the probability 0.4, independently, and takes 8 shots. Find the probability of exactly 3 goals and of at least 1 goal. Find the mean and the standard deviation of the number of goals.
:::

::: exercise exr:bdi-bulbs {level=1}
A factory makes light bulbs, and 3% of them are broken. A box holds 20 bulbs. Find the probability that no bulb in the box is broken, and that at most 1 bulb is broken. Find the expected number of broken bulbs in a box.
:::

::: exercise exr:bdi-seven {level=1}
Make the table of $\operatorname{Bin}(7, \frac{1}{2})$. Find its most likely values with @prop:bdi-mode, and check them in the table.
:::

::: exercise exr:bdi-np {level=1}
A random variable with a binomial distribution has the mean 12 and the standard deviation 3. Find $n$ and $p$.
:::

::: exercise exr:bdi-rolls {level=2}
How many times must you roll a die so that the probability of at least one six is more than 0.9?
:::

::: exercise exr:bdi-planes {level=2}
A plane has 50 seats. The airline sells 52 tickets, because each passenger comes to the flight with the probability 0.9, independently. Find the probability that more passengers come than there are seats. Find the expected number of passengers who come.
:::

::: exercise exr:bdi-series {level=2}
Two teams play a series, and the first team to win 4 games wins the series. Team A wins each game with the probability 0.6, independently. Explain why the probability that A wins the series is the same as the probability that A wins at least 4 games of 7, if all 7 games are played. Find this probability.
:::

::: exercise exr:bdi-mirror {level=2}
Let $X$ have the distribution $\operatorname{Bin}(n, p)$, and $Y$ the distribution $\operatorname{Bin}(n, 1 - p)$. Prove with the formula of @thm:bdi-formula that $P(X = k) = P(Y = n - k)$ for each $k$.
:::

::: exercise exr:bdi-guess {level=2}
A test has 12 questions, and each question has 3 choices. A student guesses each answer. Find the expected number and the standard deviation of the right answers. Find the probability of at least 6 right answers.
:::

::: exercise exr:bdi-which-p {level=2}
Let $X$ have the distribution $\operatorname{Bin}(20, p)$. For which values of $p$ is 5 a most likely value of $X$?
:::

::: exercise exr:bdi-six-tosses {level=2}
A coin gives 5 heads in 6 tosses. Find the probability of a result at least as far from 3 in either direction, for a fair coin. Do you doubt the coin? How many heads in 6 tosses would make you doubt it?
:::

::: exercise exr:bdi-even {level=3}
Let $X$ have the distribution $\operatorname{Bin}(n, p)$, and $q = 1 - p$. Prove that
$$ P(X \text{ is even}) = \frac{1 + (q - p)^n}{2}. $$
Check the rule for $n = 2$.
:::

::: exercise exr:bdi-mean-direct {level=3}
Use the rule $k \binom{n}{k} = n \binom{n-1}{k-1}$ of @prop:cmb-chair and @thm:bnt-binomial to prove $E(X) = np$ for the distribution $\operatorname{Bin}(n, p)$ from the definition of the expected value.
:::

::: exercise exr:bdi-sum {level=3}
Let $X$ be the number of successes in the first $m$ of $m + n$ Bernoulli trials, and $Y$ the number of successes in the last $n$ of them. Explain why $X + Y$ has the distribution $\operatorname{Bin}(m + n, p)$. Compare the two ways to find $P(X + Y = k)$, and deduce the rule of @exr:bnt-vandermonde.
:::

::: exercise exr:bdi-points {level=4}
Two players play a game of rounds, and each round is won by each player with the probability $\frac{1}{2}$. The first player to win a fixed number of rounds wins the stake. The game stops when player A needs 2 more rounds and player B needs 3 more rounds. (a) Explain why the game ends in at most 4 more rounds. (b) Find the probability that A wins, and divide a stake of 32 coins in a fair way. (c) Find a formula for the probability that A wins when A needs $a$ more rounds and B needs $b$ more rounds.
:::

::: exercise exr:bdi-how-many {level=4}
Let $X$ be the number of heads in $n$ tosses of a coin with the probability $p$ of heads. (a) Use @exr:rvr-chebyshev to prove that
$$ P\left(\left|\frac{X}{n} - p\right| \ge 0.1\right) \le \frac{p(1 - p)}{0.01\, n} \le \frac{25}{n}. $$
(b) How many tosses make this probability at most 0.05, for each $p$? (c) Explain why, for each $\varepsilon > 0$, the probability that $\frac{X}{n}$ differs from $p$ by at least $\varepsilon$ goes to 0 as $n$ grows.
:::

## Talk about it

1. A forecast says "70% chance of rain" for each of the next 10 days. Is the number of rainy days a binomial random variable? Discuss the three conditions of @sec:bdi-trials.
2. The most likely number of heads in 100 tosses has a probability of only 0.08. How can a value be the most likely value and still be unlikely?
3. After 16 heads in 20 tosses, a friend says "the probability that the coin is fair is 0.012". What is wrong with this sentence?
4. Project. Each pupil tosses a coin 20 times and writes down the number of heads. Collect the numbers of the class in a bar chart, and compare it with @fig:bdi-tail. Find the mean and the standard deviation of the numbers, and compare them with 10 and $\sqrt{5} \approx 2.24$. What part of the numbers lies from 8 to 12? The binomial distribution gives about 0.74.
