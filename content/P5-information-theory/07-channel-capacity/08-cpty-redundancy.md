---
title: The price for not knowing the source is a capacity
---

A coder has to store one word $x$ from a finite set $\mathcal{X}$. The word comes from one of finitely many sources, and the coder knows the list of the sources but not which of them is at work. By Chapter 5 a code is a law $q$ on $\mathcal{X}$, up to about two bits for the whole word: the word $x$ costs about $\log \frac1{q(x)}$ bits.

Let $p_\theta$ for $\theta$ in a finite set $\Theta$ be the laws of the sources. If the source $\theta$ is at work, the mean cost is $H(p_\theta) + D(p_\theta \,\Vert\, q)$ by @eq:mutu-cross. The divergence is the extra price for the wrong law, and we call it the *redundancy* of $q$ for $p_\theta$. The coder wants one law $q$ that is good for each source. So the price for not knowing the source is
$$ R(\Theta) = \min_{q} \max_{\theta \in \Theta} D(p_\theta \,\Vert\, q) . $$ {#eq:cpty-price}

Compare this with @eq:cpty-minimax. The laws $p_\theta$ are the rows of a matrix with a row for each source. They form a channel from $\Theta$ to $\mathcal{X}$: the input is the name of the source, and the output is the word. Nobody sends anything through this channel. But the formula is the same.

::: theorem thm:cpty-redundancy (Redundancy-capacity theorem) {lean="none: not in Mathlib"}
Let $(p_\theta)_{\theta \in \Theta}$ be a finite family of laws on a finite set $\mathcal{X}$. The minimum in @eq:cpty-price exists, and $R(\Theta)$ is the capacity of the channel $\theta \mapsto p_\theta$. If $w$ is a best input law of this channel, then the mixture
$$ q^* = \sum_{\theta} w(\theta) \, p_\theta $$
is the only law that reaches the minimum. Each source with $w(\theta) > 0$ has the redundancy $D(p_\theta \,\Vert\, q^*) = R(\Theta)$.
:::

::: proof
The first claims are @cor:cpty-minimax for this channel, since $q^*$ is the output law of $w$. The last one is @thm:cpty-kkt.
:::

This is the **redundancy-capacity theorem** for finite families. It says how to hedge. Mix the sources with the weights $w$, and code as if the mixture were the true source. The weights are not a belief about the sources. They are chosen so that no source costs more than the others, and a source that is cheap anyway gets the weight 0.

The theorem also bounds the price. By @thm:cpty-exists, $R(\Theta) \le \log |\Theta|$. This is the cost of a plan that everybody finds: name the source first, and then use its own code. The capacity says how much of $\log |\Theta|$ a good coder saves. If the words of two sources can hardly be told apart, the name of the source is hardly needed.

## Two coins

Let the word be the result of $n$ tosses of a coin that shows 1 with the chance 0.4 or 0.6. For $n = 1$ the channel $\theta \mapsto p_\theta$ is the binary symmetric channel with the noise 0.4, and the price is $1 - h(0.4) = 0.029$ bits. For large $n$ the word shows which coin it was, and we expect the price of naming the coin, 1 bit.

::: proposition prop:cpty-two-coins (Two sources with independent letters) {lean="none: not in Mathlib"}
Let $p \ne q$ be laws on a finite set, and let $R_n$ be the price @eq:cpty-price for the two sources $p^n$ and $q^n$. Let $\varrho = \sum_x \sqrt{p(x) q(x)}$. Then $\varrho < 1$ and
$$ 1 - \frac{3}{\sqrt2 \, \ln 2} \, \varrho^n \le R_n \le 1 \qquad \text{for each } n \ge 1 . $$ {#eq:cpty-two-sources}
:::

::: proof
The upper bound is $\log 2$. For each letter $\sqrt{p(x) q(x)} \le \frac12 (p(x) + q(x))$, with equality only if $p(x) = q(x)$. The laws are different, so the sum over $x$ gives $\varrho < 1$.

For the lower bound give each source the weight $\frac12$. Let $\theta$ be the source and $X^n$ the word. By @thm:cpty-redundancy, $R_n \ge I(\theta; X^n) = 1 - H(\theta \mid X^n)$. The word $x$ has the probability $m(x) = \frac12 (p^n(x) + q^n(x))$. Given a word with $m(x) > 0$, the first source has the chance $u = \frac{p^n(x)}{2 m(x)}$, and the entropy of $\theta$ is $h(u)$.

We need a bound for $h$. Let $v = \min(u, 1 - u)$. By @eq:entr-small, $v \ln \frac1v \le 2 \sqrt v$. And $\ln s \le s - 1$ with $s = \frac1{1 - v}$ gives $(1 - v) \ln \frac1{1 - v} \le v \le \sqrt v$. Since $\max(u, 1 - u) \ge \frac12$, we have $v \le 2 u (1 - u)$. Together
$$ h(u) \le \frac{3 \sqrt v}{\ln 2} \le \frac{3 \sqrt2}{\ln 2} \sqrt{u (1 - u)} = \frac{3 \sqrt2}{\ln 2} \cdot \frac{\sqrt{p^n(x) q^n(x)}}{2 m(x)} . $$
Multiply by $m(x)$ and add over all words. The sum of $\sqrt{p^n(x) q^n(x)}$ over all words is $\varrho^n$, because it is a product of $n$ sums over one letter. So $H(\theta \mid X^n) \le \frac{3 \sqrt2}{2 \ln 2} \varrho^n = \frac3{\sqrt2 \ln 2} \varrho^n$.
:::

For the coins 0.4 and 0.6 we have $\varrho = 2 \sqrt{0.24} = 0.980$. The exact prices are 0.029 bits for $n = 1$, 0.247 for $n = 10$, 0.729 for $n = 50$ and 0.917 for $n = 100$. @fig:cpty-redundancy shows them.

::: figure fig:cpty-redundancy {fig=p5-cpty-redundancy width=0.8}
The price for not knowing which of two coins was tossed $n$ times. Upper curve: coins with the chances 0.4 and 0.6. Lower curve: 0.5 and 0.6. Both prices stay below 1 bit.
:::

For the coins 0.4 and 0.6 the best weights are equal. The channel does not change if we exchange the two coins and also exchange 0 and 1 in all words. So $I$ has the same value for the weights $(w, 1 - w)$ and $(1 - w, w)$, and by @thm:mutu-concave-convex the weights $(\frac12, \frac12)$ are at least as good as both. For the coins 0.5 and 0.6 there is no such symmetry, and the prices in the figure are found by computer.

Two coins cost at most 1 bit, for texts of any length. In @sec:lziv-redundancy the coder did not know the chance at all, so $\theta$ could be any number in $[0, 1]$. Chapter 6 proves that the price then grows with $n$ without a bound, about like $\frac12 \log n$. A longer word can tell more values of $\theta$ apart.

::: check chk:cpty-redundancy
1. The sources are $p_1 = (1, 0, 0)$, $p_2 = (0, 1, 0)$ and $p_3 = (0, 0, 1)$. Find $R(\Theta)$ and the best $q$.
2. Add a fourth source $p_4 = (\frac13, \frac13, \frac13)$ to these three. What changes?
3. A coder uses the mixture with equal weights for a family of $k$ sources. Show that no source has a redundancy above $\log k$.
:::
