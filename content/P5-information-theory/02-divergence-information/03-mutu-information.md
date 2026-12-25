---
title: Mutual information
---

Two letters $X$ and $Y$ are sent to a friend. A player who knows both marginals but does not know that the letters depend on each other works with the law $P_X(x) P_Y(y)$. He pays for this wrong belief with the divergence of the true joint law from the product. The cost is a measure of how much $X$ and $Y$ say about each other.

::: definition def:mutu-information (Mutual information) {lean="none: not in Mathlib"}
Let $X$ and $Y$ be random variables with values in finite sets. The **mutual information** of $X$ and $Y$ is
$$ I(X; Y) = \sum_{x, y} P_{XY}(x, y) \log \frac{P_{XY}(x, y)}{P_X(x) P_Y(y)} . $$ {#eq:mutu-information}
This is the divergence of $P_{XY}$ from the law of two independent variables with the same marginals.
:::

If $P_{XY}(x, y) > 0$, then $P_X(x)$ and $P_Y(y)$ are positive too. So mutual information is always finite. By @thm:mutu-nonnegative it is never negative, and it is $0$ exactly if $X$ and $Y$ are independent. It is symmetric: $I(X; Y) = I(Y; X)$. A comma joins variables into one, so $I(X; Y, Z)$ is the information between $X$ and the pair $(Y, Z)$.

::: proposition prop:mutu-forms (Four forms of mutual information) {lean="none: not in Mathlib"}
For all $X$ and $Y$ with finitely many values,
$$ I(X; Y) = H(X) + H(Y) - H(X, Y) = H(X) - H(X \mid Y) = H(Y) - H(Y \mid X) . $$ {#eq:mutu-forms}
If $W_x$ is the conditional law of $Y$ given $X = x$, then also
$$ I(X; Y) = \sum_{x : P_X(x) > 0} P_X(x) \, D(W_x \,\Vert\, P_Y) . $$ {#eq:mutu-mean-divergence}
:::

::: proof
All terms of @eq:mutu-information with $P_{XY}(x, y) > 0$ are finite. Write the logarithm as $\log \frac1{P_X(x)} + \log \frac1{P_Y(y)} - \log \frac1{P_{XY}(x, y)}$. The mean of the first part is $H(X)$, since the sum over $y$ of $P_{XY}(x, y)$ is $P_X(x)$. In the same way the other parts give $H(Y)$ and $H(X, Y)$. By @thm:entr-chain-rule, $H(X, Y) = H(Y) + H(X \mid Y) = H(X) + H(Y \mid X)$. This gives @eq:mutu-forms.

For @eq:mutu-mean-divergence use @prop:mutu-divergence-chain. The first marginals of $P_{XY}$ and of the product are both $P_X$, so their divergence is $0$. The conditional laws of $y$ given $x$ are $W_x$ and $P_Y$.
:::

So $I(X; Y)$ is the number of bits by which $Y$ makes $X$ less uncertain, on average, and also the other way round. It follows that $I(X; Y) \le \min(H(X), H(Y))$. For $Y = X$ we get $I(X; X) = H(X)$. @fig:mutu-bars shows how the four quantities fit together.

::: figure fig:mutu-bars {fig=p5-mutu-bars width=1.0}
The quantities of the table in @ex:mutu-table as bars on one scale. The bar for $H(X, Y) = 2.366$ is covered by $H(X) = 1$ and $H(Y \mid X) = 1.366$, and also by $H(X \mid Y) = 0.785$ and $H(Y) = 1.581$. The information $I(X; Y) = 0.215$ is the overlap of the bars for $H(X)$ and $H(Y)$.
:::

::: example ex:mutu-table (The table of Chapter 1)
Let $X$ have two values and $Y$ three, with the joint probabilities
$$ \begin{array}{c|ccc} & y_1 & y_2 & y_3 \\ \hline x_1 & 0.3 & 0.1 & 0.1 \\ x_2 & 0.05 & 0.25 & 0.2 \end{array} $$
The entropies are $H(X) = 1$, $H(Y) = 1.5813$ and $H(X, Y) = 2.3660$. So $I(X; Y) = 1 + 1.5813 - 2.3660 = 0.2153$ bits.

The form @eq:mutu-mean-divergence shows where the information comes from. The law of $Y$ is $(0.35, 0.35, 0.3)$. Given $x_1$ it is $(0.6, 0.2, 0.2)$, with the divergence $0.1881$. Given $x_2$ it is $(0.1, 0.5, 0.4)$, with the divergence $0.2426$. The mean is $0.2153$.
:::

::: example ex:mutu-two-bits (Two bits and their sum)
Let $X$ and $Y$ be independent fair bits and $S = X + Y$. The law of $S$ on $\{0, 1, 2\}$ is $(\frac14, \frac12, \frac14)$, so $H(S) = 1.5$. If $X$ is known, $S$ still has the uncertainty of $Y$, which is $1$ bit. So $I(X; S) = 1.5 - 1 = 0.5$.

We can check this from the other side. For $S = 0$ or $S = 2$ we know $X$, and for $S = 1$ we know nothing about it. Hence $H(X \mid S) = \frac12$ and $I(X; S) = 1 - \frac12$. The pair $(X, Y)$ fixes $S$, so $I(X, Y; S) = H(S) = 1.5$.
:::

::: example ex:mutu-noisy-bit (A noisy copy of a bit)
Let $X$ be a bit with $\mathbb{P}(X = 1) = a$, and let $Y$ be the output of the binary symmetric channel with the noise $p$. Given $X$, the law of $Y$ has the entropy $h(p)$ for both inputs. The output is $1$ with the probability $a * p$. So
$$ I(X; Y) = h(a * p) - h(p) . $$ {#eq:mutu-noisy-bit}
For $p = 0.1$ this is $1 - 0.469 = 0.531$ for a fair bit, and $h(0.18) - h(0.1) = 0.211$ for $a = 0.1$.
:::

## Information given a third variable

::: definition def:mutu-conditional (Conditional mutual information) {lean="none: not in Mathlib"}
Let $X, Y, Z$ be random variables with values in finite sets. For $z$ with $\mathbb{P}(Z = z) > 0$ let $I(X; Y \mid Z = z)$ be the mutual information of $X$ and $Y$ under the conditional law given $Z = z$. The **conditional mutual information** is
$$ I(X; Y \mid Z) = \sum_{z : \mathbb{P}(Z = z) > 0} \mathbb{P}(Z = z) \, I(X; Y \mid Z = z) . $$ {#eq:mutu-conditional}
:::

It is a mean of numbers that are not negative. So $I(X; Y \mid Z) \ge 0$, with equality exactly if $X$ and $Y$ are independent given each value $z$ of positive probability. Apply @prop:mutu-forms for each $z$ and take the mean. This gives
$$ I(X; Y \mid Z) = H(X \mid Z) - H(X \mid Y, Z) = H(Y \mid Z) - H(Y \mid X, Z) . $$ {#eq:mutu-conditional-forms}

::: theorem thm:mutu-chain-rule (Chain rule for information) {lean="none: not in Mathlib"}
For random variables $X_1, \ldots, X_n, Y, Z$ with finitely many values,
$$ I(X_1, \ldots, X_n; Y) = \sum_{i=1}^n I(X_i; Y \mid X^{i-1}) , $$ {#eq:mutu-chain-rule}
$$ I(X_1, \ldots, X_n; Y \mid Z) = \sum_{i=1}^n I(X_i; Y \mid X^{i-1}, Z) . $$ {#eq:mutu-chain-rule-z}
For $i = 1$ there is no condition $X^{i-1}$.
:::

::: proof
The second formula with a constant $Z$ is the first one. By @thm:entr-chain-rule, used under each condition $Z = z$ and under each condition $(Y, Z) = (y, z)$ of positive probability,
$$ H(X^n \mid Z) = \sum_{i=1}^n H(X_i \mid X^{i-1}, Z) , \qquad H(X^n \mid Y, Z) = \sum_{i=1}^n H(X_i \mid X^{i-1}, Y, Z) . $$
All these numbers are finite. By @eq:mutu-conditional-forms the difference of the left sides is $I(X^n; Y \mid Z)$. The difference of the terms with the index $i$ is $I(X_i; Y \mid X^{i-1}, Z)$.
:::

The order of the variables is free. For three variables this gives two expansions of the same number,
$$ I(X; Y, Z) = I(X; Y) + I(X; Z \mid Y) = I(X; Z) + I(X; Y \mid Z) . $$ {#eq:mutu-two-expansions}
Most proofs of this chapter start from these two lines. One conclusion is that more variables never say less: $I(X; Y) \le I(X; Y, Z)$.

In @ex:mutu-two-bits, $I(X, Y; S) = I(X; S) + I(Y; S \mid X)$. The first term is $0.5$. If $X$ is known, then $S$ tells $Y$ exactly, so the second term is $1$. The sum is $1.5$, as before.

::: pitfall pit:mutu-condition (A condition can raise or lower the information)
A condition never raises entropy on average, by @thm:entr-conditioning. For information there is no such rule. Let $X$ and $Y$ be independent fair bits, and let $Z = X + Y$ modulo $2$. Then $I(X; Y) = 0$. But if $Z$ is known, $Y$ gives $X$, so $I(X; Y \mid Z) = 1$. The condition creates information.

Now let $X = Y = Z$ be one fair bit. Then $I(X; Y) = 1$. If $Z$ is known, nothing is left to learn, so $I(X; Y \mid Z) = 0$. Here the condition destroys information.
:::

@fig:mutu-xor compares the two cases. Many books draw entropies as three overlapping discs. The region that belongs to all three discs would have the size $I(X; Y) - I(X; Y \mid Z)$. For the first triple this is $-1$. So no picture with three sets of points is right for all triples.

::: figure fig:mutu-xor {fig=p5-mutu-xor width=1.0 panels=2}
The information between $X$ and $Y$ without and with the condition $Z$, for two triples of fair bits. Left: $Z = X + Y$ modulo $2$. The information rises from $0$ to $1$. Right: $X = Y = Z$. The information falls from $1$ to $0$.
:::

When does a condition only raise the information? If $X$ and $Z$ are independent, then @eq:mutu-two-expansions gives
$$ I(X; Y) \le I(X; Y, Z) = I(X; Z) + I(X; Y \mid Z) = I(X; Y \mid Z) . $$ {#eq:mutu-independent-condition}

::: check chk:mutu-information
1. Let $X$ be uniform on $\{1, 2, 3, 4\}$, and let $Y$ be $1$ if $X$ is even and $0$ if not. Find $I(X; Y)$.
2. A hash function maps each password to a word of $20$ bits. Let $X$ be a random password with $H(X) = 30$, and let $Y$ be its hash value. How large can $I(X; Y)$ be?
3. Let $X_1, X_2, X_3$ be independent fair bits and $Y = X_1 + X_2 + X_3$ modulo $2$. Find the three terms of @eq:mutu-chain-rule.
:::
