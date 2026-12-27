---
title: One sender and two receivers
---

Now turn the arrows around. One transmitter sends, and two receivers listen to the same signal. A near receiver hears it well, a far one badly. Each of them waits for its own message. How much can the sender tell both of them at once?

::: definition def:mbch-broadcast (Broadcast channel) {lean="none: not in Mathlib"}
A discrete memoryless **broadcast channel** is a table $W(y, z \mid x) \ge 0$ with $\sum_{y, z} W(y, z \mid x) = 1$ for each $x \in \mathcal{X}$. Given an input word $x^n$, the pairs $(Y_i, Z_i)$ are independent, and $(Y_i, Z_i)$ has the law $W(\cdot \mid x_i)$. The receiver 1 sees $Y^n$, and the receiver 2 sees $Z^n$.

An $(n, M_1, M_2)$ code has a word $x^n(m_1, m_2)$ for each pair of messages, a decoder that makes $\hat m_1$ from $Y^n$, and a decoder that makes $\hat m_2$ from $Z^n$. A decoder may give up with the value 0. The messages are independent and uniform, and the average error is $e = \mathbb{P}(\hat m_1 \ne m_1 \text{ or } \hat m_2 \ne m_2)$. Achievable pairs and the *capacity region* are defined as in @def:mbch-mac.
:::

Here the sender knows both messages, so the word may depend on both. The receivers do not talk to each other. As before, any code gives time sharing: if two pairs are achievable, then each mean of them lies in the region. So the region is convex.

::: example ex:mbch-same-receiver (Two equal receivers)
Let $Z = Y$, and let $C$ be the capacity of the channel to $Y$. Each receiver could use the decoder of the other one. So both messages can be read from $Y^n$ with the error $e$, and the pair is a code for one receiver with $M_1 M_2$ messages. Add a second sender with one letter only. Then @thm:mbch-mac-converse gives $R_1 + R_2 \le C$ for each achievable pair. Turns reach each pair with $R_1 + R_2 < C$, and the region is a triangle.
:::

In general let $C_1$ and $C_2$ be the capacities of the two channels to $Y$ and to $Z$. Turns give all pairs below the line from $(C_1, 0)$ to $(0, C_2)$. We shall see that more is possible for two binary symmetric channels with different noise. For two erasure channels it is not (@exr:mbch-erasure-receivers).

## Only the two marginals count

::: proposition prop:mbch-marginals (The joint noise does not matter) {lean="none: not in Mathlib"}
Let $W$ and $W'$ be two broadcast channels with the same marginals, $\sum_z W(y, z \mid x) = \sum_z W'(y, z \mid x)$ and $\sum_y W(y, z \mid x) = \sum_y W'(y, z \mid x)$ for all $x, y, z$. Then they have the same capacity region.
:::

::: proof
Use one code for both channels. Let $e_1 = \mathbb{P}(\hat m_1 \ne m_1)$ and $e_2 = \mathbb{P}(\hat m_2 \ne m_2)$. The number $e_1$ depends only on the law of $Y^n$ for each input word. This law is the product of the laws $\sum_z W(y_i, z \mid x_i)$, so $e_1$ is the same for $W$ and $W'$. The same holds for $e_2$. And
$$ \max(e_1, e_2) \le e \le e_1 + e_2 $$ {#eq:mbch-two-errors}
by the union bound. So $e$ goes to 0 for one channel exactly if it does for the other one.
:::

## When one receiver is a noisy copy of the other

::: definition def:mbch-degraded (Degraded broadcast channel) {lean="none: not in Mathlib"}
A broadcast channel is *physically degraded* if there is a channel $V(z \mid y)$ with
$$ W(y, z \mid x) = W_1(y \mid x) \, V(z \mid y) \qquad \text{for all } x, y, z , $$ {#eq:mbch-physically}
where $W_1$ is the marginal of $Y$. It is a **degraded broadcast channel** if its marginals $W_1$ and $W_2$ satisfy the weaker condition
$$ W_2(z \mid x) = \sum_y W_1(y \mid x) \, V(z \mid y) \qquad \text{for all } x, z $$ {#eq:mbch-degraded}
for some channel $V$. The receiver 1 is then called the *strong* one and the receiver 2 the *weak* one.
:::

Many books call the second notion "stochastically degraded". In a physically degraded channel $X \to Y \to Z$ is a Markov triple for each law of $X$. The far receiver gets a copy of what the near one gets, with extra noise. In a degraded channel this is only true for the chances: the true noises can be of any joint kind. By @prop:mbch-marginals the region does not see the difference. So for each degraded channel we may and shall assume that it is physically degraded. @fig:mbch-broadcast shows the step.

::: figure fig:mbch-broadcast {fig=p5-mbch-broadcast width=1.0 panels=2}
Left: a broadcast channel with one sender and two receivers. Right: the physically degraded channel with the same marginals. The weak output $Z$ is made from $Y$ by a second channel $V$.
:::

::: example ex:mbch-two-bsc (Two binary symmetric channels)
Let the channels to $Y$ and $Z$ be binary symmetric with the noises $p_1$ and $p_2$, where $0 \le p_1 < p_2 < \frac12$. Two such channels in a row with the noises $p_1$ and $q$ act as one with the noise $p_1 * q$. By @eq:mutu-star the equation $p_1 * q = p_2$ means $(1 - 2 p_1)(1 - 2q) = 1 - 2 p_2$. Its solution
$$ q = \frac{p_2 - p_1}{1 - 2 p_1} $$ {#eq:mbch-extra-noise}
lies in $(0, \frac12)$. So the pair is degraded. For $p_1 = 0.05$ and $p_2 = 0.2$ the extra noise is $q = \frac16$.

In reality the two noises may be independent, or even equal at many places. The region is the same for all of these cases.
:::

::: example ex:mbch-not-degraded (Two receivers that hear different things)
Let the input be a pair of bits $x = (x', x'')$. The receiver 1 sees $x'$ and the receiver 2 sees $x''$, without noise. No receiver is a noisy copy of the other one. The region is the full square $0 \le R_1, R_2 \le 1$.
:::

::: check chk:mbch-broadcast
1. Why is $e \le e_1 + e_2$? How much smaller than the sum can $e$ be?
2. Let $Z = Y$. Is the channel physically degraded? What is $V$?
3. The channels to $Y$ and $Z$ are binary symmetric with $p_1 = 0.1$ and $p_2 = 0.26$. Find $q$.
4. In @ex:mbch-not-degraded, why does @eq:mbch-degraded fail for each $V$?
:::
