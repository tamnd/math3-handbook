---
title: Absolute and conditional convergence
---

The signs of a series need not alternate. Take the pattern $+ + - - + + - - \cdots$ on the terms $1/n^2$:
$$ 1 + \frac14 - \frac19 - \frac1{16} + \frac1{25} + \frac1{36} - \cdots . $$
The alternating series test does not apply, and the comparison tests need terms that are not negative. But the sizes of the terms form the series $\sum 1/n^2$, which converges. Far out, any block of the series is at most the same block of $\sum 1/n^2$ in absolute value, because signs can only cancel. So the Cauchy criterion for $\sum 1/n^2$ carries over, and the series converges.

::: definition def:absolute-convergence (Absolute convergence)
The series $\sum a_n$ is **absolutely convergent**, or converges absolutely, when the series $\sum |a_n|$ converges.
:::

::: lean def:absolute-convergence
:::

::: proposition prop:absolute-implies-convergent (Absolute convergence implies convergence)
If $\sum a_n$ converges absolutely, then it converges, and $\bigl|\sum_{n=1}^\infty a_n\bigr| \le \sum_{n=1}^\infty |a_n|$.
:::

::: proof
Let $\varepsilon > 0$. By @prop:ser-cauchy for the series $\sum |a_n|$, there is an $N$ with $|a_{n+1}| + \dots + |a_m| < \varepsilon$ for all $m > n \ge N$. By the triangle inequality $|x + y| \le |x| + |y|$ of Chapter 1,
$$ |a_{n+1} + \dots + a_m| \le |a_{n+1}| + \dots + |a_m| < \varepsilon $$
for the same $m$ and $n$. So $\sum a_n$ satisfies the Cauchy criterion and converges. The triangle inequality also gives $|s_n| \le \sum_{k=1}^n |a_k| \le \sum_{k=1}^\infty |a_k|$ for each $n$, and @prop:limit-preserves-le carries this to the limit.
:::

::: lean prop:absolute-implies-convergent
:::

With this proposition every test of the last two sections becomes a test for series with terms of any sign: apply it to $|a_n|$. The ratio test in this form uses $|a_{n+1}|/|a_n|$.

::: example ex:ser-absolute (Absolutely convergent series)
1. Every geometric series with $|r| < 1$ converges absolutely, since $\sum |r|^n$ is geometric with ratio $|r| < 1$.
2. $\sum \frac{(-1)^n}{n^2}$ and the series with the signs $+ + - - \cdots$ above converge absolutely.
3. $\sum \frac{(-3)^n}{n!}$ converges absolutely by the ratio test, since $\frac{3^{n+1}/(n+1)!}{3^n/n!} = \frac{3}{n + 1} \to 0$.
4. $\sum \frac{\sin n}{n^2}$ converges absolutely, since $|\sin n| \le 1$ (Chapter 16 defines $\sin$).
:::

::: definition def:conditional-convergence (Conditional convergence)
A series that converges but does not converge absolutely is **conditionally convergent**.
:::

::: lean def:conditional-convergence
:::

The alternating harmonic series $1 - \frac12 + \frac13 - \cdots$ is the standard example: it converges by @thm:alternating-series-test, and the series of its sizes is the harmonic series, which diverges. The same holds for $\sum (-1)^{n+1}/\sqrt n$. The non-example in the other direction is $\sum (-1)^n$: its sizes do not tend to 0, so it is neither absolutely nor conditionally convergent; it diverges.

## Changing the order of the terms

A finite sum does not depend on the order of its terms. For series this fails. Write the alternating harmonic series with one positive term followed by two negative terms:
$$ 1 - \frac12 - \frac14 + \frac13 - \frac16 - \frac18 + \frac15 - \frac1{10} - \frac1{12} + \cdots . $$
Every term of $1 - \frac12 + \frac13 - \cdots$ appears exactly once. Group each positive term with the negative term that follows it:
$$ \Bigl(1 - \frac12\Bigr) - \frac14 + \Bigl(\frac13 - \frac16\Bigr) - \frac18 + \Bigl(\frac15 - \frac1{10}\Bigr) - \frac1{12} + \cdots = \frac12 - \frac14 + \frac16 - \frac18 + \frac1{10} - \frac1{12} + \cdots . $$
This is half of the alternating harmonic series. Precisely, the partial sum after $3k$ terms of the new series equals $\tfrac12 s_{2k}$, where $s_{2k}$ is a partial sum of the old series, because the $k$-th group of three terms is $\frac{1}{2k - 1} - \frac{1}{2(2k - 1)} - \frac{1}{4k} = \frac12\bigl(\frac{1}{2k - 1} - \frac{1}{2k}\bigr)$. The partial sums after $3k + 1$ and $3k + 2$ terms differ from this by terms that tend to 0. So the new series converges to $\tfrac12 \ln 2 \approx 0.347$, half the sum of the old one.

::: definition def:rearrangement (Rearrangement)
Let $\sigma : \{1, 2, 3, \dots\} \to \{1, 2, 3, \dots\}$ be a bijection. The series $\sum_{n=1}^\infty a_{\sigma(n)}$ is a **rearrangement** of the series $\sum_{n=1}^\infty a_n$.
:::

::: lean def:rearrangement
:::

The bijection says that each term $a_k$ appears exactly once in the new series, at the place $n = \sigma^{-1}(k)$. For the series above, $\sigma$ lists the indices $1, 2, 4, 3, 6, 8, 5, 10, 12, \dots$.

For absolutely convergent series the order does not matter.

::: proposition prop:ser-rearrange-absolute (Rearranging an absolutely convergent series)
If $\sum a_n$ converges absolutely with the sum $L$, then every rearrangement $\sum a_{\sigma(n)}$ converges absolutely, with the same sum $L$.
:::

::: proof
Let $\varepsilon > 0$, and let $s_n$ and $t_m$ be the partial sums of the series and of its rearrangement. By @prop:ser-tail for $\sum |a_n|$, there is an $N$ with $\sum_{k > N} |a_k| < \varepsilon$. Then also $|L - s_N| = \bigl|\sum_{k > N} a_k\bigr| < \varepsilon$ by @prop:absolute-implies-convergent. The indices $1, \dots, N$ appear among $\sigma(1), \sigma(2), \dots$; let $M$ be a place by which all of them have appeared. For $m \ge M$, the sum $t_m$ contains $a_1, \dots, a_N$ and some other terms $a_k$ with distinct indices $k > N$. So
$$ |t_m - s_N| \le \sum_{k > N} |a_k| < \varepsilon , \qquad |t_m - L| \le |t_m - s_N| + |s_N - L| < 2\varepsilon . $$
So $t_m \to L$. The same argument for the terms $|a_{\sigma(n)}|$ shows that $\sum |a_{\sigma(n)}|$ converges.
:::

::: lean prop:ser-rearrange-absolute
:::

## Riemann's theorem

For conditionally convergent series the opposite holds, in the strongest form. @fig:ser-rearrangement shows a rearrangement of $1 - \frac12 + \frac13 - \cdots$ whose sum is 2. The rule is greedy: take positive terms in their order until the sum passes 2, then negative terms until it falls to 2 or below, and repeat.

::: figure fig:ser-rearrangement {fig=n1-rearrangement width=1}
A rearrangement of $1 - \tfrac12 + \tfrac13 - \cdots$ with the sum 2, for 240 terms. It takes the positive terms $1, \tfrac13, \tfrac15, \dots$ until the sum passes 2 (after eight of them, at $\tfrac1{15}$), then the negative terms $-\tfrac12, -\tfrac14, \dots$ until it falls back, and so on. The grey curve is the series in its own order, which tends to $\ln 2$ (Chapter 16).
:::

::: theorem thm:riemann-rearrangement (Riemann's rearrangement theorem)
Let $\sum a_n$ be conditionally convergent, and let $c$ be a real number. Then there is a rearrangement of $\sum a_n$ that converges to $c$.
:::

::: lean thm:riemann-rearrangement
:::

The proof is longer than the others in this chapter. On a first reading, the figure and the greedy rule are the main points.

::: proof
Let $P_1, P_2, \dots$ be the terms $a_n > 0$ in their order, and let $-Q_1, -Q_2, \dots$ be the terms $a_n \le 0$ in their order, so that $Q_j \ge 0$. Every term of the series is in exactly one of the two lists.

Both lists are infinite, and $\sum P_i = \sum Q_j = \infty$. To see this, look at the partial sums $s_n$ of $\sum a_n$ and $S_n$ of $\sum |a_n|$. Let $p_n$ and $q_n$ be the sums of the positive terms and of the sizes of the other terms among $a_1, \dots, a_n$. Then $s_n = p_n - q_n$ and $S_n = p_n + q_n$, so $p_n = (S_n + s_n)/2$ and $q_n = (S_n - s_n)/2$. Here $S_n \to \infty$ since the series does not converge absolutely, and $s_n$ converges. So $p_n \to \infty$ and $q_n \to \infty$.

Build the rearrangement term by term. Let $t_0 = 0$. If the partial sum $t_{m-1}$ so far is at most $c$, the next term is the first $P_i$ not used yet; if $t_{m-1} > c$, it is the first $-Q_j$ not used yet. Each term is used at most once.

Each list is used infinitely often. If from some place on only $P$ terms were taken, then the sums would stay at most $c$ while increasing by $P_i, P_{i+1}, \dots$, whose sum is $\infty$; that is impossible. In the same way the $Q$ terms cannot stop. Since each list is taken in its order and used infinitely often, every term of the series appears, so this is a rearrangement. Also the sums move from one side of $c$ to the other infinitely often.

Call $m$ a crossing if $t_{m-1} \le c < t_m$ or $t_{m-1} > c \ge t_m$. At a crossing, $|t_m - c|$ is at most the size $u_m$ of the term that was added last. Between two crossings the sums move toward $c$ without passing it, so $|t_m - c|$ does not increase. So $|t_m - c| \le u_k$, where $k \le m$ is the last crossing before $m$.

Finally $u_k \to 0$. The terms $a_n$ tend to 0 by @prop:ser-terms-to-zero, so for each $\varepsilon > 0$ only finitely many of them have $|a_n| \ge \varepsilon$, and these all appear in the rearrangement before some place $K$. For $m$ so large that the last crossing $k$ before $m$ is beyond $K$, we get $|t_m - c| \le u_k < \varepsilon$. So $t_m \to c$.
:::

The same rule with the targets $1, 2, 3, \dots$ in place of the one target $c$ gives a rearrangement that tends to $\infty$ (@exr:ser-rearrange-infinity). So a conditionally convergent series has no sum that is independent of the order. Its sum belongs to the series with its order. An absolutely convergent series behaves like a finite sum.

::: remark rem:ser-why-order
The two kinds of convergence differ in where the convergence comes from. In an absolutely convergent series the terms are small enough that their sizes add to a finite number. In a conditionally convergent series the positive terms by themselves add to $\infty$, and so do the negative ones; the sum is finite only because the order makes them cancel. A new order cancels them in another way.
:::

::: pitfall pit:ser-regroup
Grouping terms and moving terms are different operations. Inserting brackets into a convergent series does not change its sum, because the new partial sums are some of the old ones (@exr:ser-brackets). Moving terms to other places can change the sum, unless the series converges absolutely. Removing brackets can turn a convergent series into a divergent one: $(1 - 1) + (1 - 1) + \cdots = 0$, but $1 - 1 + 1 - \cdots$ diverges.
:::

::: check chk:ser-absolute
1. Which of these converge absolutely, which conditionally, and which diverge: $\sum \frac{(-1)^n}{n^{3/2}}$, $\sum \frac{(-1)^n}{2n + 1}$, $\sum \frac{(-1)^n n}{n + 1}$?
2. In the rearrangement $1 - \frac12 - \frac14 + \frac13 - \cdots$, which term stands at place 10?
3. Can a rearrangement of $\sum \frac{(-1)^n}{n^2}$ have the sum 5?
:::
