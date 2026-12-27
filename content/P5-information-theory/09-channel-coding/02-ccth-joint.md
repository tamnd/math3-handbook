---
title: Two sequences that belong together
---

The decoder sees a word $y^n$ and has a list of possible input words. For each of them it asks: could this $y^n$ be the noisy copy of this $x^n$? This section makes the question precise. It needs a joint law and the method of @sec:aepr-typical.

Let $(X, Y)$ be a pair with values in $\mathcal{X} \times \mathcal{Y}$ and the joint law $p(x, y)$. We write $p(x)$ for the law of $X$ and $q(y)$ for the law of $Y$. Let $(X_1, Y_1), \ldots, (X_n, Y_n)$ be independent pairs with this law, and
$$ p(x^n, y^n) = \prod_{i=1}^n p(x_i, y_i) , \qquad p(x^n) = \prod_{i=1}^n p(x_i) , \qquad q(y^n) = \prod_{i=1}^n q(y_i) . $$

::: definition def:ccth-jointly-typical (Jointly typical) {lean="none: not in Mathlib"}
Let $\varepsilon > 0$ and $n \ge 1$. The words $x^n$ and $y^n$ are **jointly typical sequences** if $p(x^n, y^n) > 0$ and the three numbers
$$ \Big| \frac1n \log \frac1{p(x^n)} - H(X) \Big| , \quad \Big| \frac1n \log \frac1{q(y^n)} - H(Y) \Big| , \quad \Big| \frac1n \log \frac1{p(x^n, y^n)} - H(X, Y) \Big| $$ {#eq:ccth-jointly-typical}
are at most $\varepsilon$. The set of all these pairs is $A_\varepsilon^n$.
:::

If $p(x^n, y^n) > 0$, then $p(x^n) > 0$ and $q(y^n) > 0$, so the logarithms are finite. A pair of letters with $p(x, y) = 0$ never occurs in a jointly typical pair of words. The first two conditions say that each word is typical for itself, in the sense of @def:aepr-typical. The third one says that they fit together.

::: example ex:ccth-joint-bsc (A noisy copy)
Let $X$ be a fair bit and $Y$ its copy with the noise 0.1. Every word $x^n$ has the probability $2^{-n}$, and so has every word $y^n$. So the first two conditions hold always. If $x^n$ and $y^n$ differ at $t$ places, then
$$ p(x^n, y^n) = 2^{-n} \, 0.1^t \, 0.9^{n-t} , \qquad \frac1n \log \frac1{p(x^n, y^n)} - H(X, Y) = \Big( \frac tn - 0.1 \Big) \log 9 . $$
The pair is jointly typical if $\frac tn$ is close to 0.1. For $n = 1000$ and $\varepsilon = 0.1$ this means $69 \le t \le 131$. A noisy copy satisfies it with the chance 0.9991.

Now take two words that have nothing to do with each other, two times 1000 tosses of a fair coin. They differ at about 500 places. The chance that they differ at 69 to 131 places is $2^{-444}$.
:::

So the test finds true pairs almost always, and it is nearly never fooled by a stranger. The next theorem says this in general. For the first part let $V_X$, $V_Y$ and $V_{XY}$ be the varentropies (@def:aepr-varentropy) of the laws of $X$, $Y$ and $(X, Y)$. The proof uses the information $I(X; Y) = H(X) + H(Y) - H(X, Y)$.

::: theorem thm:ccth-joint-aep (Joint equipartition) {lean="none: not in Mathlib"}
Let $\varepsilon > 0$ and $n \ge 1$, and let $(X^n, Y^n)$ be $n$ independent pairs with the law $p(x, y)$.

1. The pair $(X^n, Y^n)$ is jointly typical with a probability of at least $1 - \frac{V_X + V_Y + V_{XY}}{n \varepsilon^2}$.
2. The set $A_\varepsilon^n$ has at most $2^{n (H(X, Y) + \varepsilon)}$ pairs.
3. Let $\tilde X^n$ and $\tilde Y^n$ be independent words with the laws $p(x^n)$ and $q(y^n)$. Then
$$ \mathbb{P}\big( (X^n, Y^n) \in A_\varepsilon^n \big) \, 2^{-n (I(X; Y) + 3 \varepsilon)} \le \mathbb{P}\big( (\tilde X^n, \tilde Y^n) \in A_\varepsilon^n \big) \le 2^{-n (I(X; Y) - 3 \varepsilon)} . $$ {#eq:ccth-stranger}
:::

::: proof
*Part 1.* With probability one $p(X^n, Y^n) > 0$. By @eq:aepr-chebyshev the first condition of @eq:ccth-jointly-typical fails with a chance of at most $\frac{V_X}{n \varepsilon^2}$. The pairs $(X_i, Y_i)$ are independent letters from the alphabet $\mathcal{X} \times \mathcal{Y}$, so the same bound holds for the third condition with $V_{XY}$. The second has the bound with $V_Y$. The union bound (@thm:union-bound) adds the three chances.

*Part 2.* Each pair in $A_\varepsilon^n$ has a probability of at least $2^{-n (H(X, Y) + \varepsilon)}$, and all these probabilities have a sum of at most 1.

*Part 3.* For a pair in $A_\varepsilon^n$ look at the number
$$ \frac1n \log \frac{p(x^n) \, q(y^n)}{p(x^n, y^n)} = \frac1n \log \frac1{p(x^n, y^n)} - \frac1n \log \frac1{p(x^n)} - \frac1n \log \frac1{q(y^n)} . $$
It differs from $H(X, Y) - H(X) - H(Y) = - I(X; Y)$ by at most $3 \varepsilon$. So for each pair in $A_\varepsilon^n$
$$ 2^{-n (I(X; Y) + 3 \varepsilon)} \, p(x^n, y^n) \le p(x^n) \, q(y^n) \le 2^{-n (I(X; Y) - 3 \varepsilon)} \, p(x^n, y^n) . $$ {#eq:ccth-pointwise}
Add these inequalities over all pairs in $A_\varepsilon^n$. The middle gives the chance for the independent words, and the sum of $p(x^n, y^n)$ is the chance for the true pair, which is at most 1.
:::

All three parts hold for each $n$. Only the first one needs a large $n$ to be of use. In @ex:ccth-joint-bsc it gives $V_X = V_Y = 0$ and $V_{XY} = 0.1 \cdot 0.9 \cdot \log^2 9 = 0.904$. So for $n = 1000$ and $\varepsilon = 0.1$ the chance of a miss is at most 0.0904, while the exact chance is 0.0009. The bound in part 3 is $2^{-231}$, since $I(X; Y) = 0.531$. The true exponent 444 is larger, because $3 \varepsilon$ is generous here.

## A picture of the pairs

Imagine a table. Its rows are the typical words $x^n$, about $2^{n H(X)}$ of them, and its columns are the typical words $y^n$, about $2^{n H(Y)}$. Put a dot where the two words are jointly typical. There are about $2^{n H(X, Y)}$ dots. So a share of about
$$ \frac{2^{n H(X, Y)}}{2^{n H(X)} \cdot 2^{n H(Y)}} = 2^{-n I(X; Y)} $$
of the places has a dot, as part 3 says. A column has on average $2^{n H(X \mid Y)}$ dots: the inputs that could have led to this output. @fig:ccth-joint shows a small table of this kind.

::: figure fig:ccth-joint {fig=p5-ccth-joint width=0.8}
Rows are input words of 6 letters with exactly two ones, and columns are output words of this kind. A dot marks two words that differ at two places. Each row has 8 dots among 15 columns.
:::

A code picks some rows. The decoder gets a column and looks for a picked row with a dot in it. If only the $2^{nR}$ picked rows count and a share $2^{-n I(X; Y)}$ of all places has a dot, then a column has a wrong dot with a chance of about $2^{-n (I(X; Y) - R)}$. This is small for $R < I(X; Y)$. The next section turns this sentence into a proof.

::: remark rem:ccth-many (Three and more sequences)
For a triple $(X, Y, Z)$ ask for the condition $|\frac1n \log \frac1{p(\cdot)} - H(\cdot)| \le \varepsilon$ for each of the seven groups $X$, $Y$, $Z$, $(X, Y)$, $(X, Z)$, $(Y, Z)$ and $(X, Y, Z)$. Part 1 then has seven variances, and part 2 holds as before. Chapter 12 uses this for several senders.
:::

::: check chk:ccth-joint
1. Let $X$ be a fair bit and $Y = X$. Which pairs of words are jointly typical? What does part 3 say, and what is the exact chance for two independent words?
2. Let $X$ and $Y$ be independent. What do the two bounds of part 3 say about the independent words?
3. Find a joint law with two typical words $x^n$ and $y^n$ that are not jointly typical for $\varepsilon = 0.01$ and $n = 10$.
4. Where does the proof of part 3 use that a pair with $p(x^n, y^n) = 0$ is not in the set?
:::
