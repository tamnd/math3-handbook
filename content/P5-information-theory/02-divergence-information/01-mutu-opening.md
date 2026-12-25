---
title: A wrong belief
---

A coin has the chance $0.5$ of heads. A player believes that the chance is $0.9$. Before each toss he divides all his money: a part goes on heads and the rest goes on tails. The bank pays back twice the money on the side that shows. What does the wrong belief cost him?

A player who puts the part $b$ on heads multiplies his money by $2b$ after heads and by $2(1 - b)$ after tails. So $100$ tosses with $50$ heads multiply it by $(4b(1 - b))^{50}$. For $b = 0.5$ this is $1$. For $b = 0.9$ it is $0.36^{50}$, which is less than $10^{-22}$.

The logarithm turns the product into a sum. In one toss the mean change of $\log(\text{money})$ is
$$ 0.5 \log(2 \cdot 0.9) + 0.5 \log(2 \cdot 0.1) = 0.5 \cdot 0.848 - 0.5 \cdot 2.322 = -0.737 . $$ {#eq:mutu-bet}
So a player who trusts his belief loses $0.737$ doublings of his money for each toss, on average. After $100$ tosses with $50$ heads his money has the factor $2^{-73.7}$.

## The other mistake

Now let the coin have the chance $0.9$, and let the player believe in a fair coin. He puts half on each side, and his money never changes. He loses nothing, but he misses a gain. A player who knows the true chance puts $0.9$ on heads. His mean change is
$$ 0.9 \log(2 \cdot 0.9) + 0.1 \log(2 \cdot 0.1) = 0.763 - 0.232 = 0.531 $$ {#eq:mutu-bet-two}
for each toss. The wrong belief costs $0.531$ doublings, and not $0.737$. So the two mistakes have different prices. It is worse to be nearly sure of something false than to be too careful.

Is $b = 0.9$ the best choice when the chance is $0.9$? For the chance $a$ and the bet $b$, both between $0$ and $1$ and not at the ends, the mean change is $1 + a \log b + (1 - a) \log(1 - b)$. Its derivative in $b$ has the sign of $\frac ab - \frac{1 - a}{1 - b}$, so it is positive for $b < a$ and negative for $b > a$. The best bet is $b = a$. In both games above, the cost is therefore the best mean change minus the mean change of the player:
$$ a \log \frac ab + (1 - a) \log \frac{1 - a}{1 - b} . $$ {#eq:mutu-cost}

## The same cost in questions

The same number appears in the game of questions of Chapter 1. There a letter $x$ with the probability $2^{-k}$ is found with $k$ questions with the answers yes and no. Suppose that somebody believes in the law $q = (\frac12, \frac14, \frac18, \frac1{16}, \frac1{64}, \frac1{64}, \frac1{64}, \frac1{64})$ on eight letters. He asks $1, 2, 3, 4, 6, 6, 6, 6$ questions for them. If $q$ is right, he needs $2$ questions on average, the entropy of $q$.

But let all eight letters have the same probability. Then he needs $\frac{34}8 = 4.25$ questions on average, while three questions are enough for a player who knows this. The wrong belief costs $1.25$ questions for each letter.

If instead $q$ is true and somebody believes in the uniform law, he always asks $3$ questions, where $2$ are enough on average. This mistake costs $1$ question. Again the two directions differ.

The next section gives this cost a name and proves that it is never negative. The rest of the chapter uses it for three kinds of questions. How much does one variable say about another one, and how much of this survives noise? How many samples tell two laws apart? Which law should we choose when we know only some of its means?

::: check chk:mutu-opening
1. The coin has the chance $0.5$, and the player bets as if it were $0.75$. What is his mean change of $\log(\text{money})$ for each toss?
2. The player of the first game puts all his money on heads each time. What happens to $\log(\text{money})$, and what is the value of @eq:mutu-cost for $a = 0.5$ and $b = 1$?
:::
