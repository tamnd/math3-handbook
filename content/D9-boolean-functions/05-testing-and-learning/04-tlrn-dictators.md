---
title: Tests for a dictator
---

A dictator $x_i$ is a parity with one coordinate. The BLR test accepts every parity, so it cannot tell $x_1$ from $x_1 x_2 x_3$. The election test of @sec:nstb-condorcet accepts every dictator, but it also accepts $-x_1$, which is not a parity. This section runs the two tests together. A function that passes both with high probability is close to a dictator. Then we look at a test of Håstad that adds noise to the BLR test and detects parities of large size.

## The election test

The election test uses three points $x, y, z$. For each coordinate $i$, the triple $(x_i, y_i, z_i)$ is uniform on the six triples in $\{-1, 1\}^3$ that are not all equal. The triples of different coordinates are independent. The test accepts when $f(x)$, $f(y)$ and $f(z)$ are not all equal. In the words of @sec:nstb-condorcet, the coordinates are voters with a random order of three candidates, and the test accepts when the election by $f$ has a rational result. So by @thm:nstb-kalai,

$$ \Pr[\text{the election test accepts } f] = \frac{3}{4} - \frac{3}{4} \operatorname{Stab}_{-1/3}[f] . $$ {#eq:tlrn-election}

A dictator $x_i$ copies the triple $(x_i, y_i, z_i)$, which is never all equal, so it passes with probability $1$. So does $-x_i$.

::: definition def:tlrn-dictator-test (Dictator test) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Let $n \ge 1$. The **dictator test** for $f \colon \{-1, 1\}^n \to \{-1, 1\}$ runs the BLR test (@def:tlrn-blr) and the election test with independent random choices. It accepts when both tests accept.
:::

The test makes $6$ queries. It uses $2n$ fair bits for the BLR test and $n$ independent uniform choices from six triples for the election test. Its running time is $O(n)$ in a model where a query and a random choice each cost one step. Since the runs are independent, the test accepts with the product of the two probabilities.

::: example ex:tlrn-dictator-table (Three functions)
The program computes both probabilities exactly for three functions on $3$ bits.

| Function | BLR | Election | $\operatorname{Stab}_{-1/3}$ | Both |
| --- | --- | --- | --- | --- |
| $x_1$ | $1$ | $1$ | $-\frac{1}{3}$ | $1$ |
| $x_1 x_2 x_3$ | $1$ | $\frac{7}{9}$ | $-\frac{1}{27}$ | $\frac{7}{9}$ |
| $\mathrm{Maj}_3$ | $\frac{5}{8}$ | $\frac{17}{18}$ | $-\frac{7}{27}$ | $\frac{85}{144}$ |

Each of the two tests fails on some function that is far from every dictator. The function $-x_1$ passes the election test with probability $1$, and the BLR test rejects it always, since $-x_1 y_1 (x_1 y_1) = -1$. The constant $1$ passes the BLR test always, and the election test rejects it always.
:::

::: theorem thm:tlrn-dictator (The dictator test works) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Let $n \ge 1$ and $f \colon \{-1, 1\}^n \to \{-1, 1\}$. Every dictator passes the dictator test with probability $1$. If $0 \le \delta < \frac{1}{8}$ and $f$ passes with probability at least $1 - \delta$, then $f$ is $\delta$-close to a dictator $x_i$.
:::

::: proof
Plan: each test by itself gives one fact about the coefficients. The election test puts most of the weight on level $1$. The BLR test gives one large coefficient. The two facts together force the large coefficient to be on level $1$.

A dictator is a parity and passes both tests always, as we saw. Now let $f$ pass with probability $AB \ge 1 - \delta$, where $A$ and $B$ are the acceptance probabilities of the election test and the BLR test. Both are at most $1$, so $A \ge 1 - \delta$ and $B \ge 1 - \delta$.

*The election test.* Write $W^k = W^k[f]$ (@def:wcub-weight). By @eq:nstb-stability, $\operatorname{Stab}_{-1/3}[f] = \sum_k (-\frac{1}{3})^k W^k$. The terms with even $k$ are at least $0$. The term with $k = 1$ is $-\frac{1}{3} W^1$, and a term with odd $k \ge 3$ is at least $-\frac{1}{27} W^k$. With $\sum_{k \ne 1} W^k = 1 - W^1$ from Parseval's identity,

$$ \operatorname{Stab}_{-1/3}[f] \ge -\frac{1}{3} W^1 - \frac{1}{27} (1 - W^1) . $$

From @eq:tlrn-election and $A \ge 1 - \delta$ we get $\operatorname{Stab}_{-1/3}[f] \le -\frac{1}{3} + \frac{4}{3}\delta$. Join the two bounds and multiply by $-27$: $8 W^1 + 1 \ge 9 - 36\delta$. So

$$ W^1 \ge 1 - \frac{9}{2} \delta . $$ {#eq:tlrn-level-one}

*The BLR test.* The proof of @thm:tlrn-blr gives a set $S^*$ with $\hat{f}(S^*) \ge 1 - 2\delta > 0$.

*Both.* Suppose that $\lvert S^* \rvert \ne 1$. Then $\hat{f}(S^*)^2$ is not part of $W^1$, and Parseval's identity gives

$$ 1 \ge W^1 + \hat{f}(S^*)^2 \ge 1 - \frac{9}{2}\delta + (1 - 2\delta)^2 = 2 - \frac{17}{2}\delta + 4\delta^2 . $$

So $4\delta^2 - \frac{17}{2}\delta + 1 \le 0$. The roots of this quadratic are $\frac{1}{8}$ and $2$, so it is positive for $\delta < \frac{1}{8}$, which is false. So $S^* = \{i\}$ for some $i$, and $\operatorname{dist}(f, x_i) = \frac{1}{2}(1 - \hat{f}(\{i\})) \le \delta$ by @prop:tlrn-distance.
:::

The bound $\frac{1}{8}$ comes from the proof, not from an example. The program checks the theorem for all functions on $3$ and $4$ bits. Among the functions that are not $\delta$-close to a dictator, where $\delta$ is their own rejection probability, the smallest rejection is $\frac{2}{9}$ for $n = 3$ and for $n = 4$. The parity $x_1 x_2 x_3$ gives it: its rejection is $\frac{2}{9}$ and its distance is $\frac{1}{2}$. So for $n \ge 3$ no bound above $\frac{2}{9}$ can replace $\frac{1}{8}$. @fig:tlrn-dictator shows the $256$ functions on $3$ bits. O'Donnell proves the same theorem with the weaker constant $0.1$ [@odonnell2014, Theorem 7.6]. He also gives a test with $3$ queries that runs one of the two tests, each with probability $\frac{1}{2}$ [@odonnell2014, Theorem 7.7].

::: figure fig:tlrn-dictator {fig=d9-tlrn-dictator width=0.6}
Each dot is one of the $256$ functions on $3$ bits. The horizontal place is the probability $\delta$ that the dictator test rejects the function. The vertical place is its distance to the nearest dictator. The dashed line marks $\delta = \frac{1}{8}$. Left of it, every dot is on or below the diagonal, as @thm:tlrn-dictator says.
:::

## A test with noise

Choose $x$ and $y$ uniformly, and choose $w$ with independent coordinates, $w_i = 1$ with probability $\frac{1 + \rho}{2}$ and $w_i = -1$ otherwise. Here $0 \le \rho \le 1$, so $\mathbb{E}[w_i] = \rho$. Put $z = x y w$, and accept when $f(x) f(y) f(z) = 1$. For $\rho = 1$ this is the BLR test. For $\rho < 1$ each bit of $xy$ is changed with probability $\frac{1 - \rho}{2}$. We call this the *noise test*. It makes $3$ queries.

::: proposition prop:tlrn-noise-test (The noise test) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Let $f \colon \{-1, 1\}^n \to \{-1, 1\}$ and $0 \le \rho \le 1$.

1. The noise test accepts $f$ with probability $\frac{1}{2} + \frac{1}{2} \sum_S \rho^{\lvert S \rvert} \hat{f}(S)^3$.
2. Let $0 < \rho < 1$ and $0 < \varepsilon \le \frac{1}{2}$, and let $f$ be odd: $f(-x) = -f(x)$ for all $x$. If the test accepts $f$ with probability at least $\frac{1}{2} + \varepsilon$, then some set $S$ of odd size has $\hat{f}(S) \ge 2\varepsilon$ and
$$ \lvert S \rvert \le \frac{\ln (1/(2\varepsilon))}{\ln (1/\rho)} . $$
:::

::: proof
Part 1. As in @lem:tlrn-blr-acceptance, we need $\mathbb{E}[f(x) f(y) f(xyw)]$. Fix $w$. By @prop:wcub-convolution, $(f * f)(t) = \mathbb{E}_y[f(y) f(ty)] = \sum_S \hat{f}(S)^2 \chi_S(t)$. With $t = xw$ we have $ty = xyw$, so

$$ \mathbb{E}_{x, y}[f(x) f(y) f(xyw)] = \mathbb{E}_x \Big[ f(x) \sum_S \hat{f}(S)^2 \chi_S(x) \chi_S(w) \Big] = \sum_S \hat{f}(S)^3 \chi_S(w) . $$

The coordinates of $w$ are independent, so $\mathbb{E}[\chi_S(w)] = \prod_{i \in S} \mathbb{E}[w_i] = \rho^{\lvert S \rvert}$. Take the mean over $w$.

Part 2. Since $\chi_S(-x) = (-1)^{\lvert S \rvert} \chi_S(x)$, an odd $f$ has $\hat{f}(S) = 0$ for every $S$ of even size. Let $M = \max_S \rho^{\lvert S \rvert} \hat{f}(S)$. By part 1 and Parseval's identity,

$$ 2\varepsilon \le \sum_S \rho^{\lvert S \rvert} \hat{f}(S) \cdot \hat{f}(S)^2 \le M \sum_S \hat{f}(S)^2 = M . $$

Take $S$ with $\rho^{\lvert S \rvert} \hat{f}(S) = M \ge 2\varepsilon > 0$. Then $\hat{f}(S) \ne 0$, so $\lvert S \rvert$ is odd. Since $\rho^{\lvert S \rvert} \le 1$, $\hat{f}(S) \ge 2\varepsilon$. Since $\hat{f}(S) \le 1$, $\rho^{\lvert S \rvert} \ge 2\varepsilon$. Take logarithms: $\lvert S \rvert \ln \rho \ge \ln(2\varepsilon)$, and divide by $\ln \rho < 0$.
:::

For $\rho = 0.9$ a dictator passes with probability $\frac{1}{2} + \frac{0.9}{2} = \frac{19}{20}$, and the program confirms this value. A parity of $21$ bits passes with probability $\frac{1}{2} + \frac{1}{2} \cdot 0.9^{21} = 0.5547$, close to a coin. For $\varepsilon = 0.05$ and $\rho = 0.9$, the bound on $\lvert S \rvert$ is $21.854$, so $\lvert S \rvert \le 21$.

The test with noise needs $f$ odd, since the constant $1$ passes always. We can force oddness when we design the queries. For $x_1 = 1$ we read $f(x)$, and for $x_1 = -1$ we use $-f(-x)$. This is called folding. O'Donnell gives a version that uses a random sign $b$ in the place of folding [@odonnell2014, Section 7.4]. In the work of Håstad [@hastad2001], tests of this kind prove that some approximation problems are hard. We do not prove those results.

::: check chk:tlrn-dictators

1. Why can the BLR test by itself not be a dictator test?
2. A function passes the dictator test with probability $0.95$. What does @thm:tlrn-dictator give?
3. Compute the probability that the noise test with $\rho = \frac{1}{2}$ accepts $x_1 x_2 x_3$.
:::
