---
title: The Lempel-Ziv code reaches the entropy rate
---

The code of @sec:lziv-parsing knows nothing about the source. Now we prove that it is as good as each model with a finite memory, on each single text, up to a loss that tends to 0 for each letter. For ergodic sources this gives the entropy rate.

## Phrases with the same start

Let $k \ge 0$, and for each block $s$ of $k$ letters let $Q(\cdot \mid s)$ be a law on $\mathcal{X}$. Such a family is a model of order $k$. For a text $x^n$ with $n > k$ its cost is
$$ C_Q(x^n) = \sum_{i=k+1}^n \log \frac1{Q(x_i \mid x_{i-k} \ldots x_{i-1})} , $$ {#eq:lziv-model-cost}
with the value $\infty$ if some factor is 0. The first $k$ letters are free.

How can we compare a model with a list of phrases? Take two different phrases of the same length that start after the same block $s$. Under the model they are two different continuations of $s$. The probabilities of all continuations of $s$ with $\ell$ letters have the sum 1. So if many phrases have the same length and the same block before them, the model cannot give all of them a large probability.

The state of a phrase is the block of the $k$ letters before its first letter. We count only the phrases that have such a block and that are new. So we leave out the phrases that start at one of the first $k$ places, and the last phrase if it is old. For $\ell \ge 1$ and a block $s$ let $c_{\ell, s}$ be the number of the counted phrases with $\ell$ letters and the state $s$. In @fig:lziv-states the pair $\ell = 2$, $s = 0$ has three phrases.

::: figure fig:lziv-states {fig=p5-lziv-states width=1.0}
The phrases of 1011010100010 with their states for $k = 1$. The first phrase has no state. The other six phrases fall into four groups. The three phrases 11, 00 and 10 have two letters each, and each of them starts after a 0. A model gives them together at most the probability 1.
:::

::: lemma lem:lziv-ziv-inequality (Ziv's inequality) {lean="none: not in Mathlib"}
For each text $x^n$ and each model $Q$ of order $k < n$
$$ C_Q(x^n) \ge \sum_{\ell, s} c_{\ell, s} \log c_{\ell, s} , $$ {#eq:lziv-ziv}
where the sum runs over the pairs with $c_{\ell, s} \ge 1$.
:::

::: proof
If a factor is 0, the left side is $\infty$. Otherwise all terms of @eq:lziv-model-cost are at least 0, so we may keep only the terms of the letters in counted phrases. For a phrase $y = y_1 \ldots y_\ell$ with the state $s$ let $Q(y \mid s)$ be the product of the factors of its letters. The letters before $y_j$ are $s y_1 \ldots y_{j-1}$, so this product depends on $s$ and $y$ only. Its sum over all words $y$ of length $\ell$ is 1: sum over the last letter first.

The counted phrases are different words. So for fixed $\ell$ and $s$ the sum of $Q(y \mid s)$ over the group is at most 1. The logarithm is concave. Jensen's inequality (@thm:jensen) for the mean over the group gives
$$ \frac1{c_{\ell, s}} \sum_y \log Q(y \mid s) \le \log \Big( \frac1{c_{\ell, s}} \sum_y Q(y \mid s) \Big) \le \log \frac1{c_{\ell, s}} . $$
Multiply by $-c_{\ell, s}$ and add over all groups.
:::

In @fig:lziv-states the right side of @eq:lziv-ziv is $3 \log 3 = 4.75$. So each model of order 1, even one that somebody has made for this text, needs at least 4.75 bits for it. For short texts this is a weak statement. For long texts nearly all of $c \log c$ is still there after the split into groups.

::: proposition prop:lziv-individual (One text, all models) {lean="none: not in Mathlib"}
Let $m \ge 2$, $k \ge 0$ and $n > \max(k, m^4)$. With the number $\delta_n$ of @lem:lziv-phrase-count let $t_n = \frac{1 + \delta_n}{\log_m n}$, and let $t_n \le 1$. For each text $x^n$ with $c$ phrases and each model $Q$ of order $k$
$$ c \log c \le C_Q(x^n) + n \, \eta_k(n) , $$ {#eq:lziv-individual}
where
$$ \eta_k(n) = t_n \Big( \log \frac1{t_n} + \log e + k \log m \Big) + \frac{(k + 1)(\log n + \log e)}n . $$
For fixed $k$ we have $\eta_k(n) \to 0$ as $n \to \infty$.
:::

::: proof
Let $c'$ be the number of counted phrases. At most $k$ phrases start at the first $k$ places, and at most one is old. So $c - c' \le k + 1$. The function $t \log t$ has the derivative $\log t + \log e$, so
$$ c \log c - c' \log c' \le (k + 1)(\log n + \log e) . $$ {#eq:lziv-few-lost}
For $c' = 0$ we have $c \le k + 1$, and this holds with $0 \log 0 = 0$. Then the claim is proved. Now let $c' \ge 1$.

Choose a counted phrase at random, each with the chance $\frac1{c'}$. Let $\Lambda$ be its length and $S$ its state. The pair $(\Lambda, S)$ has the law $\frac{c_{\ell, s}}{c'}$, so
$$ \sum_{\ell, s} c_{\ell, s} \log c_{\ell, s} = c' \log c' - c' H(\Lambda, S) . $$
There are at most $m^k$ states. So $H(\Lambda, S) = H(\Lambda) + H(S \mid \Lambda) \le H(\Lambda) + k \log m$, by @thm:entr-chain-rule and @thm:entr-bounds.

The counted phrases have together at most $n$ letters, so $\mu = \mathbb{E} \Lambda \le \frac n{c'}$. For $\mu > 1$ compare $\Lambda$ with the geometric law $q(\ell) = \frac1\mu (1 - \frac1\mu)^{\ell - 1}$. By @lem:entr-gibbs
$$ H(\Lambda) \le \log \mu + (\mu - 1) \log \Big( 1 + \frac1{\mu - 1} \Big) \le \log \mu + \log e . $$
For $\mu = 1$ we have $H(\Lambda) = 0$. So with @lem:lziv-ziv-inequality
$$ c' \log c' \le C_Q(x^n) + n \cdot \frac{c'}n \Big( \log \frac n{c'} + \log e + k \log m \Big) . $$
The function $t \, (\log \frac1t + \log e + k \log m)$ has the derivative $\log \frac1t + k \log m \ge 0$ for $0 < t \le 1$, so it does not fall there. By @lem:lziv-phrase-count $\frac{c'}n \le t_n \le 1$, and we may put $t_n$ in the place of $\frac{c'}n$. Add @eq:lziv-few-lost. Since $t_n \to 0$, also $t_n \log \frac1{t_n} \to 0$.
:::

This is a statement about each text, without any chance. Choose the best model of order $k$ after you have seen the text. The Lempel-Ziv code still needs at most $n \eta_k(n)$ bits more, plus the smaller terms of @eq:lziv-length. In this sense it learns every finite memory.

## The limit

::: theorem thm:lziv-optimal (Optimality of the Lempel-Ziv code) {lean="none: not in Mathlib"}
Let $X_1, X_2, \ldots$ be an ergodic source with a finite alphabet of $m \ge 2$ letters and the entropy rate $\overline H$. Then:

1. with probability one, $\limsup_{n \to \infty} \frac1n L(X^n) \le \overline H$;
2. $\frac1n \, \mathbb{E} \, L(X^n) \to \overline H$, so the Lempel-Ziv code is universal for the ergodic sources over the alphabet;
3. $\frac1n L(X^n) \to \overline H$ in probability.
:::

The proof has four steps.

- We compare the code with the best model of order $k$ by @prop:lziv-individual.
- The frequencies of blocks in an ergodic text show that this model costs $H(X_{k+1} \mid X^k)$ bits for each letter.
- We let $k$ grow, and the cost of the model falls to $\overline H$.
- No code has a mean below $\overline H$. An upper bound for nearly all texts and a lower bound for the mean give the limit.

::: proof
*The best model.* Fix $k \ge 0$. For each block $s$ with $\mathbb{P}(X^k = s) > 0$ let $Q(a \mid s) = \mathbb{P}(X_{k+1} = a \mid X^k = s)$. For other blocks take any law. For a word $w = sa$ of $k + 1$ letters let $N_w$ be the number of places $i \le n - k$ where $w$ starts in the text. Then
$$ \frac1n C_Q(X^n) = \sum_w \frac{N_w}n \log \frac1{Q(a \mid s)} , $$
where the sum is over the words $w$ with $N_w > 0$. A word with the probability 0 never occurs, with probability one, since there are countably many places. For the other words $Q(a \mid s) > 0$, and $\frac{N_w}n \to \mathbb{P}(X^{k+1} = w)$ with probability one by @eq:aepr-ergodic. So, with probability one,
$$ \frac1n C_Q(X^n) \to \sum_{s, a} \mathbb{P}(X^{k+1} = sa) \log \frac1{Q(a \mid s)} = H(X_{k+1} \mid X^k) . $$

*Part 1.* By @eq:lziv-length, @prop:lziv-individual and @lem:lziv-phrase-count, for all large $n$,
$$ \frac1n L(x^n) \le \frac{c \log c}n + \frac cn (1 + \lceil \log m \rceil) \le \frac1n C_Q(x^n) + \eta_k(n) + t_n (1 + \lceil \log m \rceil) . $$ {#eq:lziv-final}
The last two terms tend to 0. So with probability one the upper limit is at most $H(X_{k+1} \mid X^k)$. There are countably many $k$, so with probability one this holds for all $k$ at once. By @thm:aepr-rate-exists these numbers fall to $\overline H$.

*Part 2.* Let $Y_n = \frac1n L(X^n)$. For fixed $n$ the code is prefix-free. So $\mathbb{E} \, Y_n \ge \frac1n H(X^n) \ge \overline H$ by @thm:srcd-entropy-bound and @thm:aepr-rate-exists. By @eq:lziv-worst and @eq:lziv-length there is a number $B$, the same for all $n$ and all texts, with $0 \le Y_n \le B$. For $n \le m^4$ we use $\frac{c \log c}n \le \log n \le 4 \log m$ here. Let $\varepsilon > 0$, and let $D_n$ be the event that $Y_j > \overline H + \varepsilon$ for some $j \ge n$. These events decrease, and by part 1 their intersection has the probability 0. So $\mathbb{P}(D_n) \to 0$ by @thm:continuity-of-probability. Write $z^+ = \max(z, 0)$. Then
$$ \mathbb{E} (Y_n - \overline H)^+ \le \varepsilon + B \, \mathbb{P}(D_n) , $$
and the right side is below $2 \varepsilon$ for large $n$. So $\mathbb{E}(Y_n - \overline H)^+ \to 0$. Together with $\mathbb{E} \, Y_n \ge \overline H$ this is part 2.

*Part 3.* For each number $z$ we have $\lvert z \rvert = 2 z^+ - z$. With $z = Y_n - \overline H$ and $\mathbb{E} z \ge 0$ we get $\mathbb{E} \lvert Y_n - \overline H \rvert \le 2 \, \mathbb{E} (Y_n - \overline H)^+ \to 0$. Markov's inequality (@thm:markov-inequality) gives the convergence in probability.
:::

::: corollary cor:lziv-chains (Coins and chains) {lean="none: not in Mathlib"}
Let the source have independent letters with one law, or let it be a stationary irreducible Markov chain, with $m \ge 2$ letters. Then $\frac1n L(X^n) \to \overline H$ with probability one.
:::

::: proof
Both sources are ergodic (@prop:aepr-chains-ergodic), so part 1 of the theorem gives the upper bound. By part 2 of @thm:srcd-competitive, with probability one $L(X^n) > \log \frac1{p(X^n)} - 2 \log n$ for all but finitely many $n$. By @thm:aepr-iid or @thm:aepr-markov-aep the right side divided by $n$ tends to $\overline H$.
:::

The same argument with @thm:aepr-smb gives the limit with probability one for each ergodic source. We have stated that theorem without a proof, so we only state this too. We can also turn the argument around. Part 1 and @thm:srcd-competitive prove that $\limsup \frac1n \log \frac1{p(X^n)} \le \overline H$ with probability one for each ergodic source. This is one half of @thm:aepr-smb, and we got it from a program that cuts texts.

## How fast

The proof gives numbers, and they are not good. For $k = 1$, $m = 2$ and $n = 10^6$ the terms after $\frac1n C_Q$ in @eq:lziv-final are 0.74 bits for each letter. The loss is of the size $\frac{\log \log n}{\log n}$ here, and this goes to 0 slowly.

The code is better than this bound, but it is slow too. @fig:lziv-rate shows one text of a coin with the chance 0.1 and one text of the chain of @ex:aepr-chain, which has the rate 0.569. For the chain and $n = 10^6$ the Lempel-Ziv code needs 0.676 bits for each letter. The estimator with the right order $k = 1$ needs 0.569, and so does the one with $k = 3$. The estimator without contexts stays at 0.722, since it cannot see the memory.

::: figure fig:lziv-rate {fig=p5-lziv-rate panels=2 width=1.0}
Bits for each letter on one text of each length. Points: the Lempel-Ziv code. Circles: the estimator without contexts. Squares: the estimator with $k = 1$. The dashed lines are the entropy rates. Left: a coin with the chance 0.1. Right: the chain of Section 4.7. There the estimator without contexts stays far above the line. The Lempel-Ziv code is worse than it for short texts and better from $10^5$ letters on.
:::

::: remark rem:lziv-choice (Which code to take)
If you know a small class that contains your source, use an estimator with contexts and the arithmetic coder. Its loss is about $\frac{\log n}{2n}$ for each unknown number, far less than the loss of phrases. If you know nothing, the Lempel-Ziv code is safe: it is right in the limit for all ergodic sources, and it takes a few steps for each letter.
:::

For a source that is stationary but not ergodic, the limit need not be the number $\overline H$. The source that chooses one of two coins at the start and then keeps it is an example (@ex:aepr-mixture). On each text the code reaches the entropy of the coin that was chosen. The mean over both coins is $\overline H$, so the code is universal for this source as well.

::: check chk:lziv-optimal
1. Compute the right side of @eq:lziv-ziv for the text 1011010100010 and $k = 0$.
2. Where does the proof of @thm:lziv-optimal use that the source is ergodic?
3. The code for a text of $n$ zeros needs about $\sqrt{2n} \log \sqrt{2n}$ bits. Which model of order 0 has the cost 0 on this text, and what does @prop:lziv-individual say about it?
:::
