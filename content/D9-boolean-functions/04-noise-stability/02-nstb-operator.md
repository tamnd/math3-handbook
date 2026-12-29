---
title: The noise operator
---

A noisy copy of a point keeps each coordinate with some probability and changes its sign otherwise. We describe the copy by the correlation of a coordinate and its copy. A correlation $\rho = 1$ is a perfect copy, $\rho = 0$ is a new independent point, and $\rho = -1$ is the point $-x$.

::: definition def:nstb-correlated (Correlated pair) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
Let $n \ge 0$ and $-1 \le \rho \le 1$. A pair $(x, y)$ of random points of $\{-1, 1\}^n$ is a **correlated pair** with the correlation $\rho$, or a $\rho$-correlated pair, under two conditions. The $n$ pairs $(x_1, y_1), \dots, (x_n, y_n)$ are independent, and each has the law
$$ \Pr[x_i = a, \ y_i = b] = \frac{1 + \rho a b}{4} \qquad (a, b \in \{-1, 1\}) . $$ {#eq:nstb-correlated}
:::

Sum @eq:nstb-correlated over $b$: each $x_i$ is $1$ or $-1$ with probability $\frac{1}{2}$. So $x$ is uniform on the cube, and in the same way $y$ is uniform. The law is symmetric in $x$ and $y$, and $\mathbb{E}[x_i y_i] = \frac{1 + \rho}{4} \cdot 2 - \frac{1 - \rho}{4} \cdot 2 = \rho$. Given $x_i = a$, the copy $y_i$ is $a$ with probability $\frac{1 + \rho}{2}$ and $-a$ with probability $\frac{1 - \rho}{2}$.

This gives a recipe for the pair. Choose $x$ uniform. Then, independently for each $i$, change the sign of $x_i$ with probability $\delta = \frac{1 - \rho}{2}$. The result is $y$. For a fixed point $x$, the same recipe gives a random point $y$ that we call a $\rho$-correlated copy of $x$. The machine of @sec:nstb-opening has $\delta = \frac{1}{10}$ and $\rho = 0.8$.

::: definition def:nstb-noise-operator (Noise operator, noise stability and noise sensitivity) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
Let $f \colon \{-1, 1\}^n \to \mathbb{R}$ and $-1 \le \rho \le 1$.

1. The **noise operator** $T_\rho$ maps $f$ to the function $T_\rho f(x) = \mathbb{E}[f(y)]$, where $y$ is a $\rho$-correlated copy of $x$.
2. The **noise stability** of $f$ at $\rho$ is $\operatorname{Stab}_\rho[f] = \mathbb{E}[f(x) f(y)]$, where $(x, y)$ is a $\rho$-correlated pair.
3. Let $f$ be Boolean and $0 \le \delta \le 1$. The **noise sensitivity** of $f$ at $\delta$ is $\operatorname{NS}_\delta[f] = \Pr[f(x) \ne f(y)]$, where $(x, y)$ is a $(1 - 2\delta)$-correlated pair.
:::

So $\operatorname{NS}_\delta[f]$ is the probability that noise of rate $\delta$ changes the value of $f$. The three numbers of @sec:nstb-opening are $\operatorname{NS}_{1/10}$ of three functions. The value $T_\rho f(x)$ is a mean of values of $f$, so it lies between the least and the largest value of $f$. In this chapter a formula with $\delta$ has the flip probability, and a formula with $\rho$ has the correlation. The two are tied by $\rho = 1 - 2\delta$.

::: proposition prop:nstb-noise-operator (The noise operator on the Fourier expansion) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
Let $-1 \le \rho, \sigma \le 1$, and let $f \colon \{-1, 1\}^n \to \mathbb{R}$. Here $0^0 = 1$.

1. $T_\rho \chi_S = \rho^{|S|} \chi_S$ for each $S \subseteq [n]$, and
$$ T_\rho f = \sum_{S \subseteq [n]} \rho^{|S|} \hat{f}(S) \, \chi_S . $$ {#eq:nstb-noise-operator}
2. $T_\rho T_\sigma f = T_{\rho \sigma} f$.
:::

::: proof
Fix $x$, and let $y$ be a $\rho$-correlated copy of $x$. The coordinate $y_i$ is $x_i$ with probability $\frac{1 + \rho}{2}$ and $-x_i$ otherwise, so $\mathbb{E}[y_i] = \rho x_i$. The coordinates $y_i$ are independent. So the mean of the product $\chi_S(y) = \prod_{i \in S} y_i$ is the product of the means:
$$ T_\rho \chi_S(x) = \prod_{i \in S} \mathbb{E}[y_i] = \prod_{i \in S} \rho x_i = \rho^{|S|} \chi_S(x) . $$
The map $f \mapsto T_\rho f$ is linear, since the mean is linear. Apply it to the expansion $f = \sum_S \hat{f}(S) \chi_S$ of @thm:wcub-expansion. This gives @eq:nstb-noise-operator.

For part 2, part 1 gives $T_\sigma f = \sum_S \sigma^{|S|} \hat{f}(S) \chi_S$. So the coefficient of $T_\sigma f$ at $S$ is $\sigma^{|S|} \hat{f}(S)$. Apply part 1 to $T_\sigma f$: the coefficient of $T_\rho T_\sigma f$ at $S$ is $\rho^{|S|} \sigma^{|S|} \hat{f}(S) = (\rho \sigma)^{|S|} \hat{f}(S)$. This is the coefficient of $T_{\rho \sigma} f$.
:::

So $T_\rho$ multiplies the part of level $k$ by $\rho^k$. For $0 < \rho < 1$ the high levels shrink most. The operator $T_1$ is the identity, and $T_0 f$ is the constant $\hat{f}(\emptyset) = \mathbb{E}[f]$, since $0^0 = 1$ and $0^k = 0$ for $k \ge 1$. Part 2 says that two rounds of noise with the correlations $\rho$ and $\sigma$ make one round with the correlation $\rho \sigma$.

::: proposition prop:nstb-stability (Noise stability from the weights) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
Let $-1 \le \rho \le 1$, let $f, g \colon \{-1, 1\}^n \to \mathbb{R}$, and let $(x, y)$ be a $\rho$-correlated pair.

1. $\mathbb{E}[f(x) g(y)] = \langle f, T_\rho g \rangle = \sum_S \rho^{|S|} \hat{f}(S) \hat{g}(S)$. In particular
$$ \operatorname{Stab}_\rho[f] = \sum_{S \subseteq [n]} \rho^{|S|} \hat{f}(S)^2 = \sum_{k=0}^{n} \rho^k \, W^k[f] . $$ {#eq:nstb-stability}
2. If $f$ is Boolean and $0 \le \delta \le 1$, then
$$ \operatorname{NS}_\delta[f] = \frac{1}{2} - \frac{1}{2} \operatorname{Stab}_{1 - 2\delta}[f] = \frac{1}{2} \sum_{k=0}^{n} \big( 1 - (1 - 2\delta)^k \big) W^k[f] . $$ {#eq:nstb-sensitivity}
3. Let $f$ be Boolean with $\mathbb{E}[f] = 0$, and let $0 < \rho \le 1$. Then $\operatorname{Stab}_\rho[f] \le \rho$. For $\rho < 1$, equality holds exactly when $f$ is a dictator $x_i$ or its negation $-x_i$.
:::

Part 3 uses a small lemma.

::: lemma lem:nstb-degree-one (All weight at level 1) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
If $f$ is Boolean and $W^1[f] = 1$, then $f = x_i$ or $f = -x_i$ for one $i$.
:::

::: proof
By Parseval's identity (@thm:wcub-parseval) the weights of $f$ have the sum $\mathbb{E}[f^2] = 1$. So all weight is at level 1, and $f = \sum_i a_i x_i$ with $a_i = \hat{f}(\{i\})$. Fix $i$ and $x$. Then $f(x) - f(x^{\oplus i}) = 2 a_i x_i$. The left side is $-2$, $0$ or $2$, because $f$ takes the values $\pm 1$. So $a_i \in \{-1, 0, 1\}$. Since $\sum_i a_i^2 = W^1[f] = 1$, exactly one $a_i$ is $\pm 1$, and the others are $0$.
:::

Now we prove @prop:nstb-stability.

::: proof
*Part 1.* Given $x$, the point $y$ is a $\rho$-correlated copy of $x$, by the remark after @def:nstb-correlated. So the mean of $g(y)$ given $x$ is $T_\rho g(x)$. Then $\mathbb{E}[f(x) g(y)] = \mathbb{E}[f(x) \, T_\rho g(x)] = \langle f, T_\rho g \rangle$. By @prop:nstb-noise-operator the coefficient of $T_\rho g$ at $S$ is $\rho^{|S|} \hat{g}(S)$. Plancherel's identity (@thm:wcub-parseval) gives the sum. With $g = f$, group the sets $S$ by their size $k$. The sum of $\hat{f}(S)^2$ over $|S| = k$ is $W^k[f]$ (@def:wcub-weight).

*Part 2.* For values $\pm 1$, $f(x) f(y) = 1$ when $f(x) = f(y)$ and $-1$ otherwise. So $f(x) f(y) = 1 - 2 \cdot \mathbf{1}[f(x) \ne f(y)]$. Take the mean with $\rho = 1 - 2\delta$: $\operatorname{Stab}_{1 - 2\delta}[f] = 1 - 2 \operatorname{NS}_\delta[f]$. For the second form, write $1 = \sum_k W^k[f]$ by Parseval's identity and use @eq:nstb-stability.

*Part 3.* Since $\mathbb{E}[f] = 0$, the weight $W^0[f] = \hat{f}(\emptyset)^2$ is $0$. For $k \ge 1$ and $0 < \rho \le 1$, $\rho^k \le \rho$. So $\operatorname{Stab}_\rho[f] \le \rho \sum_{k \ge 1} W^k[f] = \rho$. Let $\rho < 1$. Then $\rho^k < \rho$ for $k \ge 2$, and equality needs $W^k[f] = 0$ for all $k \ge 2$. Then $W^1[f] = 1$, and @lem:nstb-degree-one gives $f = \pm x_i$. Conversely, $\pm x_i$ has all its weight at level 1, and its noise stability is $\rho$.
:::

For a function with the values $0$ and $1$ part 2 is false, as the pitfall below shows. Part 3 says that, among the rules that are fair to the two candidates, the dictator changes its result least often under noise with $\rho > 0$. But the dictator gives all power to one voter. Chapter 10 proves that among fair rules in which every voter has a small influence, the majority is the most stable, up to a small error.

::: example ex:nstb-majority-three (The majority of three)
By @prop:wcub-majority, $\mathrm{Maj}_3 = \frac{1}{2}(x_1 + x_2 + x_3) - \frac{1}{2} x_1 x_2 x_3$. So
$$ \begin{aligned} T_\rho \mathrm{Maj}_3 &= \frac{\rho}{2}(x_1 + x_2 + x_3) - \frac{\rho^3}{2} x_1 x_2 x_3 , \\ \operatorname{Stab}_\rho[\mathrm{Maj}_3] &= \frac{3}{4} \rho + \frac{1}{4} \rho^3 . \end{aligned} $$
At $x = (1, 1, 1)$ and $\rho = 0.8$, $T_\rho \mathrm{Maj}_3(x) = \frac{1}{2}(2.4 - 0.512) = 0.944$. Check it directly: the majority of the copy is $-1$ when at least two of the three signs change. This has probability $3 \cdot 0.1^2 \cdot 0.9 + 0.1^3 = 0.028$, and $1 - 2 \cdot 0.028 = 0.944$. With $\delta = 0.1$, @eq:nstb-sensitivity gives $\operatorname{NS}_{0.1}[\mathrm{Maj}_3] = \frac{1}{2}(1 - 0.728) = 0.136 = \frac{17}{125}$.
:::

::: pitfall pit:nstb-zero-one (Values 0 and 1)
Let $g = (1 - x_1)/2$, the dictator with the values $0$ and $1$. Then $\mathbb{E}[g(x) g(y)] = \Pr[x_1 = y_1 = -1] = \frac{1 + \rho}{4}$. At $\rho = 1$ this is $\frac{1}{2}$, and $\frac{1}{2}(1 - \frac{1}{2}) = \frac{1}{4}$ is not $\Pr[g(x) \ne g(y)] = 0$. Part 2 of @prop:nstb-stability needs the values $\pm 1$. For $0$ and $1$, use $\Pr[g(x) \ne g(y)] = \mathbb{E}[(g(x) - g(y))^2]$ instead.
:::

::: check chk:nstb-operator

1. Find $T_\rho (x_1 x_2)$, and its value at $\rho = 0$.
2. Show that $\operatorname{Stab}_{-1}[f] = \mathbb{E}[f(x) f(-x)]$. What is it for a Boolean $f$ with $f(-x) = -f(x)$?
3. Is $T_{0.8} \mathrm{Maj}_3$ a Boolean function?
:::
