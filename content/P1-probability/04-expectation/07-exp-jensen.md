---
title: Jensen's inequality
---

The variance is at least 0, so $\mathbb{E}[X^2] \ge \mathbb{E}[X]^2$ (@prop:variance-formula). Put $\varphi(x) = x^2$. Then the inequality says $\mathbb{E}[\varphi(X)] \ge \varphi(\mathbb{E}[X])$: the mean of the squares is at least the square of the mean. The same holds for $|x|$, for $e^x$ and for each other convex function. For a variable with two values, it is the definition of convexity: the chord lies above the graph. This section proves it for all random variables.

## Supporting lines

A convex function on an open interval has a line below its graph through each point of the graph. For a differentiable function, the tangent line does it (@prop:convex-second-derivative). The function $|x|$ has no tangent at 0, but each line $cx$ with $-1 \le c \le 1$ lies below its graph and touches it at 0. We use the slopes $s(x, y) = \frac{\varphi(y) - \varphi(x)}{y - x}$ of the chords, as in @lem:mvt-three-chords.

::: lemma lem:exp-supporting-line (Supporting line)
Let $\varphi$ be convex on an open interval $I$ (@def:convex-function), and let $m \in I$. There is a number $c$ such that
$$ \varphi(x) \ge \varphi(m) + c (x - m) \quad \text{for all } x \in I . $$
:::

::: proof
Let $x < m < y$ be points of $I$; they exist because $I$ is open. By @lem:mvt-three-chords, $s(x, m) \le s(x, y) \le s(m, y)$. So each slope $s(x, m)$ with $x < m$ is at most each slope $s(m, y)$ with $y > m$. The set of the slopes $s(x, m)$ with $x < m$ is not empty and is bounded above, so it has a supremum $c$, and $c \le s(m, y)$ for each $y > m$.

For $x < m$: $s(x, m) \le c$ means $\varphi(m) - \varphi(x) \le c (m - x)$, that is, $\varphi(x) \ge \varphi(m) + c(x - m)$. For $y > m$: $s(m, y) \ge c$ means $\varphi(y) - \varphi(m) \ge c (y - m)$, the same inequality at $y$. At $x = m$ it is an equality.
:::

::: lean lem:exp-supporting-line
:::

## The inequality

::: theorem thm:jensen (Jensen's inequality)
Let $\varphi$ be convex on an open interval $I$. Let $X$ be an integrable random variable with values in $I$, such that $\varphi(X)$ is integrable. Then $\mathbb{E}[X] \in I$, and
$$ \varphi\big(\mathbb{E}[X]\big) \le \mathbb{E}\big[\varphi(X)\big] . $$
For a concave $\varphi$ the inequality turns: $\varphi(\mathbb{E}[X]) \ge \mathbb{E}[\varphi(X)]$.
:::

::: proof
First, $m = \mathbb{E}[X]$ lies in $I = (\alpha, \beta)$. Suppose that $\beta$ is finite. Then $X < \beta$, so $m \le \beta$ by monotonicity. If $m = \beta$, then $Y = \beta - X > 0$ has $\mathbb{E}[Y] = 0$. By Markov's inequality, $\mathbb{P}(Y \ge \frac1n) \le n \, \mathbb{E}[Y] = 0$ for each $n$, and by the continuity of probability, $\mathbb{P}(Y > 0) = 0$. This contradicts $Y > 0$. So $m < \beta$, and in the same way $m > \alpha$ when $\alpha$ is finite.

Now take the number $c$ of @lem:exp-supporting-line for the point $m$. At each outcome, $\varphi(X) \ge \varphi(m) + c(X - m)$. Both sides are integrable, so monotonicity and linearity (@thm:linearity-expectation) give
$$ \mathbb{E}[\varphi(X)] \ge \varphi(m) + c \, (\mathbb{E}[X] - m) = \varphi(m) . $$
For a concave $\varphi$, apply this to the convex function $-\varphi$.
:::

::: lean thm:jensen
:::

@fig:exp-jensen shows the proof. The supporting line at the mean lies below the graph. The mean of $\varphi(X)$ is at least the mean of the line, and the mean of the line is the value of the line at $\mathbb{E}[X]$, which is $\varphi(\mathbb{E}[X])$.

::: figure fig:exp-jensen {fig=p1-jensen width=0.85}
Jensen's inequality for $\varphi(x) = e^x$ and $X$ uniform on $\{0, 1, 2\}$. The three points $(x, e^x)$ have their mean (the open dot) above the graph, at the height $\mathbb{E}[e^X] \approx 3.70$. The graph at the mean $\mathbb{E}[X] = 1$ has the height $e \approx 2.72$. The supporting line at 1 is the tangent, and it lies below the graph.
:::

## Examples

::: example ex:exp-jensen-examples (Consequences of Jensen's inequality)
1. $\varphi(x) = x^2$: $\mathbb{E}[X]^2 \le \mathbb{E}[X^2]$, the variance is at least 0.
2. $\varphi(x) = |x|$: $|\mathbb{E}[X]| \le \mathbb{E}[|X|]$, as in @sec:exp-linearity.
3. $\varphi(x) = e^{tx}$: $e^{t \, \mathbb{E}[X]} \le \mathbb{E}[e^{tX}]$. Chapter 10 uses this form for exponential bounds on tails.
4. $\varphi(x) = \frac1x$ on $(0, \infty)$: for $X > 0$, $\frac{1}{\mathbb{E}[X]} \le \mathbb{E}\big[\frac1X\big]$. This explains the car of @pit:exp-g-of-mean: the mean time for each kilometre is at least the time at the mean speed.
:::

::: example ex:exp-am-gm (A worked example: the means of positive numbers)
Let $a_1, \ldots, a_n > 0$, and let $X$ take each value $a_k$ with the probability $\frac1n$. The function $\ln$ is concave on $(0, \infty)$, so Jensen's inequality for concave functions gives
$$ \ln\Big(\frac{a_1 + \cdots + a_n}{n}\Big) = \ln \mathbb{E}[X] \ge \mathbb{E}[\ln X] = \frac{\ln a_1 + \cdots + \ln a_n}{n} = \ln \sqrt[n]{a_1 \cdots a_n} . $$
Since $\exp$ is increasing, the arithmetic mean is at least the geometric mean. For a finite $X$ this is also @prop:jensen-finite, with the weights $t_k = \frac1n$.
:::

A non-example: without convexity the inequality can fail in both directions. Let $\varphi(x) = x^3$ on $\mathbb{R}$, which is not convex on $(-\infty, 0)$. For $X = \pm 1$ with equal probabilities, $\varphi(\mathbb{E}[X]) = 0 = \mathbb{E}[X^3]$. For $X$ equal to $-1$ or $-3$ with equal probabilities, $\varphi(\mathbb{E}[X]) = -8$ and $\mathbb{E}[X^3] = -14$, so the inequality fails. For $X$ equal to $1$ or $3$, it holds.

::: pitfall pit:exp-jensen-direction (Which side is larger?)
It is easy to turn Jensen's inequality the wrong way. A quick test: take $\varphi(x) = x^2$ and $X = \pm 1$. Then $\varphi(\mathbb{E}[X]) = 0$ and $\mathbb{E}[\varphi(X)] = 1$. So for a convex $\varphi$ the function of the mean is the smaller side. Also check that $\varphi$ is convex on an interval that contains all values of $X$, not only near the mean.
:::

::: check chk:exp-jensen
1. Use Jensen's inequality to compare $\mathbb{E}[\sqrt X]$ with $\sqrt{\mathbb{E}[X]}$ for $X \ge 0$.
2. For $X$ uniform on $\{1, 2, 3, 4\}$, compute both sides of Jensen's inequality for $\varphi(x) = x^2$.
3. Find the number $c$ of @lem:exp-supporting-line for $\varphi(x) = |x|$ at the points $m = 2$ and $m = -1$. At $m = 0$, which numbers $c$ work?
:::
