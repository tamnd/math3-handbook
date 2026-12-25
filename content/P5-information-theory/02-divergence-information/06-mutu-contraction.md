---
title: How much noise destroys
---

Data processing says that noise cannot add information. In the chain of ten copies each step did more: it took away at least $36$ percent. Is this true for all variables that send a bit through the noise, or only for this chain?

Throughout this section $p \in [0, 1]$ is the noise of a binary symmetric channel, and
$$ \eta = (1 - 2p)^2 . $$ {#eq:mutu-eta}
For $p = 0.1$ this is $0.64$. For $p = \frac12$ the output does not depend on the input, and $\eta = 0$.

## Two coins after the noise

First we compare two coins. The channel turns the chances $a$ and $b$ into $a * p$ and $b * p$. For $a = 0.9$, $b = 0.5$ and $p = 0.1$ the new chances are $0.82$ and $0.5$. The divergence falls from $0.531$ to $0.320$, and $0.64 \cdot 0.531 = 0.340$ is a little more. In the other order, $d(0.5 \,\Vert\, 0.9) = 0.737$ becomes $d(0.5 \,\Vert\, 0.82) = 0.380$, and $0.64 \cdot 0.737 = 0.472$.

::: lemma lem:mutu-two-coins (Noise on two coins) {lean="none: not in Mathlib"}
Let $a, p \in [0, 1]$ and $0 < b < 1$. Then
$$ d(a * p \,\Vert\, b * p) \le (1 - 2p)^2 \, d(a \,\Vert\, b) . $$ {#eq:mutu-two-coins-noise}
:::

::: proof
For $p = 0$ and $p = 1$ both sides are equal. Let $0 < p < 1$. Then $t = b * p$ lies in $(0, 1)$, since it is a mean of $p$ and $1 - p$. The same holds for $s = a * p$. We study the difference as a function of $a$:
$$ f(a) = (1 - 2p)^2 \, d(a \,\Vert\, b) - d(a * p \,\Vert\, t) , \qquad 0 \le a \le 1 . $$
It is continuous, and $f(b) = 0$. For $0 < a < 1$ the derivative of $d(a \,\Vert\, b)$ in $a$ is $\log \frac{a}{1 - a} - \log \frac b{1 - b}$. The derivative of $a * p$ is $1 - 2p$. So
$$ f'(a) = (1 - 2p)^2 \Big( \log \frac a{1 - a} - \log \frac b{1 - b} \Big) - (1 - 2p) \Big( \log \frac s{1 - s} - \log \frac t{1 - t} \Big) , $$
and $f'(b) = 0$, since $s = t$ for $a = b$. The second derivative is
$$ f''(a) = \frac{(1 - 2p)^2}{\ln 2} \Big( \frac1{a(1 - a)} - \frac1{s(1 - s)} \Big) . $$ {#eq:mutu-second-derivative}

By @eq:mutu-star, $\lvert 1 - 2s \rvert = \lvert 1 - 2a \rvert \, \lvert 1 - 2p \rvert \le \lvert 1 - 2a \rvert$. Since $s(1 - s) = \frac14 (1 - (1 - 2s)^2)$, we get $s(1 - s) \ge a(1 - a)$. Hence $f'' \ge 0$ on $(0, 1)$. So $f$ is convex there by @prop:convex-second-derivative, and its graph lies above the tangent line at $b$, which is the line $0$. So $f \ge 0$ on $(0, 1)$, and by continuity also at $0$ and $1$.
:::

The step with $s(1 - s)$ is the reason for the loss: noise moves a chance toward $\frac12$, where the divergence curves least.

## One bit

::: theorem thm:mutu-contraction (Noise on one bit) {lean="none: not in Mathlib"}
Let $U \to X \to Y$ be a Markov triple, where $U$ has finitely many values, $X$ is a bit, and $Y$ is the output of the binary symmetric channel with the noise $p$ for the input $X$. The **strong data processing inequality** for this channel is
$$ I(U; Y) \le (1 - 2p)^2 \, I(U; X) . $$ {#eq:mutu-contraction}
:::

::: proof
Put $b = \mathbb{P}(X = 1)$, and $a_u = \mathbb{P}(X = 1 \mid U = u)$ for each $u$ with $\mathbb{P}(U = u) > 0$. If $b = 0$ or $b = 1$, then $X$ is constant, and $a_u = b$ for all these $u$. Then $Y$ is independent of $U$, and both sides are $0$.

Let $0 < b < 1$. By @eq:mutu-mean-divergence, with $U$ in the place of $X$,
$$ I(U; X) = \sum_u \mathbb{P}(U = u) \, d(a_u \,\Vert\, b) . $$
The noise does not look at $U$, so $\mathbb{P}(Y = 1 \mid U = u) = a_u * p$ and $\mathbb{P}(Y = 1) = b * p$. Hence $I(U; Y) = \sum_u \mathbb{P}(U = u) \, d(a_u * p \,\Vert\, b * p)$. Now use @lem:mutu-two-coins for each term.
:::

So each noisy step on a bit keeps at most the part $\eta$ of the information, whatever $U$ is. For the ten copies, $X_0 \to X_{k-1} \to X_k$ gives $I(X_0; X_k) \le \eta \, I(X_0; X_{k-1})$. Hence $I(X_0; X_k) \le \eta^k = (1 - 2p)^{2k}$, the line in @fig:mutu-processing. The factor $\eta$ is the best one for one bit, as @exr:mutu-best-constant shows.

## Many bits

Now let $X^n = (X_1, \ldots, X_n)$ be bits, and let each of them pass its own noisy channel: $Y_i = X_i + Z_i$ modulo $2$. The noises $Z_1, \ldots, Z_n$ are independent bits with $\mathbb{P}(Z_i = 1) = p$, and they are independent of $(U, X^n)$.

::: theorem thm:mutu-contraction-many (Noise on many independent bits) {lean="none: not in Mathlib"}
If $X_1, \ldots, X_n$ are independent and $U$ has finitely many values, then
$$ I(U; Y^n) \le (1 - 2p)^2 \, I(U; X^n) . $$ {#eq:mutu-contraction-many}
:::

Here $U$ and $X^n$ may depend on each other in any way. The bits $X_i$ need not be fair.

::: proof
We use induction on $n$. The case $n = 1$ is @thm:mutu-contraction. Let $n \ge 2$, and let the claim hold for $n - 1$ bits and all variables $U$.

*The last output.* By the chain rule,
$$ I(U; Y^n) = I(U; Y^{n-1}) + I(U; Y_n \mid Y^{n-1}) . $$
Fix a value $y$ of $Y^{n-1}$ with positive probability. The noise $Z_n$ is independent of $(U, X_n, Y^{n-1})$. So, given $Y^{n-1} = y$, it is still a noise with the chance $p$ that is independent of $(U, X_n)$. Therefore @thm:mutu-contraction holds under this condition. The mean over $y$ gives $I(U; Y_n \mid Y^{n-1}) \le \eta \, I(U; X_n \mid Y^{n-1})$. By the chain rule again, $I(U; X_n \mid Y^{n-1}) = I(U; X_n, Y^{n-1}) - I(U; Y^{n-1})$. Together,
$$ I(U; Y^n) \le (1 - \eta) \, I(U; Y^{n-1}) + \eta \, I(U; X_n, Y^{n-1}) . $$ {#eq:mutu-many-one}

*The first outputs.* Put $J = I(U; X^{n-1} \mid X_n)$. Given $X_n = x$, the bits $X_1, \ldots, X_{n-1}$ are independent. Their noises are independent of each other and of $(U, X^{n-1})$. So the hypothesis of the induction holds under this condition, and the mean over $x$ gives $I(U; Y^{n-1} \mid X_n) \le \eta J$. Hence
$$ I(U; X_n, Y^{n-1}) = I(U; X_n) + I(U; Y^{n-1} \mid X_n) \le I(U; X_n) + \eta J . $$ {#eq:mutu-many-two}

*Without the condition.* The induction also gives $I(U; Y^{n-1}) \le \eta \, I(U; X^{n-1})$. Since $X_n$ and $X^{n-1}$ are independent, @eq:mutu-independent-condition gives $I(X^{n-1}; U) \le I(X^{n-1}; U \mid X_n)$. So
$$ I(U; Y^{n-1}) \le \eta J . $$ {#eq:mutu-many-three}

*The sum.* We have $1 - \eta \ge 0$. Put @eq:mutu-many-two and @eq:mutu-many-three into @eq:mutu-many-one:
$$ I(U; Y^n) \le (1 - \eta) \eta J + \eta \, I(U; X_n) + \eta^2 J = \eta \big( I(U; X_n) + J \big) . $$
The bracket is $I(U; X_n) + I(U; X^{n-1} \mid X_n) = I(U; X^n)$ by the chain rule.
:::

The independence of the $X_i$ cannot be left out. Let $X$ be a fair bit, let $n = 2$ and $U = X_1 = X_2 = X$. Then $Y_1$ and $Y_2$ are two noisy looks at the same bit. For $p = 0.1$ they agree with the probability $0.82$, and a direct count gives $I(X; Y_1, Y_2) = 0.742$. But $0.64 \cdot I(X; X_1, X_2) = 0.64$. Repeating a message fights the noise, and for independent bits there is no repetition.

## Which question survives the noise best?

Let $X^n$ be $n$ independent fair bits, and let $f$ be a function from $\{0, 1\}^n$ to $\{0, 1\}$. It is a question with the answers yes and no about the word. How much do the noisy bits $Y^n$ say about the answer? With $U = f(X^n)$ we have $I(U; X^n) = H(U) \le 1$. So @thm:mutu-contraction-many gives
$$ I(f(X^n); Y^n) \le (1 - 2p)^2 . $$ {#eq:mutu-boolean-bound}

::: example ex:mutu-three-bits (All questions about three bits)
For $n = 3$ there are $2^8 = 256$ functions. For $p = 0.1$ the program computes $I(f(X^3); Y^3)$ for all of them, and @fig:mutu-functions shows the values. The largest value is $0.5310$. It belongs to the six functions $x_i$ and $1 - x_i$, which ask for one bit. The next value is $0.4572$, for the majority of the three bits and the functions that come from it by exchanging $0$ and $1$ in some places. The product $x_1 x_2$ gives $0.3975$. The parity $x_1 + x_2 + x_3$ modulo $2$ gives $0.1984 = 1 - h(p_3)$, with $p_3 = 0.244$ from @ex:mutu-ten-copies.

We check the value for the parity by hand. The parity of $Y^3$ differs from the parity of $X^3$ exactly if the number of errors is odd, and this has the probability $p * p * p = 0.244$. By symmetry nothing else in $Y^3$ helps.
:::

::: figure fig:mutu-functions {fig=p5-mutu-functions width=1.0}
The information $I(f(X^3); Y^3)$ for all $256$ functions of three fair bits with the noise $0.1$. The horizontal axis is the number of words with $f = 1$. Many functions share one dot. The dashed line is $1 - h(0.1) = 0.531$, and the upper line is the bound $(1 - 2p)^2 = 0.64$.
:::

So no question about three bits beats the question for one bit. Is this true for all $n$?

::: remark rem:mutu-courtade-kumar (The Courtade-Kumar conjecture) {lean="none: a conjecture"}
Thomas Courtade and Gowtham Kumar conjectured the following [@courtadekumar2014]. For all $n \ge 1$, all $p \in [0, 1]$ and all $f : \{0, 1\}^n \to \{0, 1\}$, with $X^n$ uniform on $\{0, 1\}^n$,
$$ I(f(X^n); Y^n) \le 1 - h(p) . $$ {#eq:mutu-courtade-kumar}
The function $f(x) = x_1$ attains the bound. For $p = 0.1$ the conjecture says $0.531$, and @eq:mutu-boolean-bound proves $0.64$.

Status on December 25, 2026: several preprints since September 2026 claim proofs or stronger statements, among them [@chengohari2026; @kytran2026; @mahdavifar2026; @openai2026ba; @openai2026bb; @ky2026]. We know of no refereed version. The abstract of the first one says that Lean has checked its entire proof. In this book the statement stays a conjecture, and no proof uses it.
:::

@fig:mutu-contraction compares the proved bound with the value of the conjecture for $p \le \frac12$. Both are symmetric about $\frac12$. They agree for $p = 0$ and $p = \frac12$. For $p \to \frac12$ the quotient of $1 - h(p)$ and $(1 - 2p)^2$ tends to $\frac1{2 \ln 2} = 0.721$.

::: figure fig:mutu-contraction {fig=p5-mutu-contraction width=1.0}
The factor $(1 - 2p)^2$ of the strong data processing inequality and the value $1 - h(p)$ of one noisy bit, for the noise $p$ from $0$ to $\frac12$. At $p = 0.1$ the values are $0.640$ and $0.531$.
:::

::: check chk:mutu-contraction
1. A bit passes two binary symmetric channels, first with the noise $0.1$ and then with the noise $0.2$. Which single channel does the same? Check that its $\eta$ is the product of the two.
2. Let $X_1, \ldots, X_n$ be independent fair bits and let $U = X_1 + \cdots + X_n$ modulo $2$. Compute $I(U; Y^n)$ and compare it with @thm:mutu-contraction-many.
3. Which step of the proof of @thm:mutu-contraction-many fails for $X_1 = X_2$?
:::
