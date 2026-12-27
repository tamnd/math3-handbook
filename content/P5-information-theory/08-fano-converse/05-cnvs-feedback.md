---
title: Feedback does not help
---

Now the sender can watch the receiver. After each use of the channel the sender learns the output letter, without error and at once. This is the best feedback that one can think of. The next input may depend on the message and on all earlier outputs.

::: definition def:cnvs-feedback (Feedback code) {lean="none: not in Mathlib"}
An $(n, M)$ **feedback code** for the channel $W$ has functions
$$ f_1 : \{1, \ldots, M\} \to \mathcal{X} , \qquad f_i : \{1, \ldots, M\} \times \mathcal{Y}^{i-1} \to \mathcal{X} \quad (2 \le i \le n) $$
and a decoder $g$ from $\mathcal{Y}^n$ to $\{0, 1, \ldots, M\}$. For the message $m$ the channel gives the output word $y^n$ with the probability
$$ P(y^n \mid m) = \prod_{i=1}^n W\big( y_i \mid f_i(m, y^{i-1}) \big) . $$ {#eq:cnvs-feedback-law}
The error of the message $m$ is the chance of $g(Y^n) \ne m$, and the rate is $R = \frac1n \log M$.
:::

@fig:cnvs-feedback shows the loop. The formula is the meaning of "memoryless" for a channel with feedback: given everything that happened before, the use number $i$ obeys the row of its input. The numbers $P(y^n \mid m)$ form a law. Add first over $y_n$, which occurs only in the last factor, then over $y_{n-1}$, and so on. A code without feedback is the special case in which $f_i$ ignores the outputs.

::: figure fig:cnvs-feedback {fig=p5-cnvs-feedback width=1.0}
A code with feedback. Each output letter goes back to the encoder, which uses all earlier outputs for the next input letter.
:::

In Chapter 7 the bound $I(X^n; Y^n) \le nC$ needed a channel without feedback. With feedback it can fail.

::: example ex:cnvs-false-information (More information than the capacity allows)
Take the binary symmetric channel with the noise $\varepsilon = 0.25$ and two uses, so $2C = 2 (1 - h(0.25)) = 0.377$. Let $X_1$ be a fair bit and $X_2 = Y_1$. Then $H(Y^2) = 1 + h(0.25)$. Given $X^2$ the letter $Y_1 = X_2$ is known, and $Y_2$ is a noisy copy of $X_2$, so $H(Y^2 \mid X^2) = h(0.25)$. Hence $I(X^2; Y^2) = 1$.

This is far above $2C$, but it is no use to anybody. The input word contains the noise of the first use, and "information about the input" counts this noise. About the message $X_1$ the output knows only $I(X_1; Y^2) = I(X_1; Y_1) = 0.189$ bits.
:::

So we must follow the message, not the input word.

::: theorem thm:cnvs-feedback (Feedback does not raise the capacity) {lean="none: not in Mathlib"}
Let $W$ be a discrete memoryless channel with the capacity $C$. Each $(n, M)$ feedback code with $M \ge 2$ and the rate $R$ has an average error of at least
$$ 1 - \frac CR - \frac1{nR} . $$
:::

::: proof
Let the message $m$ be uniform, let $Y^n$ be the output word and $X_i = f_i(m, Y^{i-1})$. The chain rule (@thm:mutu-chain-rule) with @eq:mutu-conditional-forms gives
$$ I(m; Y^n) = \sum_{i=1}^n I(m; Y_i \mid Y^{i-1}) = \sum_{i=1}^n \big( H(Y_i \mid Y^{i-1}) - H(Y_i \mid m, Y^{i-1}) \big) . $$ {#eq:cnvs-feedback-chain}
Fix $i$. If the message is $m$ and the earlier outputs are $y^{i-1}$, then $Y_i$ has the law $W_x$ with $x = f_i(m, y^{i-1})$. So the last entropy is a mean of the numbers $H(W_x)$. The letter $x$ has in this mean the weight $\mathbb{P}(X_i = x)$. Therefore
$$ H(Y_i \mid m, Y^{i-1}) = \sum_{x \in \mathcal{X}} \mathbb{P}(X_i = x) H(W_x) = H(Y_i \mid X_i) , $$
because $\mathbb{P}(X_i = x, Y_i = y) = \mathbb{P}(X_i = x) W(y \mid x)$, by the same sum. Also $H(Y_i \mid Y^{i-1}) \le H(Y_i)$ by @thm:entr-conditioning. So
$$ I(m; Y^n) \le \sum_{i=1}^n \big( H(Y_i) - H(Y_i \mid X_i) \big) = \sum_{i=1}^n I(X_i; Y_i) \le n C . $$
The guess is made from $Y^n$, and @cor:cnvs-uniform-guess finishes the proof as in @thm:cnvs-weak-converse.
:::

The receiver's words are no news for the receiver. This is what the proof says with symbols: what has already arrived cannot be sent again, and each new use brings at most $C$ bits.

## What feedback is good for

Feedback can make a code much simpler. For the erasure channel with the chance $\alpha$ of a loss, the sender sees each loss. So there is an obvious plan. Send a bit again and again until it arrives, then take the next bit. The receiver knows the bits without any error.

The number $T$ of uses for one bit has the law $\mathbb{P}(T = t) = \alpha^{t-1} (1 - \alpha)$ for $t \ge 1$. This is the [[geometric-distribution|geometric distribution]] with the parameter $1 - \alpha$, and its mean is $\frac1{1 - \alpha}$. For $\alpha = 0.4$ a bit needs 1.667 uses on average. So 600 bits need 1000 uses on average, and this is exactly the capacity $1 - \alpha = 0.6$. There is no table of codewords and no search. @exr:cnvs-erasure-feedback turns the plan into a code with a fixed length.

Without feedback the sender does not know which bits are lost. Then a good code has to protect all bits at once, and its construction is real work.

Feedback can also change numbers that are not the capacity. In 1956 Shannon found that the zero-error capacity can grow with feedback, while the capacity of a memoryless channel stays the same [@shannon1956]. And for channels with memory the capacity itself can grow. The sender can learn from the first outputs in which state the channel is, and @exr:cnvs-state-feedback computes such a case.

::: check chk:cnvs-feedback
1. In @ex:cnvs-false-information let $\varepsilon = 0$. Compare $I(X^2; Y^2)$ with $2C$.
2. A channel turns each letter into a random letter that does not depend on the input. Can feedback help?
3. For the erasure channel with $\alpha = 0.4$, which share of the bits needs more than three uses?
4. The feedback arrives late: before use $i$ the sender knows only $Y^{i-5}$. Does the theorem still hold?
:::
