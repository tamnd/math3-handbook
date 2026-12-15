---
title: "The mean of a sum"
---

To find $E(X)$ from the definition, you need the whole distribution of $X$. For the number of pupils with their own card in the opening question, the distribution needs the derangements of Chapter 6. In this section we find the mean with no distribution at all. The tool is one rule: the mean of a sum is the sum of the means.

## Linearity of expectation

::: theorem thm:rvr-linearity (The mean of a sum)
Let $X$ and $Y$ be random variables on the same sample space. Then
$$ E(X + Y) = E(X) + E(Y). $$
More generally, $E(X_1 + X_2 + \dots + X_n) = E(X_1) + E(X_2) + \dots + E(X_n)$ for random variables $X_1, \dots, X_n$ on the same sample space.
:::

::: proof
By @thm:rvr-outcomes,
$$ E(X + Y) = \sum_{\omega} \big(X(\omega) + Y(\omega)\big)\, p(\omega) = \sum_{\omega} X(\omega)\, p(\omega) + \sum_{\omega} Y(\omega)\, p(\omega) = E(X) + E(Y). $$
For $n$ random variables, use the rule for two of them $n - 1$ times: $E(X_1 + \dots + X_n) = E(X_1 + \dots + X_{n-1}) + E(X_n)$, and so on.
:::

This rule is the **linearity of expectation**. With @prop:rvr-linear it gives $E(aX + bY + c) = aE(X) + bE(Y) + c$. The rule has no condition. The random variables $X$ and $Y$ can be linked in any way. For example, $Y$ can be a function of $X$.

For two dice, the sum is $S = R + B$, the red number plus the blue number. Each of them has the mean 3.5, so $E(S) = 3.5 + 3.5 = 7$, with no table. For ten dice, the expected sum is $10 \cdot 3.5 = 35$, although the distribution of that sum is long to compute.

## Indicator variables

::: definition def:rvr-indicator (Indicator variable) {lean="none: the school name for the indicator function of an event, Set.indicator with the value 1 in Mathlib"}
Let $A$ be an event. The **indicator variable** of $A$ is the random variable $I_A$ with $I_A(\omega) = 1$ if $\omega$ is in $A$, and $I_A(\omega) = 0$ if $\omega$ is not in $A$.
:::

So $I_A = 1$ when $A$ happens and $I_A = 0$ when it does not. Its distribution has two values: $P(I_A = 1) = P(A)$ and $P(I_A = 0) = 1 - P(A)$. So
$$ E(I_A) = 1 \cdot P(A) + 0 \cdot (1 - P(A)) = P(A). $$

Now suppose that $X$ counts how many of the events $A_1, \dots, A_n$ happen. At each outcome, the sum $I_{A_1} + \dots + I_{A_n}$ adds 1 for each event that happens and 0 for each event that does not. So $X = I_{A_1} + \dots + I_{A_n}$, and linearity gives
$$ E(X) = P(A_1) + P(A_2) + \dots + P(A_n). $$
To find the mean of a count, add the probabilities of the events that it counts. We do not need to know how the events are linked.

::: example ex:rvr-own-cards (Pupils with their own card)
Deal $n$ cards with the names of $n$ pupils, one card to each pupil, in a random order. Let $A_i$ be the event that pupil $i$ gets their own card. The deals in which this happens are the arrangements of the other $n - 1$ cards, so $P(A_i) = \frac{(n - 1)!}{n!} = \frac{1}{n}$. The number $X$ of pupils with their own card is $I_{A_1} + \dots + I_{A_n}$, so
$$ E(X) = n \cdot \frac{1}{n} = 1. $$
This is the answer to the opening question, for each $n$. @fig:rvr-table checks it for $n = 3$. For $n = 5$, @prop:inx-fixed gives the numbers of draws with $k = 0, 1, \dots, 5$ fixed names as 44, 45, 20, 10, 0 and 1, and indeed $\frac{45 + 2 \cdot 20 + 3 \cdot 10 + 5 \cdot 1}{120} = \frac{120}{120} = 1$.
:::

::: figure fig:rvr-table {fig=s21-rvr-table width=0.75}
The 6 deals of 3 cards to 3 pupils, one deal in each row. The columns $I_1$, $I_2$ and $I_3$ show 1 when pupil 1, 2 or 3 gets their own card, and the last column is their sum $X$. Each of the columns $I_1$, $I_2$ and $I_3$ has two 1s, so the column $X$ adds up to $2 + 2 + 2 = 6$, and $E(X) = \frac{6}{6} = 1$.
:::

::: example ex:rvr-faces (Faces in six rolls)
Roll a die 6 times. How many different faces do you expect to see? Let $A_j$ be the event that the face $j$ comes at least once. By the rule of the complement, $P(A_j) = 1 - \left(\frac{5}{6}\right)^6 = 1 - \frac{15\,625}{46\,656} \approx 0.665$. The number of different faces is $I_{A_1} + \dots + I_{A_6}$, so its mean is $6 \cdot 0.665 \approx 3.99$. On average, six rolls show only about 4 of the 6 faces.
:::

::: example ex:rvr-aces-five (Aces in five cards)
Deal 5 cards, and let $A$ be the number of aces. Let $C_i$ be the event that card number $i$ of the deal is an ace. Each card of the deal is an ace with the probability $\frac{4}{52} = \frac{1}{13}$, as in @ex:eql-second-card. So $E(A) = \frac{5}{13}$. For two cards the rule gives $\frac{2}{13}$, the answer of item 4 of @chk:rvr-expected.
:::

::: pitfall pit:rvr-product (The mean of a product)
Linearity is a rule for sums. For a product, $E(XY) = E(X)E(Y)$ is false in general. Toss one coin, and let $X = Y$ be the indicator of heads. Then $XY = X$, because $1 \cdot 1 = 1$ and $0 \cdot 0 = 0$. So $E(XY) = \frac{1}{2}$, but $E(X)E(Y) = \frac{1}{4}$. @sec:rvr-spread shows when the rule for products is true.
:::

::: check chk:rvr-linearity
1. Find the expected sum of the numbers on 4 dice.
2. A test has 20 questions, each with 4 answers to choose from. Lan guesses each answer at random. Find the expected number of right answers.
3. Toss a coin 10 times. A "change" is a place where a toss differs from the toss before it. Find the expected number of changes.
4. Six friends play Secret Santa. Use the number $D_6 = 265$ of Chapter 6 to find the probability that nobody gets their own name. What is the expected number of friends who get their own name?
:::
