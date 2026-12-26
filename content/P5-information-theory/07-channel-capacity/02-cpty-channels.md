---
title: Channels
---

A channel $W$ from $\mathcal{X}$ to $\mathcal{Y}$ is a matrix. It has a row for each input $x$ and a column for each output $y$, and the entry is $W(y \mid x)$. Each row is a law, so its entries are at least 0 and have the sum 1. The columns need not have the sum 1.

::: definition def:cpty-dmc (Discrete memoryless channel) {lean="none: not in Mathlib"}
Let $W$ be a channel from $\mathcal{X}$ to $\mathcal{Y}$, where both alphabets are finite. The **discrete memoryless channel** $W$ turns an input word $x^n$ into an output word $y^n$ with the probability
$$ W^n(y^n \mid x^n) = \prod_{i=1}^n W(y_i \mid x_i) , \qquad n \ge 1 . $$ {#eq:cpty-memoryless}
:::

The word "discrete" says that the alphabets are finite, and "memoryless" says that the noise treats each letter for itself. For a fixed word $x^n$ the products in @eq:cpty-memoryless have the sum 1 over all $y^n$, because the sum splits into $n$ sums over one letter. So $W^n$ is again a channel, from $\mathcal{X}^n$ to $\mathcal{Y}^n$.

::: example ex:cpty-four (Four channels)
1. *The binary symmetric channel* with the noise $\varepsilon$ flips a bit with the chance $\varepsilon$.
2. *The binary erasure channel* with the chance $\alpha$ turns a bit into the sign ? with the chance $\alpha$, and otherwise the bit arrives. The reader sees where a bit is lost.
3. *The **Z-channel*** with the error $\alpha$ sends 0 always as 0, and it sends 1 as 0 with the chance $\alpha$.
4. *The typewriter* has the alphabet $\{0, 1, \ldots, 25\}$, and the row of $x$ has the entry $\frac12$ at $x$ and at $x + 1$ modulo 26.

The first three have the matrices
$$ \begin{pmatrix} 1 - \varepsilon & \varepsilon \\ \varepsilon & 1 - \varepsilon \end{pmatrix} , \qquad \begin{pmatrix} 1 - \alpha & \alpha & 0 \\ 0 & \alpha & 1 - \alpha \end{pmatrix} , \qquad \begin{pmatrix} 1 & 0 \\ \alpha & 1 - \alpha \end{pmatrix} , $$
where the columns of the second one belong to the outputs 0, ? and 1.
:::

::: figure fig:cpty-channels {fig=p5-cpty-channels width=1.0 panels=3}
Three channels with two inputs. Inputs are on the left and outputs on the right, and each arrow carries its chance. Left: the binary symmetric channel. Middle: the erasure channel. Right: the Z-channel, whose three arrows form the letter Z.
:::

@fig:cpty-channels shows the first three channels. A memory cell that can lose its charge but never gains one behaves like the Z-channel. The matrix also gives the output law: $pW$ is the row vector $p$ times the matrix.

## What the definition excludes

A channel with memory can look the same as one without memory if you test only one letter.

::: example ex:cpty-one-noise (One noise for all letters)
Nature tosses one fair coin $Z$ with the values 0 and 1, and keeps it. Then each bit $x_i$ arrives as $y_i = x_i + Z$ modulo 2. For one letter this is the binary symmetric channel with the noise $\frac12$, and the output says nothing about the input.

For $n$ letters it is very different from $W^n$. The sender sets $x_1 = 0$. Then $y_1 = Z$ tells the reader the noise, and the other $n - 1$ bits arrive without an error.
:::

So the matrix of one use does not say how a channel treats words. In this book the words "$n$ uses of $W$" always mean @eq:cpty-memoryless.

A second point is about the sender. In @eq:cpty-memoryless the whole word $x^n$ is chosen first, and the noise acts after that. If $X^n$ is a random word and the output has the law $W^n(\cdot \mid x^n)$ given $X^n = x^n$, we say that the channel is used *without feedback*. Then the joint law is
$$ \mathbb{P}(X^n = x^n, Y^n = y^n) = \mathbb{P}(X^n = x^n) \prod_{i=1}^n W(y_i \mid x_i) . $$ {#eq:cpty-no-feedback}

With feedback the sender sees $Y_1$ before the choice of $X_2$. Then @eq:cpty-no-feedback can fail, although the machine is the same.

::: example ex:cpty-feedback (A copy of the output)
Use the binary symmetric channel with the noise $\varepsilon = 0.1$ twice. The first input $X_1$ is a fair bit, and the second input is $X_2 = Y_1$. Look at the input word $(0, 1)$. It occurs only if $Y_1 = 1$. So
$$ \mathbb{P}(Y_1 = 0 \mid X_1 = 0, X_2 = 1) = 0 , \qquad \text{but} \qquad W(0 \mid 0) = 0.9 . $$
The later input $X_2$ contains news about the earlier noise.
:::

Each single use still obeys the matrix, given all that happened before. Chapter 8 returns to feedback and shows that it does not raise the capacity of a memoryless channel. In this chapter all channels are used without feedback.

::: check chk:cpty-channels
1. Write the matrix of the channel that sends a bit through a Z-channel with the error $\frac12$ and then through a binary symmetric channel with the noise 0.1.
2. The input law of the erasure channel is $(\frac14, \frac34)$. Find the output law.
3. In @ex:cpty-one-noise let $n = 2$. Find the probability of the output $(0, 1)$ for the input $(0, 0)$, and compare it with $W^2$.
:::
