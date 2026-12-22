---
title: Stability
---

A filter in a machine runs for a long time on inputs that nobody has seen before. You want to be sure that a bounded input never gives an output that grows without bound. This section finds the exact condition on $h$, and the worst input.

## Bounded input, bounded output

Take the running sum $y[n] = y[n-1] + x[n]$, started from rest. Its impulse response is the unit step $u$. The input $1, 1, 1, \dots$ from the time $0$ is bounded by $1$, but the output is $n + 1$. Now change the recursion to $y[n] = 0.9\, y[n-1] + 0.1\, x[n]$. If $\lvert x[n] \rvert \le 1$ for all $n$, then $\lvert y[n-1] \rvert \le 1$ implies $\lvert y[n] \rvert \le 0.9 + 0.1 = 1$. So this output stays bounded by $1$ forever.

::: definition def:ltis-stable (Stable filter)
A filter with the impulse response $h$ is **bounded-input bounded-output stable**, for short stable, if for every bounded signal $x$ the convolution $x * h$ exists and is bounded.
:::

The definition asks for each input separately. It does not ask for one constant that works for all bounded inputs. The next theorem shows that such a constant follows.

::: theorem thm:ltis-stability (Stability)
A filter is stable if and only if its impulse response $h$ is in $\ell^1$. In this case the map $x \mapsto x * h$ is bounded on $\ell^\infty$, and its norm is exactly
$$ \lVert h \rVert_1 = \sum_{n \in \mathbb{Z}} \lvert h[n] \rvert . $$ {#eq:ltis-l1-norm}
:::

::: proof
If $h \in \ell^1$, then by @prop:ltis-convolution-rules[(a)] with $p = \infty$ the output exists and $\lVert x * h \rVert_\infty \le \lVert h \rVert_1 \lVert x \rVert_\infty$. So the filter is stable, and its norm is at most $\lVert h \rVert_1$.

For the converse, let the filter be stable. We choose the input that makes every product in the sum at the time $0$ positive:
$$ x[k] = \frac{\overline{h[-k]}}{\lvert h[-k] \rvert} \quad \text{if } h[-k] \ne 0, \qquad x[k] = 0 \quad \text{otherwise}. $$ {#eq:ltis-worst-input}
This signal is bounded by $1$, and $x[k]\, h[-k] = \lvert h[-k] \rvert$. Since $(x * h)[0]$ exists, $\sum_k \lvert h[-k] \rvert < \infty$, that is, $h \in \ell^1$. For $h \ne 0$ the same input has $\lVert x \rVert_\infty = 1$ and $(x * h)[0] = \lVert h \rVert_1$. So the norm is at least $\lVert h \rVert_1$.
:::

The input @eq:ltis-worst-input is the response reversed, with only its signs kept. At the time $0$ every sample of the past pushes in the same direction. @fig:ltis-worst-input shows the effect for a response that swings.

::: figure fig:ltis-worst-input {fig=c6-ltis-worst-input width=1}
The worst bounded input. (a) The impulse response $h[n] = 0.8^n \cos \frac{\pi n}{3}$ for $n \ge 0$. (b) The input with the values $1$ and $-1$ that has the sign of $h[-k]$ at each time $k \le 0$. (c) The output reaches $\lVert h \rVert_1 \approx 3.525$ at the time $0$. No input bounded by $1$ can go higher.
:::

::: example ex:ltis-norms (Norms of four filters)
The average of three neighbors and the weights $\frac14, \frac12, \frac14$ have $\lVert h \rVert_1 = 1$, and so does the recursion, since $\sum_n 0.1 \cdot 0.9^n = 1$. None of the three smoothers can enlarge the largest sample. For any filter with $h \ge 0$, the worst input is a constant.

For $h[n] = 0.8^n \cos \frac{\pi n}{3}$ the cosine runs through $1, \frac12, -\frac12, -1, -\frac12, \frac12$. So the sizes repeat after three steps up to the factor $0.8^3 = 0.512$, and
$$ \lVert h \rVert_1 = \frac{1 + 0.4 + 0.32}{1 - 0.512} = \frac{1.72}{0.488} \approx 3.525 . $$
A pure tone does not reach this value. The largest amplification of a tone by this filter is $2.793$, at $\omega \approx 1.056$, a little above the frequency $\frac{\pi}{3}$ of the response.
:::

The recursion $y[n] = a\,y[n-1] + x[n]$ has $h[n] = a^n$ for $n \ge 0$. By the geometric series it is stable exactly for $\lvert a \rvert < 1$, and its norm is then $\frac{1}{1 - \lvert a \rvert}$. As $\lvert a \rvert$ approaches $1$ the filter remembers longer and amplifies more. The running sum, with $a = 1$, is the first case that is not stable.

Every FIR filter is stable. A stable filter also maps each $\ell^p$ to itself, by @prop:ltis-convolution-rules[(a)], but the norm there may be smaller than $\lVert h \rVert_1$. For $p = 2$ the next section finds the exact norm, and it finds a filter that is bounded on $\ell^2$ and not stable.

::: check chk:ltis-stability
1. Is the filter with $h[n] = \frac{1}{n+1}$ for $n \ge 0$ stable? Give a bounded input that shows your answer.
2. What is the norm on $\ell^\infty$ of $y[n] = x[n] - x[n-1]$? Which input reaches it?
3. For which $a \in \mathbb{C}$ is the filter $h[n] = a^{\lvert n \rvert}$, $n \in \mathbb{Z}$, stable?
:::
