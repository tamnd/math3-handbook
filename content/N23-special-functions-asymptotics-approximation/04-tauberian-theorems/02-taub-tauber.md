---
title: Tauber's theorems
---

## The first theorem

Abel's theorem goes from the values $s_n$ to the mean $f(x) = \sum a_n x^n$. A **Tauberian theorem** goes back: from the limit of a mean of a function or a sequence, together with a condition, it concludes that the function or the sequence itself has this limit. The condition is called a *Tauberian condition*. The name comes from the theorem of this section, which Alfred Tauber proved in 1897 [@tauber1897].

The first step is a direct comparison of $s_N$ with one value of $f$. We take the point $x = 1 - \frac1N$, because the powers $x^n$ are close to 1 for $n$ much smaller than $N$, and close to 0 for $n$ much larger than $N$. Let $a_n$ be complex, let $\sum a_n x^n$ converge for $0 \le x < 1$, and let $N \ge 1$. Then
$$ \Big| s_N - f \Big( 1 - \frac1N \Big) \Big| \le \frac1N \sum_{n=1}^{N} n |a_n| + \sup_{n > N} n |a_n| . $$ {#eq:taub-difference}
To see this, let $x = 1 - \frac1N$ and write
$$ s_N - f(x) = \sum_{n=1}^{N} a_n (1 - x^n) - \sum_{n > N} a_n x^n . $$
In the first sum $0 \le 1 - x^n \le n (1 - x) = \frac nN$. In the second sum let $S$ be the supremum in @eq:taub-difference, and suppose that it is finite. Then $|a_n| \le \frac Sn \le \frac SN$ for $n > N$, so the sum is at most $\frac SN \sum_{n \ge 0} x^n = \frac{S}{N (1 - x)} = S$.

::: theorem thm:taub-tauber-first (Tauber's first theorem) {lean="none: Mathlib has Abel's theorem on power series and no converse of it"}
Let $a_0, a_1, \dots$ be complex numbers such that $f(x) = \sum_{n \ge 0} a_n x^n$ converges for $0 \le x < 1$ and $f(x) \to s$ as $x \to 1-$. If $n a_n \to 0$ as $n \to \infty$, then $\sum_{n \ge 0} a_n$ converges and its sum is $s$.
:::

::: proof
Let $N \to \infty$ in @eq:taub-difference. The supremum tends to 0, because $n |a_n| \to 0$. The first term is the arithmetic mean of the first $N$ numbers of the sequence $n |a_n|$, and the means of a sequence with the limit 0 tend to 0. So $s_N - f(1 - \frac1N) \to 0$, and $f(1 - \frac1N) \to s$.
:::

The same inequality gives another fact, which we need in @sec:taub-littlewood. If $n |a_n| \le C$ for all $n \ge 1$, then
$$ \Big| s_N - f \Big( 1 - \frac1N \Big) \Big| \le 2C \qquad \text{for all } N \ge 1 . $$ {#eq:taub-bounded-sums}
So bounded Abel means give bounded partial sums, even when nothing converges.

## The second theorem

The condition $n a_n \to 0$ is strong. The proof uses the arithmetic mean of the numbers $n a_n$, and it turns out that this mean is what matters. Tauber himself found the exact condition.

::: theorem thm:taub-tauber-second (Tauber's second theorem) {lean="none: Mathlib has Abel's theorem on power series and no converse of it"}
Let $a_0, a_1, \dots$ be complex numbers such that $f(x) = \sum_{n \ge 0} a_n x^n$ converges for $0 \le x < 1$ and $f(x) \to s$ as $x \to 1-$. Then $\sum_{n \ge 0} a_n = s$ if and only if
$$ \frac1n \sum_{k=1}^{n} k a_k \to 0 \qquad (n \to \infty) . $$ {#eq:taub-tauber-mean}
:::

::: proof
Let $w_0 = 0$ and $w_n = \sum_{k=1}^{n} k a_k$. We write both $s_n$ and $f(x)$ with the numbers $w_k$, and then we apply the first theorem to a series with the terms $\frac{w_k}{k (k + 1)}$.

*Two formulas.* For $k \ge 1$ we have $a_k = \frac{w_k - w_{k-1}}{k}$. Summation by parts gives
$$ s_n - a_0 = \sum_{k=1}^{n} \frac{w_k - w_{k-1}}{k} = \frac{w_n}{n + 1} + \sum_{k=1}^{n} \frac{w_k}{k (k + 1)} . $$ {#eq:taub-parts-sum}
Let $0 < x < 1$. The series $\sum k |a_k| r^k$ converges for each $r < 1$, and $|w_k| r^k \le \sum_{j \le k} j |a_j| r^j$. So $w_k r^k$ is bounded for each $r < 1$, and all series below converge absolutely. Again by parts, with $\frac{x^k}{k} - \frac{x^{k+1}}{k + 1} = x^k \big( \frac{1}{k (k + 1)} + \frac{1 - x}{k + 1} \big)$,
$$ f(x) - a_0 = \sum_{k=1}^{\infty} \frac{w_k}{k (k + 1)} \, x^k + (1 - x) \sum_{k=1}^{\infty} \frac{w_k}{k + 1} \, x^k . $$ {#eq:taub-parts-power}

*The condition is sufficient.* Let $\frac{w_k}{k} \to 0$. Given $\varepsilon > 0$, there is $K$ with $|w_k| \le \varepsilon (k + 1)$ for $k > K$. So the last term of @eq:taub-parts-power is at most $(1 - x) \sum_{k \le K} |w_k| + \varepsilon$ in absolute value, and it tends to 0 as $x \to 1-$. Therefore the numbers $b_k = \frac{w_k}{k (k + 1)}$ satisfy $\sum b_k x^k \to s - a_0$. Moreover $k b_k = \frac{w_k}{k + 1} \to 0$. By @thm:taub-tauber-first, $\sum b_k = s - a_0$. Now $n \to \infty$ in @eq:taub-parts-sum gives $s_n - a_0 \to 0 + s - a_0$.

*The condition is necessary.* Let $s_n \to s$. Then
$$ \frac{w_n}{n} = \frac1n \sum_{k=1}^{n} k (s_k - s_{k-1}) = s_n - \frac1n \sum_{k=0}^{n-1} s_k , $$
and both parts on the right tend to $s$.
:::

::: example ex:taub-powers-of-two (Terms at the powers of 2)
Let $a_n = \frac1k$ for $n = 2^k$ with $k \ge 1$, and $a_n = 0$ for all other $n$. Then $n a_n = \frac{2^k}{k}$ at $n = 2^k$, so $n a_n$ is not even bounded. But the means in @eq:taub-tauber-mean tend to 0. For $2^K \le n < 2^{K+1}$ the mean is at most its value at $n = 2^K$, which is $m_K = 2^{-K} \sum_{k=1}^{K} \frac{2^k}{k}$. The part with $k \le \frac K2$ is at most $2 \cdot 2^{-K/2}$, and the part with $k > \frac K2$ is at most $\frac2K \cdot 2 = \frac4K$.

| $K$ | mean $m_K$ | sum $s_n$ at $n = 2^K$ |
| --- | --- | --- |
| $10$ | $0.2317$ | $2.929$ |
| $20$ | $0.1060$ | $3.598$ |
| $100$ | $0.0202$ | $5.187$ |

The partial sums are those of the harmonic series, and they tend to infinity. This does not contradict @thm:taub-tauber-second, because $f(x) \to \infty$ too. By itself the condition @eq:taub-tauber-mean does not make a series converge. It only connects the partial sums with the Abel means.

Now take the signs $a_n = \frac{(-1)^k}{k}$ at $n = 2^k$. The series converges to $-\ln 2$. The means still tend to 0, as they must, but $n a_n$ is not bounded. So the first theorem does not apply to this series, and the second does.
:::

## Functions that decrease slowly

The condition of the second theorem is exact, but it is hard to check: we must know all the sums $\sum_{k \le n} k a_k$. We want a condition that we can read from the size of single terms. It is best to state it for functions. The variable is $u = \ln t$, as in @sec:taub-opening.

::: definition def:taub-slowly-decreasing (Slowly decreasing function) {lean="none: Mathlib has no slowly decreasing functions"}
A function $h \colon \mathbb{R} \to \mathbb{R}$ is a **slowly decreasing function** at $+\infty$ if for each $\varepsilon > 0$ there are $\delta > 0$ and $X$ such that
$$ h(y) - h(x) \ge -\varepsilon \qquad \text{whenever } X \le x \le y \le x + \delta . $$
:::

The inequality has only one side. The function may jump upward by any amount, and it may not fall by more than $\varepsilon$ in a time $\delta$. Each nondecreasing function is slowly decreasing, and so is each function that is uniformly continuous on some $[X, \infty)$. @fig:taub-slowly shows a function that has infinitely many jumps and no limit.

::: figure fig:taub-slowly {fig=n23-taub-slowly width=0.8}
The function $h(x) = 1 - (x - \lfloor x \rfloor)$ falls with the slope $-1$ and jumps upward by 1 at each integer. It is slowly decreasing with $\delta = \varepsilon$. The shaded box has the width $\delta = 0.4$, and its height below the starting point is $\varepsilon = 0.4$. After the starting point the graph does not leave the box through the bottom.
:::

::: pitfall pit:taub-delta (The same δ for all x)
The number $\delta$ depends on $\varepsilon$ and not on $x$. The function $h(x) = \sin(x^2)$ is continuous and bounded, so for each $x$ there is some $\delta$. But near $x = \sqrt{2\pi n}$ it goes from $1$ to $-1$ in an interval whose length is about $\frac{\pi}{2x}$. No $\delta$ works for all large $x$, and $h$ is not slowly decreasing.
:::

Let $a_n$ be real with $n a_n \ge -C$ for all $n \ge 1$, where $C > 0$, and let $s(t) = \sum_{0 \le n \le t} a_n$ for $t > 0$. For $0 < t \le t'$ we have
$$ s(t') - s(t) = \sum_{t < n \le t'} a_n \ge -C \sum_{t < n \le t'} \frac1n \ge -C \Big( \frac1t + \ln \frac{t'}{t} \Big) . $$ {#eq:taub-slowly-sums}
In the last step the first term of the sum is less than $\frac1t$, and each later term $\frac1n$ is at most $\int_{n-1}^{n} \frac{dy}{y}$. So $h(u) = s(e^u)$ satisfies $h(u') - h(u) \ge -C (e^{-u} + u' - u)$ for $u \le u'$. It is slowly decreasing: for given $\varepsilon$ we take $\delta = \frac{\varepsilon}{2C}$ and $X = \ln \frac{2C}{\varepsilon}$. In the variable $t$ this means that $s$ falls by at most $\varepsilon$ when $t$ grows by a fixed factor $e^\delta$, for all large $t$.

::: check chk:taub-tauber
1. Let $\sum a_n$ be Abel summable to $s$ and $a_n = o(\frac1n)$. Which bound does @eq:taub-difference give for $|s_{100} - f(0.99)|$ if $n |a_n| \le 0.01$ for all $n \ge 1$?
2. Show with @thm:taub-tauber-second and @eq:taub-tauber-mean that $\sum (-1)^n$ does not converge, although it is Abel summable.
3. Which of the functions $-x$, $-x^2$, $\lfloor x \rfloor$ and $-\lfloor x \rfloor$ are slowly decreasing at $+\infty$?
:::
