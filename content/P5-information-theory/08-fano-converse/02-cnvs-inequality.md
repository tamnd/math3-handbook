---
title: Fano's inequality
---

You guess a letter $X$, and after the guess you ask how much uncertainty is left. Take four letters, and suppose the first one has the chance 0.7 and each other one has 0.1. You guess the first letter and are wrong with the chance 0.3. The entropy counts in two steps. First somebody tells you whether you are wrong, and this answer is worth $h(0.3) = 0.881$ bits. If you are wrong, three equal letters remain, worth $\log 3 = 1.585$ bits. So
$$ H(X) = 0.881 + 0.3 \cdot 1.585 = 1.357 . $$
For other laws with the same error the three letters need not be equal, and then the last term is smaller. That is the whole proof. We only have to let the guess depend on an observation.

For an integer $k \ge 2$ and $0 \le e \le 1$ let
$$ \varphi_k(e) = h(e) + e \log (k - 1) . $$ {#eq:cnvs-phi}

::: theorem thm:cnvs-fano (Fano's inequality) {lean="none: Mathlib has the function as Real.qaryEntropy, but not the inequality"}
Let $X$ have values in a finite alphabet $\mathcal{X}$ with $k \ge 2$ letters. Let $\hat X$ be a guess with values in $\mathcal{X}$ that is made from an observation $Y$, so $X \to Y \to \hat X$ is a Markov triple (@def:mutu-markov-triple). Let $e = \mathbb{P}(\hat X \ne X)$. Then **Fano's inequality** holds:
$$ H(X \mid Y) \le H(X \mid \hat X) \le \varphi_k(e) = h(e) + e \log (k - 1) . $$ {#eq:cnvs-fano}
If the guess may also have values outside $\mathcal{X}$, the same holds with $\log k$ in place of $\log (k - 1)$.
:::

::: proof
By @thm:mutu-data-processing, $I(X; \hat X) \le I(X; Y)$. Both are $H(X)$ minus a conditional entropy, by @prop:mutu-forms. This gives the first inequality.

Let $E = 1$ if $\hat X \ne X$, and $E = 0$ otherwise. We expand $H(X, E \mid \hat X)$ in two ways with part 3 of @thm:entr-chain-rule:
$$ H(X \mid \hat X) + H(E \mid X, \hat X) = H(X, E \mid \hat X) = H(E \mid \hat X) + H(X \mid E, \hat X) . $$
The pair $(X, \hat X)$ determines $E$, so $H(E \mid X, \hat X) = 0$. By @thm:entr-conditioning, $H(E \mid \hat X) \le H(E) = h(e)$. It remains to bound the last term. If $E = 0$ and $\hat X = \hat x$, then $X = \hat x$, and no entropy is left. If $E = 1$ and $\hat X = \hat x$, then $X$ is one of the $k - 1$ letters other than $\hat x$, so its entropy is at most $\log (k - 1)$ by @thm:entr-bounds. The mean over the values of $(E, \hat X)$ is
$$ H(X \mid E, \hat X) \le \mathbb{P}(E = 1) \log (k - 1) = e \log (k - 1) . $$
If $\hat X$ has a value outside $\mathcal{X}$, all $k$ letters are possible for $X$, and we get $\log k$.
:::

The guess may use its own randomness, as in the Markov triple. If there is no observation, take a constant $Y$. Then the theorem bounds $H(X)$ by the error of a blind guess. For two letters $\log (k - 1) = 0$, and the bound is $h(e)$.

The function $\varphi_k$ is a divergence in disguise. Write out $d(e \,\Vert\, 1 - \frac1k)$ and collect the terms with $\log k$ and $\log (k - 1)$:
$$ \varphi_k(e) = \log k - d\big(e \,\big\Vert\, 1 - \tfrac1k \big) . $$ {#eq:cnvs-phi-divergence}
So $\varphi_k \le \log k$, with equality only for $e = 1 - \frac1k$. This is the error of a random guess, and there the inequality says nothing. The derivative of $\varphi_k$ for $0 < e < 1$ is $\log \frac{(1 - e)(k - 1)}{e}$. It is positive for $e < 1 - \frac1k$, so $\varphi_k$ increases up to this point and decreases after it.

::: example ex:cnvs-four-letters (A guess among four letters)
Let $k = 4$, so $\varphi_4(e) = h(e) + 1.585 \, e$. The bound has the values
$$ \varphi_4(0.1) = 0.627 , \qquad \varphi_4(0.3) = 1.357 , \qquad \varphi_4(0.75) = 2 . $$
The law $(0.7, 0.1, 0.1, 0.1)$ with the guess 1 has the error 0.3 and the entropy 1.357, so here Fano's inequality is an equality. The law $(0.7, 0.3, 0, 0)$ has the same error and the entropy $h(0.3) = 0.881$.

Now read the bound from the other side. An observation leaves $H(X \mid Y) = 1.5$ bits. Then $\varphi_4(e) \ge 1.5$, and since $\varphi_4$ increases up to $\frac34$, a calculator gives $e \ge 0.354$. No way to guess from this observation has a smaller error.
:::

@fig:cnvs-fano shows the pairs of error and entropy for four letters. The best guess without an observation is the letter with the largest chance, so $e = 1 - \max_x p(x)$. Each term of the entropy has $\log \frac1{p(x)} \ge \log \frac1{1 - e}$. So the points lie between the curve of Fano and the curve $\log \frac1{1 - e}$.

::: figure fig:cnvs-fano {fig=p5-cnvs-fano width=1.0}
Error and entropy for four letters. Each dot is a random law $p$ on four letters. Its error is $e = 1 - \max p(x)$, and its height is the entropy. The upper curve is $\varphi_4(e)$, the lower one is $\log \frac1{1 - e}$.
:::

In most uses the unknown letter is uniform and the alphabet is large. Then we want a bound for the error that can be read off at once.

::: corollary cor:cnvs-uniform-guess (Guessing one of $M$ equal values) {lean="none: not in Mathlib"}
Let $X$ be uniform on a set with $M \ge 2$ elements, and let $X \to Y \to \hat X$ be a Markov triple. The guess may have values outside the set. Then
$$ \mathbb{P}(\hat X \ne X) \ge 1 - \frac{I(X; Y) + 1}{\log M} . $$ {#eq:cnvs-uniform-guess}
:::

::: proof
Let $e$ be the error. By @prop:mutu-forms and @thm:cnvs-fano,
$$ \log M - I(X; Y) = H(X \mid Y) \le h(e) + e \log M \le 1 + e \log M . $$
Divide by $\log M > 0$ and solve for $e$.
:::

For the 1000 numbers and the hint of 3 bits this is $1 - \frac4{9.97} = 0.599$. The bound has a price, the term $\frac1{\log M}$. For $M = 2$ it says only $e \ge -I(X; Y)$, so it is of no use for a small set.

## Close laws have close entropies

The next result compares two laws. Let $p$ and $q$ be laws on $\mathcal{X}$ with the total variation distance $t = d_{TV}(p, q)$. If $X$ has the law $p$ and $X'$ has the law $q$, and both live on one probability space, then $\mathbb{P}(X \ne X') \ge t$ by @lem:coupling-inequality. We need a pair that reaches this bound, a *best coupling*.

::: lemma lem:cnvs-best-coupling (A best coupling) {lean="none: not in Mathlib"}
Let $p$ and $q$ be laws on a finite alphabet with the distance $t = d_{TV}(p, q)$. There are random variables $X$ with the law $p$ and $X'$ with the law $q$ such that $\mathbb{P}(X \ne X') = t$.
:::

::: proof
Let $r(x) = \min(p(x), q(x))$. We have $p(x) - r(x) = \max(p(x) - q(x), 0)$. By @prop:markov-tv-formula these numbers have the sum $t$, and by symmetry the numbers $q(x) - r(x)$ have the sum $t$ too. If $t = 0$, then $p = q$ and we take $X' = X$. If $t > 0$, give the pair $(x, x')$ the probability
$$ J(x, x') = r(x) \mathbf{1}_{x = x'} + \frac{(p(x) - r(x)) (q(x') - r(x'))}t . $$ {#eq:cnvs-coupling}
The sum over $x'$ is $r(x) + (p(x) - r(x)) = p(x)$, and the sum over $x$ is $q(x')$. For each $x$ one of the numbers $p(x) - r(x)$ and $q(x) - r(x)$ is 0. So the second term is 0 for $x = x'$, and $\mathbb{P}(X = X') = \sum_x r(x) = 1 - t$.
:::

@fig:cnvs-coupling shows the construction. The two laws share the part $r$ with the weight $1 - t$. With this chance both variables take the same letter from the common part. Otherwise $X$ comes from what is left of $p$, and $X'$ from what is left of $q$.

::: figure fig:cnvs-coupling {fig=p5-cnvs-coupling width=1.0}
Two laws on five letters, drawn over each other. The shaded part belongs to both, and it has the weight $1 - t$. What is left of $p$ and what is left of $q$ have the weight $t$ each, and they lie over different letters.
:::

::: theorem thm:cnvs-continuity (Entropy is continuous, with a bound) {lean="none: not in Mathlib"}
Let $p$ and $q$ be laws on an alphabet with $k \ge 2$ letters, and let $t = d_{TV}(p, q)$. Then
$$ | H(p) - H(q) | \le \varphi_k(t) = h(t) + t \log (k - 1) . $$ {#eq:cnvs-continuity}
If you know only that $t \le s$ for some $s \le 1 - \frac1k$, then $|H(p) - H(q)| \le \varphi_k(s)$.
:::

::: proof
Take $X$ and $X'$ from @lem:cnvs-best-coupling. By @thm:entr-chain-rule, $H(X) \le H(X, X') = H(X') + H(X \mid X')$. Read $X'$ as a guess for $X$. Its error is $t$, so @thm:cnvs-fano with $Y = \hat X = X'$ gives $H(X \mid X') \le \varphi_k(t)$. Hence $H(p) - H(q) \le \varphi_k(t)$, and the same holds with $p$ and $q$ exchanged. The last claim is true because $\varphi_k$ increases on the interval from 0 to $1 - \frac1k$.
:::

::: example ex:cnvs-ten-letters (Two laws on ten letters)
Let $k = 10$ and $t = 0.1$. Then the entropies differ by at most
$$ \varphi_{10}(0.1) = 0.469 + 0.1 \cdot \log 9 = 0.469 + 0.317 = 0.786 . $$
The bound is reached. The law that gives the first letter the chance 1 has the entropy 0. The law with 0.9 on the first letter and $\frac{0.1}9$ on each other letter has the distance 0.1 from it and the entropy 0.786.

So a change of 10 percent can create more than three quarters of a bit. For small $t$ most of it comes from $h(t)$, which is much larger than $t$ itself. For $t = 0.001$ the bound is 0.0146.
:::

The bound grows with the alphabet, and it has to. If $k$ is not bounded, a tiny $t$ can hide a large entropy, since $t \log (k - 1)$ has no limit. On an infinite alphabet the entropy is not continuous for the total variation distance, and @exr:cnvs-best-error has an example.

::: pitfall pit:cnvs-wrong-direction (A small error, but no small uncertainty)
Fano's inequality for a letter from $2^{1000}$ values allows $H(X \mid Y) = 10$ bits when the error is 0.01. So "the error is small" does not say that the uncertainty is small in bits. It is small compared with $\log |\mathcal{X}|$.
:::

::: check chk:cnvs-inequality
1. A letter is uniform on 32 values, and an observation carries 2 bits about it. Which bound for the error does @cor:cnvs-uniform-guess give?
2. Let $X$ be a fair bit and $e = \frac14$ the error of the best guess from $Y$. How large can $H(X \mid Y)$ be?
3. Why is the case $e > 1 - \frac1k$ possible in @thm:cnvs-fano, and what would you do with such a guess for $k = 2$?
4. Find $t$ and the bound of @thm:cnvs-continuity for the laws $(\frac12, \frac12, 0)$ and $(\frac12, 0, \frac12)$. Compare with the difference of the entropies.
:::
