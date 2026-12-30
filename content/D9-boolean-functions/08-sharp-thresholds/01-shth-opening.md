---
title: How fast a property appears
---

Take the random graph $G(n, p)$ of @def:gnp-model on $n = 100$ vertices. Each of the $\binom{100}{2} = 4950$ pairs of vertices is an edge with probability $p$, independently of the other pairs. Two properties of the graph grow more likely as $p$ grows: the graph contains a triangle, and the graph is connected. We ask how fast each of them appears.

A program answers this by experiment. It gives each pair a number $U$, uniform in $[0, 1]$, and takes the pairs with $U \le p$ as the edges. For each $p$ this is $G(n, p)$, and the graph grows when $p$ grows, as in @prop:gnp-monotone-coupling. So each sample has a least $p$ at which it contains a triangle, and a least $p$ at which it is connected. The program drew $1000$ samples for each $n$ and sorted these values.

For $n = 100$ the median of the first value is $1.62/n$. A tenth of the samples hold a triangle before $0.87/n$, and nine tenths before $2.47/n$. So the probability climbs from $0.1$ to $0.9$ on an interval as long as the median: the quotient of the two lengths is $0.99$. For connectivity the median is $(\ln n + 0.34)/n$, and the quotient is $0.62$. For $n = 20$, $100$ and $500$ the quotients are $1.07$, $0.99$ and $0.94$ for the triangle, and $0.83$, $0.62$ and $0.45$ for connectivity. @fig:shth-curves shows the six curves, with $p$ divided by the median.

As $n$ grows, the curves of the triangle tend to one curve, and in @sec:shth-coarse we prove that the quotient tends to $0.958$. The curves of connectivity grow steeper, and their quotient behaves like $3.08/\ln n$ for large $n$. This chapter asks which properties behave like the second one, and why.

## Biased bits and up-sets

The graph has one bit for each pair: $1$ for an edge and $0$ for a pair that is not an edge. So we work on the cube $\{0, 1\}^n$, where each bit is $1$ with probability $p$. We identify a point $x$ with the set $\{ i : x_i = 1 \}$ of its ones. Then the measure on $\{0, 1\}^n$ is the product measure $\mu_p$ of @eq:corr-product with all $p_i = p$, and

$$ \mu_p(A) = \sum_{x \in A} p^{\lvert x \rvert} (1 - p)^{n - \lvert x \rvert} \qquad \text{for } A \subseteq \{0, 1\}^n , $$

where $\lvert x \rvert$ is the number of ones in $x$. For $p = 0$ the measure puts all its mass on the point $0 = (0, \dots, 0)$, and for $p = 1$ on the point $1 = (1, \dots, 1)$. We write $x \le y$ when $x_i \le y_i$ for each $i$. A set $A$ is an [[up-set|up-set]] if $x \in A$ and $x \le y$ give $y \in A$. In the language of sets this is @def:corr-up-set. A graph property that edges cannot destroy, such as "contains a triangle" or "is connected", is an up-set on the cube of the $\binom{n}{2}$ pairs (@def:gnp-monotone).

An up-set $A$ is *nontrivial* if $A \ne \emptyset$ and $A \ne \{0, 1\}^n$. Then $1 \in A$, since $A$ has a point $x$ and $x \le 1$. Also $0 \notin A$, since some $y$ is not in $A$ and $0 \le y$. So $\mu_0(A) = 0$ and $\mu_1(A) = 1$. Chapter 12 of D4 proves that $p \mapsto \mu_p(A)$ is a polynomial that is strictly increasing on $[0, 1]$, by a coupling (@sec:kkc-opening). Hence it takes each value $t \in [0, 1]$ at exactly one point. This gives the critical probability of @def:kkc-critical and the following points.

::: definition def:shth-window (The points $p_t$ and the window) {lean="none: planned for Math3/D9/Ch08Threshold.lean, which is not written yet"}
Let $A \subseteq \{0, 1\}^n$ be a nontrivial up-set. For $0 < t < 1$ let $p_t(A)$ be the unique $p \in (0, 1)$ with $\mu_p(A) = t$. The *critical probability* is $p_c(A) = p_{1/2}(A)$, and we put $\lambda_c(A) = \min(p_c(A), 1 - p_c(A))$. For $0 < \varepsilon < \frac{1}{2}$, the *window* of $A$ is

$$ W_A(\varepsilon) = p_{1 - \varepsilon}(A) - p_\varepsilon(A) . $$
:::

When the set is clear we write $p_t$, $p_c$, $\lambda_c$ and $W(\varepsilon)$. Since $\mu_p(A)$ increases, $p_\varepsilon < p_c < p_{1 - \varepsilon}$, and $W(\varepsilon) > 0$. The value $\varepsilon = 0.1$ is the one of the experiment. @fig:shth-window shows the three points for one up-set on $16$ bits.

::: figure fig:shth-window {fig=d9-shth-window width=0.85}
The probability $\mu_p(A)$ for the up-set $A$ of the points of $\{0, 1\}^{16}$ that have $4$ consecutive ones on a circle. Bit $16$ is next to bit $1$. The set has $29217$ points. The dotted lines mark the levels $0.1$, $0.5$ and $0.9$. They meet the curve at $p_{0.1} = 0.3103$, $p_c = 0.5228$ and $p_{0.9} = 0.7209$, so $W(0.1) = 0.4106$.
:::

::: example ex:shth-dictator-or (A dictator and the OR)
Let $A = \{ x : x_1 = 1 \}$, the dictator. Then $\mu_p(A) = p$, so $p_t = t$, $p_c = \frac{1}{2}$ and $W(\varepsilon) = 1 - 2\varepsilon$. This holds for each $n \ge 1$, and the window does not shrink.

Let $A = \{ x : x \ne 0 \}$, the OR of the $n$ bits. Then $\mu_p(A) = 1 - (1 - p)^n$, and $\mu_p(A) = t$ gives $p_t = 1 - (1 - t)^{1/n}$. So $p_c = 1 - 2^{-1/n}$ and $W(\varepsilon) = (1 - \varepsilon)^{1/n} - \varepsilon^{1/n}$. With $a^{1/n} = e^{(\ln a)/n} = 1 + (\ln a)/n + O(1/n^2)$ we get

$$ n p_c \to \ln 2 , \qquad n W(\varepsilon) \to \ln \frac{1 - \varepsilon}{\varepsilon} , \qquad \frac{W(\varepsilon)}{p_c} \to \frac{1}{\ln 2} \ln \frac{1 - \varepsilon}{\varepsilon} . $$

The window tends to $0$, but $p_c$ tends to $0$ as fast. For $\varepsilon = 0.1$ the last limit is $3.17$.
:::

The OR shows how to measure a window. Its length by itself says little, since $p_c$ itself can be small. So we compare $W(\varepsilon)$ with $\lambda_c$. When $p_c \le \frac{1}{2}$, as in most graph properties, $\lambda_c = p_c$. With this measure the OR is not sharp, and neither is the triangle. In @sec:shth-friedgut-kalai we make the words *sharp* and *coarse* exact for sequences of up-sets.

## The plan of the chapter

@sec:shth-basis builds the Fourier basis of the cube with biased bits. @sec:shth-russo proves the formula of Margulis and Russo: the derivative of $\mu_p(A)$ is the expected number of coordinates whose change moves $x$ into or out of $A$. @sec:shth-kkl proves the theorem of Kahn, Kalai and Linial for biased bits, with the hypercontractive bound of Chapter 6 (@prop:hypc-biased-noise). @sec:shth-friedgut-kalai joins the two results. If all coordinates play the same part for $A$, then $W_A(\varepsilon)/\lambda_c$ is at most a constant times $\ln(1/\varepsilon) \ln(1/\lambda_c)/\ln n$. So such an up-set has a sharp threshold if its critical probability is not too small.

This bound does not decide between the triangle and connectivity. @sec:shth-coarse does, and states what is known about the cause: a coarse threshold comes from local structure, such as one small subgraph. @sec:shth-known names what is proved since and what is open.

::: check chk:shth-opening

1. Let $A = \{ x \in \{0, 1\}^n : x_1 = x_2 = 1 \}$ with $n \ge 2$. Find $p_t$, $p_c$ and $W(0.1)$.
2. Why is $\mu_p(A) = 0$ for all $p$ when $A = \emptyset$, and why does @def:shth-window need $A$ nontrivial?
3. For the OR of $n$ bits, compute $p_c$ and $W(0.1)/p_c$ for $n = 10$, and compare with the limit $3.17$.
:::
