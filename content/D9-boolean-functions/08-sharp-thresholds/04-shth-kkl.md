---
title: Influences on the biased cube
---

Take the OR of $n$ bits at its critical probability $p_c = 1 - 2^{-1/n}$. Coordinate $i$ is a pivotal coordinate exactly when all other bits are $0$, so $\operatorname{Inf}_i^{(p_c)} = 2^{-(n - 1)/n}$, a little more than $\frac{1}{2}$. Then $p_c (1 - p_c) \mathbf{I}^{(p_c)} \approx (\ln 2/n)(n/2) \approx 0.35$, while $\mu(1 - \mu) = \frac{1}{4}$. So the inequality of Poincaré is close to an equality, although all $n$ coordinates play the same part. For fair bits, Chapter 7 proves that such symmetry forces a total influence of order at least $\ln n$ when the variance is constant (@cor:kkln-transitive). This section proves the form for biased bits: the factor $\ln n$ becomes $\ln n/\ln(1/p)$. For the OR at $p_c$ this is about $1$, and the bound has the right order.

## Symmetry

A permutation $\pi$ of $[n]$ acts on points by $(x \circ \pi)_k = x_{\pi(k)}$, as in Chapter 7. A set $A \subseteq \{0, 1\}^n$ is *transitive* if for all $i, j \in [n]$ there is a permutation $\pi$ with $\pi(j) = i$ and with $x \circ \pi \in A$ exactly when $x \in A$, for all $x$. The permutations that keep $A$ form a group, and the condition says that this group can move each coordinate to each other one. The OR, the majority and the up-set of @fig:shth-window are transitive. A dictator on $n \ge 2$ bits is not.

::: lemma lem:shth-equal (Equal influences) {lean="none: planned for Math3/D9/Ch08Threshold.lean, which is not written yet"}
Let $A \subseteq \{0, 1\}^n$ be transitive and $0 \le p \le 1$. Then $\operatorname{Inf}_i^{(p)}[A] = \operatorname{Inf}_j^{(p)}[A]$ for all $i, j$, so each one is $\mathbf{I}^{(p)}[A]/n$.
:::

::: proof
Take $\pi$ with $\pi(j) = i$ that keeps $A$, and let $y = x \circ \pi$. Then $x^{i \to b} \circ \pi = y^{j \to b}$ for $b = 0, 1$, since the coordinate $j$ of $x \circ \pi$ is $x_{\pi(j)} = x_i$. So $x^{i \to b} \in A$ exactly when $y^{j \to b} \in A$, and $i$ is a pivotal coordinate at $x$ exactly when $j$ is a pivotal coordinate at $y$. If $x \sim \mu_p$, then $y \sim \mu_p$, since $y$ has the same coordinates in another order. Hence the two probabilities are equal.
:::

## The theorem

Let $\lambda = \min(p, 1 - p)$, the smaller of the two probabilities of a bit. The theorem uses the hypercontractive bound of Chapter 6 for biased bits, with $\rho = \lambda^{1/4}/2$.

::: theorem thm:shth-kkl (Kahn, Kalai and Linial for biased bits) {lean="none: planned for Math3/D9/Ch08Threshold.lean, which is not written yet"}
Let $n \ge 1$, $0 < p < 1$, $\lambda = \min(p, 1 - p)$ and $L = \ln(1/\lambda)$. Let $A \subseteq \{0, 1\}^n$ be transitive, and write $\mu = \mu_p(A)$.

1. Then
$$ p(1 - p) \, \mathbf{I}^{(p)}[A] \ge \frac{\ln n}{40 L} \, \mu (1 - \mu) . $$ {#eq:shth-kkl}
2. If $A$ is an up-set and $p \le \frac{1}{2}$, then
$$ \frac{d}{dp} \mu_p(A) \ge \frac{\ln n}{40 \, p \ln(1/p)} \, \mu (1 - \mu) . $$
:::

::: proof
*Plan.* We bound the Fourier weight of $f = 1_A$ at the low levels by hypercontractivity, and the weight at the high levels by the total influence. If the total influence were small, the two bounds together would fall below the variance $\mu(1 - \mu)$.

*Setting.* Let $\sigma^2 = p(1 - p)$, $V = \mu(1 - \mu)$, $I = \mathbf{I}^{(p)}[A]$, $\delta_i = \operatorname{Inf}_i^{(p)}[A]$ and $K = \ln n/(40 L)$. Let $\hat{f}(S)$ be the $p$-biased coefficients. We must show $\sigma^2 I \ge K V$. Note that $\lambda \le \frac{1}{2}$, so $L \ge \ln 2$, and that $V \le \frac{1}{4}$.

*Case $K \le 1$.* The inequality of Poincaré (@cor:shth-influence-fourier) gives $\sigma^2 I \ge V \ge K V$. This covers $n = 1$, where $K = 0$.

*Case $K > 1$.* Then $\ln n > 40 L \ge 40 \ln 2$. Suppose that $\sigma^2 I < K V$. Then $V > 0$.

Step 1: one coordinate. The variables $X_j = \varphi(x_j)$ are independent, with mean $0$ and variance $1$, and each takes two values, with probabilities $p$ and $1 - p$, each at least $\lambda$. Fix $i$, and let $g_i$ be as in part 3 of @prop:shth-basis. It is the multilinear polynomial $\sum_{S \ni i} \hat{f}(S) X^{S \setminus \{i\}}$ in these variables. Let $\rho = \lambda^{1/4}/2$. The second bound of @prop:hypc-biased-noise gives $\lVert T_\rho g_i \rVert_2^2 \le \lVert g_i \rVert_{4/3}^2$. The value $g_i(x)$ is $\pm \sigma$ when $i$ is a pivotal coordinate at $x$ and $0$ otherwise. So $\mathbb{E} \lvert g_i \rvert^{4/3} = \sigma^{4/3} \delta_i$, and

$$ \sum_{S \ni i} \rho^{2(\lvert S \rvert - 1)} \hat{f}(S)^2 = \lVert T_\rho g_i \rVert_2^2 \le \big( \sigma^{4/3} \delta_i \big)^{3/2} = \sigma^2 \delta_i^{3/2} . $$

Step 2: the low levels. By @lem:shth-equal, $\delta_i = I/n$. Sum Step 1 over $i$, and let $\alpha = \rho^{-2} = 4 \lambda^{-1/2} > 1$:

$$ \sum_{S} \lvert S \rvert \, \alpha^{-(\lvert S \rvert - 1)} \hat{f}(S)^2 \le n \, \sigma^2 \Big( \frac{I}{n} \Big)^{3/2} = \sigma^2 I \Big( \frac{I}{n} \Big)^{1/2} . $$

Let $k \ge 1$ be an integer. For $1 \le \lvert S \rvert \le k$ we have $\lvert S \rvert \, \alpha^{-(\lvert S \rvert - 1)} \ge \alpha^{-(k - 1)}$. So the weight at the levels $1$ to $k$ is at most $\alpha^{k - 1} \sigma^2 I (I/n)^{1/2}$.

Step 3: the high levels. By @cor:shth-influence-fourier, $\sum_{\lvert S \rvert > k} \hat{f}(S)^2 \le \frac{1}{k + 1} \sum_S \lvert S \rvert \, \hat{f}(S)^2 = \sigma^2 I/(k + 1)$.

Step 4: the contradiction. Take $k = \lceil 2K \rceil$, so $2K \le k < 2K + 1$. By part 2 of @prop:shth-basis, $V$ is the weight at the levels $1$ and higher, so Steps 2 and 3 give

$$ V \le \alpha^{k - 1} \sigma^2 I \Big( \frac{I}{n} \Big)^{1/2} + \frac{\sigma^2 I}{k + 1} . $$

With $\sigma^2 I < K V$, the second term is less than $K V/(2K + 1) < V/2$. Also $I < K V/\sigma^2 \le K/(4\sigma^2)$, so $(I/n)^{1/2} < K^{1/2}/(2\sigma \sqrt{n})$, and the first term is less than $\alpha^{k - 1} K^{3/2} V/(2\sigma \sqrt{n})$. Divide by $V/2$ and use $k - 1 < 2K$ and $\alpha > 1$:

$$ 1 < \frac{K^{3/2} \alpha^{2K}}{\sigma \sqrt{n}} . $$

Take logarithms. First, $\ln \alpha = \ln 4 + L/2 \le \frac{5}{2} L$, since $\ln 4 = 2 \ln 2 \le 2L$. So $2K \ln \alpha \le 5 K L = \frac{1}{8} \ln n$. Next, $\sigma^2 \ge \lambda/2$, since the larger of $p$ and $1 - p$ is at least $\frac{1}{2}$. So $-\ln \sigma \le \frac{1}{2}(L + \ln 2)$, and $L = \ln n/(40 K) < \ln n/40$. So $-\ln \sigma < \frac{1}{80} \ln n + 0.347$. Last, $K \le \ln n/(40 \ln 2)$, so $\frac{3}{2} \ln K < \frac{3}{2} K \le 0.055 \ln n$. Together,

$$ \begin{aligned} 0 &< \tfrac{3}{2} \ln K + 2K \ln \alpha - \ln \sigma - \tfrac{1}{2} \ln n \\ &< (0.055 + 0.125 + 0.0125 - 0.5) \ln n + 0.347 = -0.3075 \ln n + 0.347 . \end{aligned} $$

The right side is negative, since $\ln n > 40 \ln 2 > 27$. This contradiction proves part 1.

Part 2. For $p \le \frac{1}{2}$, $\lambda = p$. By @thm:shth-margulis-russo, $\frac{d}{dp} \mu_p(A) = I$, and part 1 gives $I \ge K V/(p(1 - p)) \ge K V/p$.
:::

The constant $\frac{1}{40}$ is far from the best. At $p = \frac{1}{2}$, Chapter 7 gives a constant about $6.3$ times larger (@cor:kkln-transitive). The point of @thm:shth-kkl is the form $\ln n/\ln(1/\lambda)$ of the factor, for all $p$. The factor $1/\ln(1/\lambda)$ comes from Step 2. The levels up to $k$ cost a factor $\alpha^{k - 1}$, and $\ln \alpha = \ln 4 + \frac{1}{2} \ln(1/\lambda)$. Small influences gain only a factor of about $n^{-1/2}$. So the argument works only while $k$ is at most a constant times $\ln n/\ln(1/\lambda)$.

The theorem needs the symmetry. The dictator on $n$ bits has $\mathbf{I}^{(p)} = 1$ and $\mu = p$, so $p(1 - p) \mathbf{I}^{(p)} = \mu(1 - \mu)$, and @eq:shth-kkl fails for $n > (1/\lambda)^{40}$. @exr:shth-no-symmetry asks for more examples.

## Tribes show the order

The tribes of @def:infl-tribes show that the order is right. Let $w, s \ge 1$ and $n = ws$, and split $[n]$ into $s$ blocks of $w$ coordinates. Let $A$ be the set of points that have all ones on at least one block. Shifts of the blocks and permutations inside a block keep $A$, so $A$ is transitive, and $\mu_p(A) = 1 - (1 - p^w)^s$. Fix $w$ and let $s \to \infty$. Then $p_c \to 0$, and @exr:shth-tribes shows

$$ \frac{p_c \ln(1/p_c)}{\ln n} \cdot \frac{d}{dp} \mu_p(A) \Big|_{p = p_c} \to \frac{\ln 2}{2} . $$

Part 2 of @thm:shth-kkl says that this quantity is at least $\frac{1}{4} \cdot \frac{1}{40} = 0.00625$. So the bound has the right order for every fixed $w$. In the form of part 1, the quotient $p(1 - p) \mathbf{I}^{(p)} L/(\mu(1 - \mu) \ln n)$ at $p_c$ tends to $2 \ln 2 \approx 1.39$. So no constant above $2 \ln 2$ can take the place of $\frac{1}{40}$.

::: check chk:shth-kkl

1. What does @thm:shth-kkl give for a transitive up-set with $n = 10^{6}$ and $p = \frac{1}{2}$, at a point where $\mu = \frac{1}{2}$? Compare with the inequality of Poincaré.
2. In the proof, where is the transitivity used, and what would Step 2 give without it?
3. For the OR of $n$ bits at $p_c$, compute both sides of @eq:shth-kkl for large $n$.
:::
