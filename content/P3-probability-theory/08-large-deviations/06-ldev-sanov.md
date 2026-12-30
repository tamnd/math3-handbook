---
title: Relative entropy and Sanov's theorem
---

Cramér's theorem is about the mean of a sample. For a variable with finitely many values we can ask more: how likely is a whole profile of frequencies? The answer is exponential again, and the exponent is the relative entropy. The proof counts sequences, with no tilting at all.

## The frequencies of a die

Roll a fair die $n$ times, and record the fraction of each face. Panel (a) of @fig:ldev-sanov draws these six fractions for $20$ runs of each length $n = 30$, $300$ and $3000$. By the law of large numbers they approach $\frac16$, and the spread shrinks like $1/\sqrt{n}$. A profile far from the uniform one, such as a third of sixes, becomes exponentially rare.

::: figure fig:ldev-sanov {fig=p3-ldev-sanov width=1.0 panels=2}
The empirical law of a fair die. (a) The fractions of the faces $1, \ldots, 6$ in $20$ runs of each length $n = 30$, $300$ and $3000$ (numpy seed $8$), one colour for each length, joined by lines; the dashed line is $\frac16$. (b) The exponent $-\frac1n \log \mathbb{P}(S_n \ge 4n)$ for the sum $S_n$ of $n$ dice (dots), computed exactly, against the limit $0.043253$ (line), which is the relative entropy of the tilted die of @fig:ldev-tilting.
:::

Let $A = \{1, \ldots, k\}$ be a finite alphabet, and let $X_1, X_2, \ldots$ be i.i.d. with the law $\mu$ on $A$, where $\mu_a > 0$ for each $a$. We think of a law on $A$ as a vector in the simplex $\Delta = \{\nu \in \mathbb{R}^k : \nu_a \ge 0, \ \sum_a \nu_a = 1\}$.

::: definition def:ldev-type (Types)
The type of a sequence $x = (x_1, \ldots, x_n) \in A^n$ is the law $L(x)$ on $A$ with the masses $L(x)_a = \#\{i : x_i = a\}/n$. A law $\nu$ on $A$ is a type of length $n$ if each $n\nu_a$ is an integer. Its type class is $T_n(\nu) = \{x \in A^n : L(x) = \nu\}$. The empirical law of the sample is $L_n = L(X_1, \ldots, X_n)$.
:::

::: lean def:ldev-type
:::

## Relative entropy

::: definition def:ldev-relative-entropy (Relative entropy)
Let $\nu$ and $\mu$ be laws on $A$. The **relative entropy** of $\nu$ with respect to $\mu$ is
$$ H(\nu \mid \mu) = \sum_{a \in A} \nu_a \log \frac{\nu_a}{\mu_a} , $$
with $0 \log 0 = 0$, and $H(\nu \mid \mu) = \infty$ if $\nu_a > 0 = \mu_a$ for some $a$. For laws on any space, $H(\nu \mid \mu) = \int \log \frac{d\nu}{d\mu} \, d\nu$ if $\nu$ has a density with respect to $\mu$ (@thm:radn-radon-nikodym), and $\infty$ otherwise.
:::

::: lean def:ldev-relative-entropy
:::

For two coins, $H$ of the coin with the head probability $x$ with respect to the fair coin is $I(x)$ of @eq:ldev-coin-rate. In general $H(\nu \mid \mu) \ne H(\mu \mid \nu)$, and @chk:ldev-sanov asks for an example.

::: proposition prop:ldev-gibbs (Gibbs's inequality)
Let $\nu$ and $\mu$ be laws on $A$.

1. $H(\nu \mid \mu) \ge 0$, with equality only for $\nu = \mu$.
2. Let $f : A \to \mathbb{R}$, let $\theta \in \mathbb{R}$, let $\Lambda(\theta) = \log \sum_a \mu_a e^{\theta f(a)}$, and let $\mu_\theta$ be the tilted law with the masses $\mu_a e^{\theta f(a) - \Lambda(\theta)}$. Then
$$ H(\nu \mid \mu) = \theta \sum_a \nu_a f(a) - \Lambda(\theta) + H(\nu \mid \mu_\theta) . $$ {#eq:ldev-gibbs}
:::

::: proof
1. If $H(\nu \mid \mu) = \infty$ there is nothing to prove. Otherwise let $B = \{a : \nu_a > 0\}$. Since $\log t \le t - 1$, with equality only at $t = 1$,
$$ -H(\nu \mid \mu) = \sum_{a \in B} \nu_a \log \frac{\mu_a}{\nu_a} \le \sum_{a \in B} \nu_a \Big( \frac{\mu_a}{\nu_a} - 1 \Big) = \sum_{a \in B} \mu_a - 1 \le 0 . $$
Equality needs $\mu_a = \nu_a$ for each $a \in B$, and then $\sum_{a \in B} \mu_a = 1$, so $\mu = \nu$.
2. The laws $\mu$ and $\mu_\theta$ give positive mass to the same letters, so both sides are infinite together. Otherwise, for each $a$ with $\nu_a > 0$,
$\log \frac{\nu_a}{\mu_a} = \log \frac{\nu_a}{\mu_\theta(a)} + \theta f(a) - \Lambda(\theta)$. Multiply by $\nu_a$ and add over $a$.
:::

::: lean prop:ldev-gibbs
:::

## The method of types

The probability of a sequence depends only on its type. Counting the sequences of each type gives sharp bounds; this is the **method of types**.

::: proposition prop:ldev-types-count (Counting types)
1. There are $\binom{n + k - 1}{k - 1}$ types of length $n$ on $k$ letters, and this is at most $(n + 1)^k$.
2. Let $\nu$ be a type of length $n$, and let $x \in T_n(\nu)$. Then $\mathbb{P}\big((X_1, \ldots, X_n) = x\big) = e^{-n(h(\nu) + H(\nu \mid \mu))}$, where $h(\nu) = -\sum_a \nu_a \log \nu_a$.
3. For each type $\nu$ of length $n$,
$$ (n + 1)^{-k} \, e^{-n H(\nu \mid \mu)} \le \mathbb{P}(L_n = \nu) \le e^{-n H(\nu \mid \mu)} . $$ {#eq:ldev-types}
:::

::: proof
1. A type is a choice of counts $n_1, \ldots, n_k \ge 0$ with the sum $n$, and the stars and bars count gives $\binom{n + k - 1}{k - 1}$. Each count is in $\{0, \ldots, n\}$, so there are at most $(n + 1)^k$ choices.
2. The sequence has $n\nu_a$ letters $a$, so its probability is $\prod_a \mu_a^{n\nu_a} = \exp\big(n \sum_a \nu_a \log \mu_a\big)$, and $\sum_a \nu_a \log \mu_a = -h(\nu) - H(\nu \mid \mu)$.
3. Write $\mathbb{P}^\nu$ for the probability under which the $X_i$ are i.i.d. with the law $\nu$. Part 2, for $\mu$ and for $\nu$ in place of $\mu$, gives
$$ \mathbb{P}(L_n = \nu) = \# T_n(\nu) \, e^{-n h(\nu)} e^{-n H(\nu \mid \mu)} = \mathbb{P}^\nu(L_n = \nu) \, e^{-n H(\nu \mid \mu)} . $$
The upper bound follows from $\mathbb{P}^\nu(L_n = \nu) \le 1$. For the lower bound we show that $\nu$ is the most likely type under $\mathbb{P}^\nu$. Let $\nu'$ be another type of length $n$, and write $m_a = n\nu_a$ and $l_a = n\nu'_a$. Then
$$ \frac{\mathbb{P}^\nu(L_n = \nu')}{\mathbb{P}^\nu(L_n = \nu)} = \prod_a \frac{m_a!}{l_a!} \, \nu_a^{\,l_a - m_a} . $$
For integers $m, l \ge 0$, $m!/l! \le m^{m - l}$, since it is a product of $m - l$ factors at most $m$ when $m \ge l$, and the inverse of a product of $l - m$ factors larger than $m$ when $m < l$. So the ratio is at most $\prod_a (n\nu_a)^{m_a - l_a} \nu_a^{l_a - m_a} = n^{\sum_a (m_a - l_a)} = 1$. A letter with $\nu_a = 0$ has $m_a = 0$, and then the factor is $0$ if $l_a > 0$ and $1$ if $l_a = 0$. So $\mathbb{P}^\nu(L_n = \nu)$ is the largest of at most $(n + 1)^k$ numbers with the sum $1$, and it is at least $(n + 1)^{-k}$.
:::

::: lean prop:ldev-types-count
:::

For $n = 10$ rolls of a die there are $\binom{15}{5} = 3003$ types, and for $n = 100$ there are $96\,560\,646$. The number grows like a power of $n$, while the probabilities change exponentially. @fig:ldev-types shows the types of length $20$ on three letters.

::: figure fig:ldev-types {fig=p3-ldev-types width=1.0 panels=2}
Types of length $n = 20$ on three letters, with $\mu = (0.5, 0.3, 0.2)$. (a) The $231$ types as points of the triangle $\Delta$, with the curves $H(\nu \mid \mu) = 0.05$, $0.2$ and $0.5$ around $\mu$ (cross). (b) For each type, $\frac1n \log \mathbb{P}(L_n = \nu)$ against $-H(\nu \mid \mu)$. All points lie between the line $y = -H$ and the line $y = -H - 3\log(21)/20$ of @eq:ldev-types.
:::

## Sanov's theorem

::: theorem thm:ldev-sanov (Sanov's theorem on a finite alphabet)
Let $\mu$ be a law on $A$ with $\mu_a > 0$ for each $a$, and let $L_n$ be the empirical law of $n$ i.i.d. letters with the law $\mu$. For each set $\Gamma \subseteq \Delta$, with the interior $\Gamma^\circ$ relative to $\Delta$,
$$ -\inf_{\nu \in \Gamma^\circ} H(\nu \mid \mu) \le \liminf_{n \to \infty} \frac1n \log \mathbb{P}(L_n \in \Gamma) \le \limsup_{n \to \infty} \frac1n \log \mathbb{P}(L_n \in \Gamma) \le -\inf_{\nu \in \Gamma} H(\nu \mid \mu) . $$
In particular, the laws of $L_n$ satisfy the large deviation principle on $\Delta$ with the rate function $H(\cdot \mid \mu)$.
:::

::: lean thm:ldev-sanov
:::

This is **Sanov's theorem**.

::: proof
Upper bound. $L_n$ takes only types of length $n$ as values. By @prop:ldev-types-count,
$$ \mathbb{P}(L_n \in \Gamma) = \sum_{\nu \in \Gamma, \ \nu \text{ a type}} \mathbb{P}(L_n = \nu) \le (n + 1)^k \, e^{-n \inf_\Gamma H(\cdot \mid \mu)} , $$
and $\frac1n \log (n + 1)^k \to 0$.

Lower bound. Let $\nu \in \Gamma^\circ$. Define a type $\nu^{(n)}$ of length $n$ by $\nu^{(n)}_a = \lfloor n\nu_a \rfloor / n$ for $a < k$ and $\nu^{(n)}_k = 1 - \sum_{a < k} \nu^{(n)}_a$. Each mass differs from $\nu_a$ by at most $(k - 1)/n$, so $\nu^{(n)} \to \nu$, and $\nu^{(n)} \in \Gamma$ for large $n$. Since every $\mu_a > 0$, the map $\nu \mapsto H(\nu \mid \mu)$ is continuous on $\Delta$, so $H(\nu^{(n)} \mid \mu) \to H(\nu \mid \mu)$. By @eq:ldev-types,
$$ \frac1n \log \mathbb{P}(L_n \in \Gamma) \ge \frac1n \log \mathbb{P}(L_n = \nu^{(n)}) \ge -\frac{k \log(n + 1)}{n} - H(\nu^{(n)} \mid \mu) \to -H(\nu \mid \mu) . $$
Take the supremum over $\nu \in \Gamma^\circ$. For the large deviation principle, note that $H(\cdot \mid \mu)$ is continuous, so in particular lower semicontinuous, and apply the two bounds to $\Gamma = F$ for a closed set $F$ and to $\Gamma = G$ for an open set $G$. Then $\bar\Gamma = F$ in the first case and $\Gamma^\circ = G$ in the second.
:::

Sanov proved the theorem for laws on $\mathbb{R}$, with the weak convergence of laws as the topology [@sanov1957]. The finite case already contains the main idea: the probability of a set of profiles is decided by its most likely profile, and the number of profiles does not matter on the exponential scale.

## Cramér's rate as a smallest relative entropy

The sample mean is a function of the empirical law: $S_n/n = \sum_a a \, (L_n)_a$ when $A \subseteq \mathbb{R}$. So Sanov's theorem contains Cramér's theorem for finite laws, with the rate given by a minimum.

::: theorem thm:ldev-contraction (The contraction principle on a finite alphabet)
Let $A \subseteq \mathbb{R}$ be finite, let $\mu$ be a law on $A$ with $\mu_a > 0$ for each $a$, and let $I$ be its rate function. For each $x$ strictly between $\min A$ and $\max A$,
$$ I(x) = \min \Big\{ H(\nu \mid \mu) : \nu \in \Delta, \ \sum_a a \, \nu_a = x \Big\} , $$
and the minimum is attained only at the tilted law $\mu_\theta$ with $\Lambda'(\theta) = x$.
:::

::: proof
Let $\nu$ have the mean $x$. By @eq:ldev-gibbs with $f(a) = a$, for each $\theta$,
$$ H(\nu \mid \mu) = \theta x - \Lambda(\theta) + H(\nu \mid \mu_\theta) \ge \theta x - \Lambda(\theta) , $$
so $H(\nu \mid \mu) \ge I(x)$. By Step 4 of the proof of @thm:ldev-cramer, there is a $\theta$ with $\Lambda'(\theta) = x$. Then $\mu_\theta$ has the mean $x$ by @prop:ldev-tilted-mean, and $H(\mu_\theta \mid \mu) = \theta x - \Lambda(\theta) = I(x)$ by @eq:ldev-gibbs with $\nu = \mu_\theta$. If $H(\nu \mid \mu) = I(x)$, then $H(\nu \mid \mu_\theta) = 0$, and $\nu = \mu_\theta$ by part 1 of @prop:ldev-gibbs.
:::

::: lean thm:ldev-contraction
:::

The name comes from a general fact. Let laws $\nu_n$ satisfy a large deviation principle with a good rate $J$, that is, one whose sets $\{J \le a\}$ are compact. If $f$ is continuous, then the images of $\nu_n$ under $f$ satisfy one with the rate $y \mapsto \inf\{J(\nu) : f(\nu) = y\}$ [@dembozeitouni1998, Theorem 4.2.1]. On the compact simplex $\Delta$, every lower semicontinuous rate is good. The map $f$ contracts the information in $L_n$ to one number.

For the die and $x = 4$, the Go function `Gibbs` finds the tilted law of @fig:ldev-tilting with $\theta = 0.174629$, and `RelEntropy` gives $H(\mu_\theta \mid \mu) = 0.043253$. The test checks that this equals the value $I(4)$ computed by `Rate`. It also checks that another law with the mean $4$, the law with the mass $\frac12$ on $3$ and on $5$, has a larger relative entropy. The theorem also explains the tables of @sec:ldev-upper: given that the mean of the dice is $4$ or more, the most likely way is that each face appears with the frequency of the tilted law. Panel (b) of @fig:ldev-sanov shows the exponent of $\mathbb{P}(S_n \ge 4n)$ approaching $0.043253$.

::: check chk:ldev-sanov
1. Compute $H(\mu \mid \nu)$ for the coins with $\nu = (0.4, 0.6)$ and $\mu = (0.5, 0.5)$, and compare it with $H(\nu \mid \mu) = 0.020136$.
2. How many types of length $4$ are there on $3$ letters? List those with $\nu_1 = 0$.
3. Let $\Gamma = \{\nu : \nu_6 \ge \frac13\}$ for the fair die. Which law in $\Gamma$ has the smallest relative entropy? Guess it by symmetry.
:::
