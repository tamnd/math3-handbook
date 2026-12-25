---
title: The theorem
---

Let $X_1, X_2, \ldots$ be independent letters with the law $p$ on $\mathcal{X}$. The probability of a word is a product, so its logarithm is a sum:
$$ \log \frac1{p(x^n)} = \sum_{i=1}^n \log \frac1{p(x_i)} . $$ {#eq:aepr-sum}
Now put the random word into its own probability. The number $p(X^n)$ is a random variable: we first draw a word, and then we ask how likely this word was. By @eq:aepr-sum its logarithm is a sum of independent variables with one law, and the mean of each is
$$ \mathbb{E} \log \frac1{p(X_1)} = \sum_x p(x) \log \frac1{p(x)} = H(p) . $$ {#eq:aepr-mean}
So the law of large numbers says at once that $\frac1n \log \frac1{p(X^n)}$ is close to $H(p)$.

Take a law with four letters $a, b, c, d$ and the chances $\frac12, \frac14, \frac18, \frac18$. The logarithms $\log \frac1{p(x)}$ are $1, 2, 3, 3$, and $H(p) = 1.75$. The word $abacadab$ has the logarithm $1 + 2 + 1 + 3 + 1 + 3 + 1 + 2 = 14$, so its probability is $2^{-14}$, and $\frac{14}8 = 1.75$ is exactly the entropy. The word $aaaaaaaa$ has the mean $1$, and $dddddddd$ has the mean $3$. The long words that occur have a mean near $1.75$.

How close is it? The variance of one term decides.

::: definition def:aepr-varentropy (Varentropy) {lean="none: not in Mathlib"}
Let $X$ have the law $p$ on $\mathcal{X}$. The **varentropy** of $p$ is the variance of $\log \frac1{p(X)}$,
$$ V(p) = \sum_{x : p(x) > 0} p(x) \Bigl( \log \frac1{p(x)} - H(p) \Bigr)^2 . $$ {#eq:aepr-varentropy}
:::

For the four letters $V = \frac12 \cdot 0.75^2 + \frac14 \cdot 0.25^2 + \frac14 \cdot 1.25^2 = 0.6875$. For a coin with the chance $a$, where $0 < a < 1$, the variable takes the two values $\log \frac1a$ and $\log \frac1{1 - a}$, so
$$ V = a(1 - a) \Bigl( \log \frac{1 - a}a \Bigr)^2 . $$ {#eq:aepr-coin-varentropy}
For $a = 0.1$ this is $0.09 \cdot (\log 9)^2 = 0.9044$. For the fair coin it is $0$.

A letter with $p(x) = 0$ would give the logarithm $\infty$. Such letters are allowed in $\mathcal{X}$, but they do not occur, and the proof says why they do no harm.

::: theorem thm:aepr-iid (Asymptotic equipartition property) {lean="none: not in Mathlib"}
Let $X_1, X_2, \ldots$ be independent with the law $p$ on the finite set $\mathcal{X}$. With probability one, $p(X^n) > 0$ for all $n$. For all $n \ge 1$ and $\varepsilon > 0$,
$$ \mathbb{P}\Bigl( \Bigl\lvert \frac1n \log \frac1{p(X^n)} - H(p) \Bigr\rvert \ge \varepsilon \Bigr) \le \frac{V(p)}{n \varepsilon^2} . $$ {#eq:aepr-chebyshev}
So $\frac1n \log \frac1{p(X^n)} \to H(p)$ in probability. This also holds with probability one. This is the **asymptotic equipartition property**.
:::

::: proof
The event $p(X_i) = 0$ has the probability $\sum_{x : p(x) = 0} p(x) = 0$. A countable union of events with probability $0$ has the probability $0$. So with probability one all $p(X_i)$ are positive, and then $p(X^n) > 0$ for all $n$.

Let $L_i = \log \frac1{p(X_i)}$ if $p(X_i) > 0$, and $L_i = 0$ otherwise. The variables $L_1, L_2, \ldots$ are independent and have one law. They are bounded: with $m = \min \{ p(x) : p(x) > 0 \}$ we have $0 \le L_i \le \log \frac1m$, because only finitely many letters exist. The mean is $H(p)$ and the variance is $V(p)$.

With probability one, $\frac1n \log \frac1{p(X^n)}$ is the mean of $L_1, \ldots, L_n$, for all $n$. The weak law of large numbers (@thm:weak-law) gives @eq:aepr-chebyshev, and its right side tends to $0$. The variables are bounded, so $\mathbb{E}(L_i - H(p))^4$ is one finite number. Hence @thm:strong-law-fourth-moment gives the convergence with probability one.
:::

For the coin with $a = 0.1$, $n = 1000$ and $\varepsilon = 0.05$ the bound is $\frac{0.9044}{1000 \cdot 0.0025} = 0.362$. The true probability is much smaller. The mean $\frac1n \log \frac1{p(x^n)}$ of a word with $k$ ones is $0.152 + 3.170 \, \frac kn$. This lies within $0.05$ of $0.469$ exactly for $85 \le k \le 115$. So the true probability is $1 - 0.898 = 0.102$. Chebyshev's inequality is crude, but it holds for each law and each $n$, and it tends to $0$. @exr:aepr-hoeffding gives a bound that falls exponentially.

@fig:aepr-paths shows the strong form of the theorem. Each line follows one sequence of tosses, and the lines run together at the height $0.469$.

::: figure fig:aepr-paths {fig=p5-aepr-paths width=1.0}
Twenty random sequences from the coin with the chance $0.1$. Each line shows $\frac1n \log \frac1{p(X^n)}$ for $n$ from $10$ to $2000$. The dashed line is the entropy $h(0.1) = 0.469$. At $n = 2000$ all values lie between $0.432$ and $0.508$.
:::

## What "equal" means here

The word "equipartition" says that the probability is divided equally. This is true only for exponents.

::: pitfall pit:aepr-equal (Nearly equal exponents are not nearly equal probabilities)
Take two words of the band with $85$ and with $115$ ones. Their probabilities are $2^{-421.4}$ and $2^{-516.5}$. The first is $9^{30} = 2^{95}$ times larger. What is nearly equal is the exponent for each letter, $0.421$ and $0.517$. By @eq:aepr-chebyshev the exponent $\log \frac1{p(X^n)}$ usually differs from $nH(p)$ by at most a multiple of $\sqrt n$, but a factor $2^{c \sqrt n}$ grows without bound. It is only small against $2^{nH}$.
:::

The theorem is also not a statement about the mean of $p(X^n)$. For the coin this mean is $(0.1^2 + 0.9^2)^n = 0.82^n = 2^{-0.286 n}$, and it is far larger than $2^{-0.469 n}$. A few words with a high probability, which hardly ever occur, decide the mean of the probability. The mean of the logarithm does not have this problem.

One more reading is useful. By @thm:aepr-iid each source has its own exponent, and a wrong law has another one. If the letters have the law $p$ and we compute the probability with a law $q$, then $\frac1n \log \frac1{q(X^n)}$ tends to $\sum_x p(x) \log \frac1{q(x)} = H(p) + D(p \,\Vert\, q)$. This is @eq:mutu-cross, and the proof is the same if $q(x) > 0$ for all letters with $p(x) > 0$. So a long word shows by its own exponent which law fits it better.

::: check chk:aepr-theorem
1. Let $p = (\frac12, \frac14, \frac18, \frac18)$. For which $n$ does @eq:aepr-chebyshev show that $\frac1n \log \frac1{p(X^n)}$ is within $0.1$ of $1.75$ with a probability of at least $0.99$?
2. What does the theorem say if $\mathcal{X}$ has one letter? What does it say for the uniform law on $6$ letters?
3. A source has the law $p = (0.1, 0.9)$, and we use the law $q = (0.5, 0.5)$. What is the limit of $\frac1n \log \frac1{q(X^n)}$? Check that it is $H(p) + D(p \,\Vert\, q)$.
:::
