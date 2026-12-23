---
title: Four rules of entropy
---

## Entropy

How much do we not know about a random set before we see it? Shannon gave a number for this in 1948. It turns questions about the size of a family into questions about single points, one after the other. In this section and the next one all random variables have finitely many values, and all logarithms of probabilities have the base 2.

::: definition def:sunf-entropy (Entropy and conditional entropy)
Let $X$ and $Y$ be random variables on the same probability space. The *Shannon entropy* of $X$ is
$$ H(X) = \sum_x \mathbb{P}(X = x) \, \log_2 \frac{1}{\mathbb{P}(X = x)} , $$
where $x$ runs over the values with $\mathbb{P}(X = x) > 0$. For a value $y$ with $\mathbb{P}(Y = y) > 0$ let $H(X \mid Y = y)$ be the entropy of $X$ in the conditional distribution given $Y = y$. The *conditional entropy* of $X$ given $Y$ is the mean
$$ H(X \mid Y) = \sum_y \mathbb{P}(Y = y) \, H(X \mid Y = y) . $$
:::

The entropy depends only on the probabilities, not on the names of the values. If $X$ takes only two values, with the probabilities $x$ and $1 - x$, then $H(X) = h(x)$ with the function
$$ h(x) = - x \log_2 x - (1 - x) \log_2 (1 - x) \quad (0 < x < 1) , \qquad h(0) = h(1) = 0 . $$ {#eq:sunf-binary}
It is continuous on $[0, 1]$, symmetric about $\frac 12$, and increasing on $[0, \frac 12]$, since $h'(x) = \log_2 \frac{1-x}{x}$. Its largest value is $h(\frac 12) = 1$. @fig:sunf-entropy shows it.

::: figure fig:sunf-entropy {fig=d7-sunf-entropy width=1}
The function $h$. If a point is missing from a random set with probability $x$, then it is missing from the union of two independent copies of the set with probability $x^2$. (a) For $x = 0.8$ the value grows from $h(0.8) = 0.722$ to $h(0.64) = 0.943$. (b) For $x = 0.4$ it falls from $h(0.4) = 0.971$ to $h(0.16) = 0.634$.
:::

For several variables $H(X, Y)$ is the entropy of the pair $(X, Y)$, and $H(X \mid Y, Z)$ means that the condition is the pair $(Y, Z)$.

::: proposition prop:sunf-entropy-rules (Four rules)
Let $X$, $Y$, $X_1, \dots, X_n$ be random variables with finitely many values.

1. If $X$ takes $m$ values with positive probability, then $0 \le H(X) \le \log_2 m$. We have $H(X) = 0$ only for $m = 1$, and $H(X) = \log_2 m$ only if all $m$ values have the same probability.
2. $H(X, Y) = H(Y) + H(X \mid Y)$, and so
$$ H(X_1, \dots, X_n) = \sum_{i=1}^n H(X_i \mid X_1, \dots, X_{i-1}) . $$ {#eq:sunf-chain}
3. $H(X \mid Y) \le H(X)$, with equality if $X$ and $Y$ are independent.
4. $H(X \mid Y) \le H(X \mid g(Y))$ for each function $g$ on the values of $Y$.
:::

The term for $i = 1$ in @eq:sunf-chain has no condition and means $H(X_1)$. Rule 2 is the *chain rule*. Rules 3 and 4 say that on average more information does not increase the entropy.

::: proof
We use $\log_2 t \le \frac{t - 1}{\ln 2}$ for $t > 0$, with equality only for $t = 1$. Here $\ln$ is the natural logarithm. We write $p(x) = \mathbb{P}(X = x)$, $p(y) = \mathbb{P}(Y = y)$ and $p(x, y) = \mathbb{P}(X = x, Y = y)$. All sums run over values with positive probability.

*Rule 1.* All terms of $H(X)$ are at least 0, and a term is 0 only for $p(x) = 1$. For the upper bound,
$$ H(X) - \log_2 m = \sum_x p(x) \log_2 \frac{1}{m \, p(x)} \le \frac{1}{\ln 2} \sum_x \Big( \frac 1m - p(x) \Big) = 0 , $$
with equality only if $m \, p(x) = 1$ for all $x$.

*Rule 2.* We have $p(x, y) = p(y) \, \mathbb{P}(X = x \mid Y = y)$. Take $\log_2$ of the inverse of both sides, multiply by $p(x, y)$, and add over all pairs. The first part gives $\sum_y p(y) \log_2 \frac{1}{p(y)} = H(Y)$, and the second one gives $H(X \mid Y)$. The formula for $n$ variables follows by induction, with $X = X_n$ and $Y = (X_1, \dots, X_{n-1})$.

*Rule 3.* By rule 2, $H(X \mid Y) = \sum p(x, y) \log_2 \frac{p(y)}{p(x, y)}$, and $H(X) = \sum p(x, y) \log_2 \frac{1}{p(x)}$. So
$$ H(X \mid Y) - H(X) = \sum_{x, y} p(x, y) \log_2 \frac{p(x) \, p(y)}{p(x, y)} \le \frac{1}{\ln 2} \sum_{x, y} \big( p(x) \, p(y) - p(x, y) \big) \le 0 . $$
The last sum runs over the pairs with $p(x, y) > 0$. The products $p(x) p(y)$ add up to at most 1 over these pairs, and the numbers $p(x, y)$ add up to 1. For independent $X$ and $Y$ all logarithms are 0.

*Rule 4.* Let $z$ be a value of $g(Y)$ with positive probability, and apply rule 3 in the conditional distribution given $g(Y) = z$. For $g(y) = z$ the condition $Y = y$ contains the condition $g(Y) = z$. So
$$ \sum_{y : \, g(y) = z} \mathbb{P}(Y = y \mid g(Y) = z) \, H(X \mid Y = y) \le H(X \mid g(Y) = z) . $$
Multiply by $\mathbb{P}(g(Y) = z)$ and add over all $z$.
:::

::: example ex:sunf-entropy (Three sets)
Let $A$ be a random member of the family $\emptyset$, $\{1\}$, $\{1, 2\}$, each with probability $\frac 13$. Then $H(A) = \log_2 3 = 1.585$. Now we ask first for the point 1 and then for the point 2. Let $A_i = 1$ if $i \in A$, and $A_i = 0$ otherwise. We have $\mathbb{P}(A_1 = 1) = \frac 23$, so $H(A_1) = h(\frac 23) = 0.918$. If $A_1 = 0$, then $A_2 = 0$ and nothing is open. If $A_1 = 1$, then $A_2$ is 0 or 1 with the same probability, and the entropy is 1. So $H(A_2 \mid A_1) = \frac 13 \cdot 0 + \frac 23 \cdot 1 = 0.667$. The sum is $1.585$, as the chain rule says.
:::

::: pitfall pit:sunf-entropy-value (One value of the condition can increase the entropy)
Rule 3 is about the mean over all values of $Y$. For a single value it can be false. Throw a fair coin $Y$. If it shows heads, let $X$ be the result of a second fair coin, 0 or 1. If it shows tails, let $X = 0$. Then $\mathbb{P}(X = 1) = \frac 14$ and $H(X) = h(\frac 14) = 0.811$. But $H(X \mid Y = \text{heads}) = 1$ is larger. The mean is $H(X \mid Y) = \frac 12$.
:::

## Families and entropy

A uniform random member of a family $\mathcal{F}$ has the entropy $\log_2 \lvert \mathcal{F} \rvert$. This is how entropy counts.

::: proposition prop:sunf-entropy-count (Frequencies bound the size)
Let $\mathcal{F}$ be a nonempty family of subsets of $[n]$, and let $p_i$ be the share of its members that contain $i$. Then $\log_2 \lvert \mathcal{F} \rvert \le h(p_1) + \dots + h(p_n)$.
:::

::: proof
Let $A$ be a uniform random member of $\mathcal{F}$, and $A_i$ as in @ex:sunf-entropy. The set $A$ and the list $(A_1, \dots, A_n)$ determine each other. By rules 1, 2 and 3,
$$ \log_2 \lvert \mathcal{F} \rvert = H(A_1, \dots, A_n) = \sum_{i=1}^n H(A_i \mid A_1, \dots, A_{i-1}) \le \sum_{i=1}^n H(A_i) = \sum_{i=1}^n h(p_i) . $$
:::

::: example ex:sunf-binomial-sum (A sum of binomial coefficients)
Let $0 \le \alpha \le \frac 12$, and let $\mathcal{F}$ be the family of all subsets of $[n]$ with at most $\alpha n$ points. By symmetry all $p_i$ are equal. Their sum is the mean size of a member, which is at most $\alpha n$. So $p_i \le \alpha$, and $h(p_i) \le h(\alpha)$. We get
$$ \sum_{0 \le a \le \alpha n} \binom na \le 2^{h(\alpha) n} . $$
For $\alpha = \frac 13$ we have $h(\frac 13) = \log_2 3 - \frac 23 = 0.918\ldots$ This is the bound of Step 2 in the proof of @prop:sunf-cube.
:::

::: check chk:sunf-entropy
1. A fair die shows $X$. Let $Y$ be 0 if $X$ is even and 1 if $X$ is odd. Find $H(X)$, $H(Y)$ and $H(X \mid Y)$.
2. When is $H(X \mid Y) = 0$?
3. Let $\mathcal{F}$ be a family of subsets of $[n]$ with $n \ge 1$ and $\lvert \mathcal{F} \rvert \ge 2^{n/2}$. Show that some point lies in at least 11 percent of the members. (We have $h(0.11) < 0.5$.)
:::
