---
title: Entropy
---

How surprised are you when a letter $x$ appears? A letter that is certain gives no surprise. A letter with the chance $\frac12$ surprises like one flip of a coin, and a letter with the chance $\frac1{64}$ surprises like six flips that all agree with your guess. The number $\log(1/p(x))$ says this for each chance. The entropy is its mean.

::: definition def:entr-entropy (Entropy) {lean="none: Mathlib has the summand as Real.negMulLog, with the natural logarithm, and no name for the sum"}
Let $X$ be a random variable with values in a finite or countable alphabet and with the law $p$. The **Shannon entropy** of $X$, or of $p$, is
$$ H(X) = H(p) = \sum_{x : p(x) > 0} p(x) \log \frac1{p(x)} . $$
:::

Each term is at least 0, since $p(x) \le 1$. So the sum has a value in $[0, \infty]$, in each order. For a finite alphabet it is finite. The letters outside the support add nothing, and we write this as the rule $0 \log 0 = 0$. The rule fits the function $t \log(1/t)$. Since $\ln s \le s - 1 < s$ for $s > 0$, we have for $0 < t \le 1$, with $s = 1/\sqrt t$,
$$ 0 \le t \ln \frac1t = 2 t \ln \frac1{\sqrt t} \le 2 \sqrt t . $$ {#eq:entr-small}
So $t \log(1/t)$ tends to 0 as $t \to 0$, and with the value 0 at 0 it is a continuous function on $[0, 1]$.

The entropy is a mean: $H(X) = \mathbb{E}\big[\log(1/p(X))\big]$, where $p(X)$ is the chance of the letter that appears. It depends only on the chances. If you give the letters new names, the entropy stays the same.

The unit is the **bit of information**: the entropy of one flip of a fair coin is $\frac12 \log 2 + \frac12 \log 2 = 1$. A letter 0 or 1 in a computer is called a bit too. Its entropy is one bit only if both values are equally likely. With another base only the unit changes. Since $\log t = \log e \cdot \ln t$, the sum with $\ln$ is the entropy divided by $\log e \approx 1.443$.

@fig:entr-surprise shows the terms of the sum. A frequent letter gives little surprise, and a rare letter gives much, but seldom. Both terms are small.

::: figure fig:entr-surprise {fig=p5-entr-surprise width=0.9}
The surprise $\log(1/p)$ of a letter with the chance $p$. A letter adds the area of its rectangle to the entropy. For $p = \frac18$ the area is $\frac38$, for $p = \frac12$ it is $\frac12$, and for $p = 0.9$ it is only 0.137.
:::

In the program the definition is one loop.

```go file=examples/P5/entropy/entropy.go region=entropy
// H is the entropy of the law p in bits. A letter with chance 0 adds nothing.
func H(p []float64) float64 {
    sum := 0.0
    for _, px := range p {
        if px > 0 {
            sum += px * math.Log2(1/px)
        }
    }
    return sum
}
```

## Examples

For two letters with the chances $p$ and $1 - p$ the entropy is a function of the number $p$. It is the binary entropy function
$$ h(p) = p \log \frac1p + (1 - p) \log \frac1{1 - p} , \qquad 0 \le p \le 1 . $$
Then $h(0) = h(1) = 0$ and $h(\frac12) = 1$, and $h(1 - p) = h(p)$. @fig:entr-binary shows the graph. A coin that shows heads once in ten flips has the entropy $h(0.1) = 0.469$. This is almost half the entropy of a fair coin. Near 0 the graph is steep. A lamp that fails with the chance 0.01 has the entropy 0.081, eight times the chance itself.

::: figure fig:entr-binary {fig=p5-entr-binary width=0.8}
The binary entropy function. The marked values are $h(0.1) = 0.469$, $h(0.2) = 0.722$ and $h(0.5) = 1$. The graph is symmetric about $\frac12$, and its tangents at the two ends are vertical.
:::

::: example ex:entr-dice (Two dice)
Throw two fair dice, and let $S$ be the sum. It takes the values 2 to 12 with the chances $\frac1{36}, \frac2{36}, \ldots, \frac6{36}, \ldots, \frac1{36}$. The entropy is $H(S) = 3.274$ bits. If the eleven sums were equally likely, the entropy would be $\log 11 = 3.459$ bits. The two dice themselves are a uniform variable on 36 pairs, with the entropy $\log 36 = 5.170$. The sum forgets which die shows what, and this costs 1.896 bits.
:::

::: example ex:entr-first-success (The first head)
Flip a fair coin until the first head, and let $T$ be the number of flips. Then $\mathbb{P}(T = k) = 2^{-k}$ for $k = 1, 2, \ldots$, the geometric law of @def:geometric with the parameter $\frac12$. So
$$ H(T) = \sum_{k=1}^{\infty} 2^{-k} \log 2^k = \sum_{k=1}^{\infty} k \, 2^{-k} = \mathbb{E}[T] = 2 . $$
The alphabet is infinite, and the entropy is 2 bits. You can learn the value of $T$ with the questions "is it 1?", "is it 2?", and so on. This takes $T$ questions, so 2 in the mean.
:::

::: example ex:entr-copies (Independent copies)
Let $X_1, \ldots, X_n$ be independent copies of $X$. Then $p(X^n) = p(X_1) \cdots p(X_n)$, so $\log(1/p(X^n))$ is the sum of the numbers $\log(1/p(X_i))$. Take the mean, by linearity (@thm:linearity-expectation): $H(X^n) = n H(X)$. A word of 1000 flips of the coin with the chance 0.1 has the entropy 469 bits.
:::

## Gibbs' inequality

You think that the letters have the chances $q(x)$, but the true chances are $p(x)$. Then your surprise at $x$ is $\log(1/q(x))$, and its mean is $\sum p(x) \log(1/q(x))$. A wrong belief makes the mean surprise larger. Many inequalities of this book rest on this fact.

::: lemma lem:entr-gibbs (Gibbs' inequality) {lean="none: planned, from Real.log_le_sub_one_of_pos"}
Let $p$ be a law on a finite or countable alphabet $\mathcal{X}$, and let $q : \mathcal{X} \to [0, \infty)$ be a function with $\sum_x q(x) \le 1$. Then
$$ \sum_{x} p(x) \log \frac1{p(x)} \le \sum_{x} p(x) \log \frac1{q(x)} , $$
where both sums run over the support of $p$, and a term with $q(x) = 0$ is $\infty$. If the left side is finite, equality holds exactly if $q(x) = p(x)$ for each $x$ in $\mathcal{X}$.
:::

This is **Gibbs' inequality**. All terms on both sides are at least 0, since $q(x) \le 1$, so both sums have a meaning. The proof uses one inequality of N1: $\ln t \le t - 1$ for $t > 0$, with equality only at $t = 1$.

::: proof
Let $S$ be the support of $p$. If $q(x) = 0$ for some $x \in S$, the right side is $\infty$, and the inequality holds. In this case $q \ne p$, and there is no equality when the left side is finite.

Now let $q(x) > 0$ for each $x \in S$. Take $t = q(x)/p(x)$ in $\ln t \le t - 1$, and multiply by $p(x) \log e$. This gives $p(x) \log \frac{q(x)}{p(x)} \le (\log e)\big(q(x) - p(x)\big)$, that is,
$$ p(x) \log \frac1{p(x)} + (\log e) \, p(x) \le p(x) \log \frac1{q(x)} + (\log e) \, q(x) . $$ {#eq:entr-gibbs-term}
Equality holds only if $q(x) = p(x)$. All four terms are at least 0, so we may sum over $S$ also when $S$ is infinite. Let $A$ and $B$ be the left and the right side of the lemma, and let $q(S)$ be the sum of $q$ over $S$. Then
$$ A + \log e \le B + (\log e) \, q(S) \le B + \log e . $$
Subtract the finite number $\log e$: $A \le B$. This holds also for $A = \infty$, and then $B = \infty$.

Let $A$ be finite and $A = B$. Then all sums above are finite, and both inequalities are equalities. The differences of the two sides of @eq:entr-gibbs-term are at least 0 and have the sum 0, so each is 0, and $q(x) = p(x)$ on $S$. So $q(S) = 1$. Since $q$ has a total of at most 1, it is 0 outside $S$, where $p$ is 0 too. So $q = p$. Conversely, for $q = p$ the two sides are the same sum.
:::

The lemma allows a total of $q$ below 1. This is useful at once.

::: example ex:entr-no-fewer (No method asks fewer questions)
A method of yes-no questions finds the winner $X$, and it asks $d(x)$ questions if the winner is $x$. We claim that $\mathbb{E}[d(X)] \ge H(X)$.

Let a fair coin give the answers in place of your friend, and stop when the method names a horse. The method reaches the horse $x$ exactly if the $d(x)$ flips agree with the $d(x)$ true answers for $x$. This has the chance $q(x) = 2^{-d(x)}$. For two horses these events exclude each other, since the method names one horse at the end. So $\sum_x q(x) \le 1$, and Gibbs' inequality gives
$$ H(X) \le \sum_x p(x) \log \frac1{q(x)} = \sum_x p(x) \, d(x) = \mathbb{E}[d(X)] . $$
Equality holds exactly if $d(x) = \log(1/p(x))$ for each horse. For the race of @sec:entr-opening the bound is 2, and method B reaches it.
:::

## The largest and the smallest entropy

::: theorem thm:entr-bounds (Bounds of the entropy) {lean="none: planned; for two letters Mathlib has it as Real.binEntropy_le_log_two"}
Let $X$ have values in a finite alphabet $\mathcal{X}$. Then
$$ 0 \le H(X) \le \log |\mathcal{X}| . $$
The left side is an equality exactly if one letter has the chance 1. The right side is an equality exactly if the law of $X$ is uniform.
:::

::: proof
Each term $p(x) \log(1/p(x))$ with $p(x) > 0$ is at least 0, and it is 0 only for $p(x) = 1$. So $H(X) \ge 0$. If $H(X) = 0$, each letter of the support has the chance 1, so there is one such letter. The converse is $1 \cdot \log 1 = 0$.

For the upper bound take $q(x) = 1/|\mathcal{X}|$ in @lem:entr-gibbs:
$$ H(X) \le \sum_x p(x) \log |\mathcal{X}| = \log |\mathcal{X}| . $$
The left side is finite, so equality holds exactly if $p = q$.
:::

For an alphabet with one letter both bounds are 0, and the only law is uniform. The lower bound and its case of equality hold for countable alphabets, by the same proof. There is no upper bound for them.

@fig:entr-simplex shows the laws with three letters. A law $(p_1, p_2, p_3)$ is a point of a triangle, with the three sure laws at the corners. The entropy is 0 at the corners and grows to $\log 3 = 1.585$ at the centre. On an edge, one letter has the chance 0, and the entropy is the binary entropy of the other two.

::: figure fig:entr-simplex {fig=p5-entr-simplex width=0.75}
Level lines of the entropy on the laws with three letters. The levels are 0.5, 0.8, 1, 1.2, 1.4 and 1.5 bits. The level 1 touches each edge at its middle. The dot in the centre is the uniform law, with $\log 3 = 1.585$ bits.
:::

::: example ex:entr-infinite (A law with infinite entropy)
Let $p(k) = \dfrac{c}{k (\log k)^2}$ for $k = 2, 3, \ldots$ The terms $\frac1{k (\log k)^2}$ decrease, so by @prop:ser-condensation their sum converges together with
$$ \sum_{j \ge 1} 2^j \cdot \frac1{2^j j^2} = \sum_{j \ge 1} \frac1{j^2} . $$
So there is a number $c > 0$ that makes $p$ a law. Now $\log \frac1{p(k)} = \log k + 2 \log \log k + \log \frac1c$, and $\log \log k \ge 0$ for $k \ge 2$. Hence
$$ H(p) \ge \sum_{k \ge 2} \frac{c}{k \log k} + \log \frac1c , $$
and the series diverges, since its condensed form is $\sum c/j$. So $H(p) = \infty$.
:::

::: check chk:entr-entropy
1. Compute the entropy of the law $(\frac12, \frac14, \frac18, \frac18)$ without a machine.
2. In @lem:entr-gibbs, let $p$ be uniform on two of four letters and $q$ uniform on all four. What are the two sides?
3. A variable has 100 values and the entropy 0. What do you know about it?
4. Can a variable with two values have a larger entropy than a variable with a thousand values?
:::
