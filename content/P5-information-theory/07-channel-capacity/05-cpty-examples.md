---
title: Capacities by hand
---

With the test we need only a good guess. For channels with symmetry the guess is the uniform law. We first say what symmetry means here, so that the erasure channel is included. Its matrix does not look the same from each output, because the sign ? plays its own part.

::: definition def:cpty-symmetric (Symmetric channel) {lean="none: not in Mathlib"}
A **symmetric channel** is a channel $W$ whose outputs can be split into classes with this property. Keep only the columns of one class. Then the rows of this smaller matrix are permutations of each other, and its columns are permutations of each other.
:::

The binary symmetric channel and the typewriter have one class. For the erasure channel the classes are $\{0, 1\}$ and $\{?\}$, with the smaller matrices
$$ \begin{pmatrix} 1 - \alpha & 0 \\ 0 & 1 - \alpha \end{pmatrix} \qquad \text{and} \qquad \begin{pmatrix} \alpha \\ \alpha \end{pmatrix} . $$
The Z-channel with an error $0 < \alpha < 1$ is not symmetric. If its two columns are one class, the rows are not permutations of each other. If they are two classes, the rows $(1)$ and $(\alpha)$ of the first class fail.

::: theorem thm:cpty-symmetric (Symmetric channels) {lean="none: not in Mathlib"}
For a symmetric channel the uniform law on $\mathcal{X}$ is a best input law. If $q$ is its output law, then $C = D(W_x \,\Vert\, q)$ for each $x$. If there is only one class, then $q$ is uniform and
$$ C = \log |\mathcal{Y}| - H(W_x) \qquad \text{for each } x . $$ {#eq:cpty-one-class}
:::

::: proof
Under the uniform law the output $y$ has the probability $q(y) = \frac1{|\mathcal{X}|} \sum_x W(y \mid x)$. In one class $B$ the columns are permutations of each other, so they have the same sum. Hence $q(y)$ is the same number $q_B$ for each $y$ in $B$. So
$$ D(W_x \,\Vert\, q) = \sum_B \sum_{y \in B} W(y \mid x) \log \frac{W(y \mid x)}{q_B} . $$
If $q_B = 0$, all entries of the class are 0 and add nothing. For a class with $q_B > 0$ the inner sum depends only on the list of the numbers $W(y \mid x)$ with $y$ in $B$, and not on their order. This list is the same for each $x$, up to the order. So $D(W_x \,\Vert\, q)$ is the same number $K$ for each $x$, and @thm:cpty-kkt gives the claim. With one class, $q$ is uniform on $\mathcal{Y}$ and $D(W_x \,\Vert\, q) = \log |\mathcal{Y}| - H(W_x)$.
:::

::: proposition prop:cpty-examples (Three capacities) {lean="none: not in Mathlib"}
1. The binary symmetric channel with the noise $\varepsilon$ has $C = 1 - h(\varepsilon)$.
2. The binary erasure channel with the chance $\alpha$ has $C = 1 - \alpha$.
3. The typewriter with 26 keys has $C = \log 13$.
:::

::: proof
*Part 1.* There is one class, with two outputs, and each row has the entropy $h(\varepsilon)$. *Part 3.* There is one class with 26 outputs, and each row has the entropy 1. So $C = \log 26 - 1$.

*Part 2.* The uniform input has the output law $q(0) = q(1) = \frac{1 - \alpha}2$ and $q(?) = \alpha$. For $\alpha < 1$ the row of 0 has
$$ D(W_0 \,\Vert\, q) = (1 - \alpha) \log \frac{1 - \alpha}{(1 - \alpha)/2} + \alpha \log \frac\alpha\alpha = 1 - \alpha , $$
where the second term is 0 also for $\alpha = 0$. For $\alpha = 1$ all rows are equal, and $C = 0$.
:::

The number $1 - \alpha$ is easy to believe. In the mean the part $1 - \alpha$ of all bits arrives, so no method can bring more. But the sender does not know which bits get lost, and it is not clear yet that this ignorance costs nothing.

@fig:cpty-curves compares the two kinds of noise. A flipped bit costs far more than a lost one. With $\varepsilon = 0.11$ about half of the capacity is gone, while $\alpha = 0.11$ leaves 0.89. The reader of a flipped bit does not see that it is wrong. The binary symmetric channel is useless at $\varepsilon = \frac12$, and at $\varepsilon = 1$ it is perfect again, since a reader can flip each bit back.

::: figure fig:cpty-curves {fig=p5-cpty-curves width=0.8}
The capacity of the binary symmetric channel, $1 - h(\varepsilon)$, and of the erasure channel, $1 - \alpha$, against the chance that a bit is flipped or lost.
:::

## A channel without symmetry

::: example ex:cpty-z-half (The Z-channel with the error $\frac12$)
The rows are $W_0 = (1, 0)$ and $W_1 = (\frac12, \frac12)$. Let the input 1 have the chance $s$ with $0 < s < 1$. The output law is $q = (1 - \frac s2, \frac s2)$. Both letters have a positive weight, so the test asks for equal divergences:
$$ D(W_0 \,\Vert\, q) = \log \frac2{2 - s} , \qquad D(W_1 \,\Vert\, q) = \frac12 \log \frac1{2 - s} + \frac12 \log \frac1s . $$
They are equal exactly if $\frac4{(2 - s)^2} = \frac1{(2 - s) s}$, that is, if $4s = 2 - s$. So $s = \frac25$. The output law is $(\frac45, \frac15)$, and
$$ C = \log \frac54 = 0.3219 . $$
The test was satisfied, so no further check is needed. The noisy letter is used in 40 percent of the time.
:::

The same way works for each channel with two inputs and different rows. By part 3 of @thm:cpty-exists it has $C > 0$, so a best law gives weight to both letters. For more letters the plan is: guess which letters are used, find $q$ with equal divergences for them, and check that the other letters do not have more. If a letter has more, or if a weight comes out negative, the guess was wrong.

::: example ex:cpty-guess (A wrong guess)
Let the rows be $(1, 0)$, $(0, 1)$ and $(\frac34, \frac14)$. Try the first and the third letter. This is a Z-channel with the outputs in the usual order and the error $\frac34$. The two divergences are equal for a law with the output $q = (0.9046, 0.0954)$, and both are 0.1447. But the second letter has $D(W_2 \,\Vert\, q) = \log \frac1{0.0954} = 3.39$. So the guess is wrong, and the test names a letter that has to be used. The letters 1 and 2 with equal weights give $q = (\frac12, \frac12)$ and the divergences 1, 1 and $1 - h(\frac14) = 0.189$. This law passes.
:::

::: check chk:cpty-examples
1. Is the channel with the rows $(\frac12, \frac14, \frac14)$ and $(\frac14, \frac14, \frac12)$ symmetric? Find its capacity.
2. A channel has rows that are permutations of each other. Is it symmetric?
3. The output of a channel with inputs in $\{0, 1\}$ is $Y = X \cdot Z$ with an independent fair bit $Z$. What is its capacity?
:::
